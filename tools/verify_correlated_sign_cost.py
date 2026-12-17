#!/usr/bin/env python3
"""Independent finite checks for correlated binary sign corruption.

Requires Python 3, NumPy. The asymptotic claims rely on the analytical
proof; these checks confirm field columns, sector counting, fidelity
and chronological branch identities. No arbitrary-LOCC numerics are
claimed to constitute the converse.
"""
from collections import Counter
from itertools import combinations, product
from math import comb, exp, factorial
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
import argparse
import json
import numpy as np

POLYS = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011,
         5: 0b100101, 6: 0b1000011, 7: 0b10000011, 8: 0b100011011}


def gf_mul(a, b, n):
    m = n.bit_length() - 1
    poly = POLYS[m]
    z = 0
    while b:
        if b & 1:
            z ^= a
        b >>= 1
        a <<= 1
        if a & n:
            a ^= poly
    return z


def gf_pow(a, k, n):
    z = 1
    for _ in range(k):
        z = gf_mul(z, a, n)
    return z


def columns(n, s):
    assert n > 1 and n & (n - 1) == 0
    m = n.bit_length() - 1
    return [1 | sum(gf_pow(v, 2*j-1, n) << (1+(j-1)*m)
                    for j in range(1, s+1)) for v in range(n)]


def xor_all(xs):
    a = 0
    for x in xs:
        a ^= x
    return a


def syndromes(h):
    n = len(h)
    syn = np.zeros(1 << n, dtype=np.int64)
    for x in range(1, 1 << n):
        low = x & -x
        syn[x] = syn[x ^ low] ^ h[low.bit_length()-1]
    return syn


def verify_limited_independence(n, s):
    h = columns(n, s)
    u_max = 1 << max(h).bit_length()
    tested = 0
    seed_checks = 0
    for k in range(1, min(n, 2*s+1)+1):
        for c in combinations(h, k):
            assert xor_all(c) != 0
            tested += 1
            # All nonempty dependent subsets are excluded above; this
            # independent seed enumeration checks actual joint counts.
            if n <= 8:
                ct = Counter(tuple((u & a).bit_count() % 2 for a in c)
                             for u in range(u_max))
                assert len(ct) == 1 << k
                assert set(ct.values()) == {u_max >> k}
                seed_checks += 1
    return dict(N=n, s=s, subset_xor_checks=tested,
                explicit_seed_joint_checks=seed_checks)


def counts_dp(h, cutoff=None):
    n = len(h)
    cutoff = n if cutoff is None else min(n, cutoff)
    sectors = 1 << max(h).bit_length()
    synd = np.arange(sectors, dtype=np.int64)
    count = np.zeros((cutoff+1, sectors), dtype=np.int64)
    count[0, 0] = 1
    for i, col in enumerate(h):
        # Descending update: add the current column once or not at all.
        for j in range(min(i+1, cutoff), 0, -1):
            count[j] += count[j-1, synd ^ col]
    for j in range(cutoff+1):
        assert int(count[j].sum(dtype=np.int64)) == comb(n, j)
    return count


def mass_rank(count, n, p, R):
    left = np.full(count.shape[1], R, dtype=np.int64)
    mass = 0.
    for j, row in enumerate(count):
        take = np.minimum(row, left)
        mass += int(take.sum(dtype=np.int64)) * p**j * (1-p)**(n-j)
        left -= take
    return mass


def mass_rank_exact(count, n, p, R):
    """Exact integer mass for the supplied rational parameter p."""
    a, b = p.numerator, p.denominator
    left = np.full(count.shape[1], R, dtype=np.int64)
    numerator = 0
    for j, row in enumerate(count):
        take = np.minimum(row, left)
        numerator += int(take.sum(dtype=np.int64)) * a**j * (b-a)**(n-j)
        left -= take
    return Fraction(numerator, b**n)


def checked_dp(n, s, eps, mu, cutoff=None):
    h = columns(n, s)
    count = counts_dp(h, cutoff)
    if n <= 16:
        b = np.zeros_like(count)
        syn = syndromes(h)
        for x, z in enumerate(syn):
            j = x.bit_count()
            if j < b.shape[0]:
                b[j, z] += 1
        assert np.array_equal(b, count)
    for j, row in enumerate(count):
        limit = 1 if j <= s else comb(n, j-s)//comb(j, s)
        assert int(row.max()) <= limit
    with localcontext() as ctx:
        ctx.prec = 60
        p_decimal = (1-(Decimal(-2)*Decimal(str(mu))/n).exp())/2
    p = Fraction(p_decimal)
    target = 1-Fraction(str(eps))**2
    tail = 1-sum(comb(n,j)*p**j*(1-p)**(n-j)
                 for j in range(count.shape[0]))
    m = 0
    while mass_rank_exact(count, n, p, 1 << m) < target:
        m += 1
        assert m <= n
    above = mass_rank_exact(count, n, p, 1 << m)
    lower = mass_rank_exact(count, n, p, 1 << (m-1)) if m else 0
    assert above >= target
    assert m == 0 or lower+tail < target
    # Enclose physical p by alternating Taylor partial sums for e^{-x}.
    # The resulting uncertainty in *any* fixed rank-tail acceptance set
    # is at most n*|delta p| by coupling the product Bernoulli strings.
    x = Fraction(2)*Fraction(str(mu))/n
    assert 0 < x <= 1
    terms = [(-x)**j/factorial(j) for j in range(41)]
    p_lo = (1-sum(terms))/2
    p_hi = (1-sum(terms[:-1]))/2
    assert p_lo <= p_hi
    slack = n*max(abs(p-p_lo),abs(p-p_hi))
    interval_certified = above-slack >= target and (m == 0 or lower+tail+slack < target)
    assert interval_certified
    return dict(N=n,s=s,p=float(p),p_N_decimal_60_digits=str(p_decimal),
                mu=mu,epsilon=eps,minimum_bells=m,
                physical_p_taylor_interval_rank_certified=interval_certified,
                physical_p_mass_slack=float(slack),
                captured_mass=float(above),previous_rank_mass=float(lower),
                neglected_probability_upper=float(tail),
                weight_cutoff=count.shape[0]-1,
                nonempty_syndromes=int(np.count_nonzero(count.sum(axis=0))))


def squared_fidelity_from_compression(V, sig):
    # V columns are *unnormalized* orthogonal target vectors.
    vals = np.linalg.eigvalsh(V.conj().T @ sig @ V)
    assert vals.min() > -1e-10
    return np.sqrt(np.maximum(vals, 0)).sum()**2


def fidelity_check(n, s, p, rng):
    h = columns(n, s)
    d = 1 << n
    syn = syndromes(h)
    w = np.array([p**x.bit_count()*(1-p)**(n-x.bit_count())
                  for x in range(d)])
    a = np.sqrt(w)
    labels = sorted(set(syn))
    K = len(labels)
    V = np.zeros((d, K))
    for i, z in enumerate(labels):
        V[syn == z, i] = a[syn == z]
    # Direct uniform-seed phase average in the maximally correlated
    # support, independent of sector construction.
    seeds = 1 << max(h).bit_length()
    direct = np.zeros((d, d))
    for u in range(seeds):
        phase = np.array([(-1)**(int(z & u).bit_count() % 2)
                          for z in syn])
        b = a*phase
        direct += np.outer(b, b)/seeds
    assert np.max(np.abs(V@V.T-direct)) < 3e-14
    assert abs(np.trace(direct)-1) < 1e-14
    count = counts_dp(h)
    max_excess = 0.
    max_discrepancy = 0.
    for R in (1, 2, 4, d):
        opt = mass_rank(count,n,p,R)
        sig = np.zeros((d,d))
        for z in labels:
            ix = np.where(syn == z)[0]
            top = sorted(ix,key=lambda j: -w[j])[:R]
            b = np.zeros(d)
            b[top] = a[top]
            # Mix weight ||b||^2 / opt times normalized pure state.
            sig += np.outer(b,b)/opt
        f2 = squared_fidelity_from_compression(V,sig)
        max_discrepancy = max(max_discrepancy,abs(f2-opt))
        assert abs(f2-opt) < 1e-12
        # Sample arbitrary rank-R bipartite pure-state mixtures. Their
        # diagonal coefficient-vector compression suffices to calculate
        # fidelity to this target, but the states themselves are not
        # restricted to the maximally correlated subspace.
        for _ in range(12):
            compressed = np.zeros((d,d),complex)
            for q in (.33,.67):
                X = rng.normal(size=(d,R))+1j*rng.normal(size=(d,R))
                Y = rng.normal(size=(d,R))+1j*rng.normal(size=(d,R))
                A = X@Y.T
                A /= np.linalg.norm(A)
                b = np.diag(A)
                compressed += q*np.outer(b,b.conj())
            f2 = squared_fidelity_from_compression(V,compressed)
            max_excess = max(max_excess,f2-opt)
            assert f2 <= opt+1e-12
    return dict(N=n,s=s,p=p,sector_density_discrepancy=float(np.max(abs(V@V.T-direct))),
                optimal_fidelity_discrepancy=max_discrepancy, sampled_rank_bound_excess=max_excess)


def random_unitary(d,rng):
    X = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(X)[0]


def causal_check(n,s,p,rng):
    # Use an arbitrary reference-entangled data input and public-history
    # dependent controls. Direct hidden-sign branch average is compared
    # with the unnormalized syndrome-pure-meter expansion.
    h = columns(n,s)
    seeds = 1 << max(h).bit_length()
    syn = syndromes(h)
    d = 8  # two data qubits + a reference
    Q = np.kron(np.diag([1,-1,-1,1]), np.eye(2))
    I = np.eye(d)
    a,b = np.sqrt(1-p),np.sqrt(p)
    psi = rng.normal(size=d)+1j*rng.normal(size=d)
    psi /= np.linalg.norm(psi)
    controls = {hist:random_unitary(d,rng) for l in range(1,n)
                for hist in product((-1,1),repeat=l)}
    maxerr = 0.
    total = 0.
    for reports in product((-1,1),repeat=n):
        direct = np.zeros((d,d),complex)
        for u in range(seeds):
            v = psi.copy()
            for i,sg in enumerate(reports):
                r = sg*(-1)**(int(u & h[i]).bit_count() % 2)
                v = ((a*I+r*b*Q)/np.sqrt(2))@v
                if i < n-1:
                    v = controls[reports[:i+1]]@v
            direct += np.outer(v,v.conj())/seeds
        # Expand chronological meter contractions for each excitation
        # string, then collect equal syndrome amplitudes before squaring.
        sectors = {}
        for x,z in enumerate(syn):
            v = psi.copy()
            for i,sg in enumerate(reports):
                v = ((sg*b*Q if x>>i&1 else a*I)/np.sqrt(2))@v
                if i < n-1:
                    v = controls[reports[:i+1]]@v
            sectors[z] = sectors.get(z,0)+v
        calc = sum(np.outer(v,v.conj()) for v in sectors.values())
        maxerr = max(maxerr,float(np.max(abs(direct-calc))))
        total += np.trace(direct).real
    assert maxerr < 2e-13 and abs(total-1) < 2e-13

    # Independent explicit fresh-input recovery: each true sign is
    # uniformly likely on |++>, and the correction produces a phase
    # vector with relative sign equal to the hidden error.
    plus=np.array([1.,1.])/np.sqrt(2)
    plusplus=np.kron(plus,plus)
    H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    X=np.array([[0.,1.],[1.,0.]])
    q2=np.diag([1,-1,-1,1])
    for e,sg in product((-1,1),repeat=2):
        out=((a*np.eye(4)+e*sg*b*q2)/np.sqrt(2))@plusplus
        assert abs(np.vdot(out,out).real-.5) < 1e-14
        if sg==-1:
            out=np.kron(X,np.eye(2))@out
        out=np.kron(H,H)@out*np.sqrt(2)
        assert np.max(abs(out-np.array([a,0.,0.,e*b])))<1e-14
    return dict(N=n,s=s,p=p,adaptive_branch_max_error=maxerr,total_probability=total,
                fresh_input_recovery="all four true/report-corruption sign cases checked")


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",type=Path)
    args=ap.parse_args()
    rng=np.random.default_rng(173)
    out=dict(independence=[],finite_costs=[],fidelity=[],causal=[])
    for n,s in ((2,0),(4,1),(8,1),(8,2),(16,1),(16,2),(32,1)):
        out['independence'].append(verify_limited_independence(n,s))
    for s in (0,1,2):
        for n in (4,8,16,32,64,128,256):
            if s==2 and n>128: continue
            cutoff=None if n<=64 else 10
            out['finite_costs'].append(checked_dp(n,s,.1,1.,cutoff))
        # k <= s zero-cost case including Poisson-CDF boundary k=0
        eps=(1-sum(exp(-1)/factorial(j) for j in range(s+1)))**.5
        case=checked_dp(16,s,eps,1.)
        assert case['minimum_bells']==0
        out['finite_costs'].append(case)
    for s in (0,1,2):
        out['fidelity'].append(fidelity_check(4,s,.19,rng))
        out['causal'].append(causal_check(4,s,.19,rng))
        out['fidelity'].append(fidelity_check(8,s,.08,rng))
    # iid fair error: H=I, each sector singleton even at zero tolerance.
    iid=[1<<i for i in range(8)]
    assert abs(mass_rank(counts_dp(iid),8,.25,1)-1)<1e-14
    out['iid_exact_zero_entanglement_checked']=True
    out['scope']="Finite tests only. The rank decisions and tail bounds are exact integers for the supplied 60-digit decimal p_N and decimal epsilon, with strict-margin interval certificates for the displayed physical p_N; not a general transcendental-equality algorithm. Analytic proofs establish arbitrary N and optimal LOCC claims."
    if args.output:
        args.output.write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))


if __name__=='__main__': main()
