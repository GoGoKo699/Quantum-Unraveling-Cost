# Temporally correlated sign errors: a finite-diagnostic obstruction

## Question and matched interface

Retain the complete chronological parity-monitoring experiment of
[the model](model.md), including all quantum outputs, public reports and
causal interventions. Keep the same deterministic initial Bell-pair
supply, free local operations and classical communication, and whole-process
purified distance. The ideal slot with true sign $`r_i`$ has Kraus operator

```math
M_{r_i}=(\sqrt{1-p}\,I+r_i\sqrt p\,Z_AZ_B)/\sqrt2.
```

Fix a known binary matrix $`H`$ with $`N`$ columns, say $`h_i`$. Before the run
sample a uniform, hidden binary seed $`u`$ of length equal to the number
of rows. Instead of reporting $`r_i`$, report
$`s_i=(-1)^{u\cdot h_i}r_i`$. Assume $`0\le p\le1/2`$ as in the original meter. The seed is independent of the supplied
data; the simulator must reproduce the unconditional experiment and
does not furnish the seed to the users. The true readout and conditional
quantum backaction are unchanged. The input-independent error pattern may
have long temporal memory; no stationarity or short-correlation-time
assumption is made.

Compare with independently corrupted fair signs, namely $`H=I_N`$.
Both unread processes, including arbitrary causal interventions without
access to the corrupted reports, are the same product of the original
local-Pauli mixtures. Independent fair corruption also admits a
zero-Bell-pair simulation with all reports present. The question is
whether matching any fixed number of noise-sign marginals can certify
that same free simulation.

## Exact finite-rank theorem

Write

```math
w_x=(1-p)^{N-|x|}p^{|x|},\qquad
\lambda_z=\sum_{x:Hx=z}w_x,\qquad
|v_z\rangle=\sum_{x:Hx=z}\sqrt{w_x}\,|x,x\rangle.
```

For a syndrome $`z`$ and integer $`R\ge1`$, let $`S_z(R)`$ be the sum of the
largest $`R`$ weights $`w_x`$ with $`Hx=z`$ (all weights if fewer exist). Then
the minimum initial Bell supply at error $`0\le\varepsilon\lt 1`$ is exactly

```math
\boxed{
 C_{P,H}^{\varepsilon}(N,p)
 =\min\{m\in\mathbb Z_{\ge0}:\,\sum_z S_z(2^m)\ge1-\varepsilon^2\}.
}
```

This identity concerns the whole causal process, even under arbitrary
adaptive inputs, including arbitrary protected references. It is not an
average-success cost or an independent approximation to each slot.

### Two-way resource equivalence

The hidden sign distribution induces the joint meter state

```math
\Omega_H=\mathbb E_u|\Phi_u\rangle\langle\Phi_u|,
```

where

```math
|\Phi_u\rangle=\sum_x\sqrt{w_x}(-1)^{u\cdot Hx}|x,x\rangle.
```

Equivalently, in product form,

```math
|\Phi_u\rangle=\bigotimes_{i=1}^N
 \big(\sqrt{1-p}|00\rangle+(-1)^{u\cdot h_i}\sqrt p|11\rangle\big).
```

By orthogonality of binary characters,

```math
\Omega_H=\sum_z|v_z\rangle\langle v_z|.
```

The vectors are unnormalized and orthogonal with total squared norm
one. Their normalized versions have local support on the computational
strings of their syndrome, on each side. They are thus locally
distinguishable through projectors onto syndrome subspaces without
destroying the within-sector coherence.

In the established controlled-$`Z`$/local-$`X`$ meter circuit, a meter with
the flipped sign in its second amplitude implements branch $`M_{(-1)^{u\cdot h_i}s_i}`$
when product readout $`s_i`$ is reported. Conditioned on the fixed seed,
the pure product meter implements all slots in chronological order with
exactly those branch maps. Averaging over the seed proves exact
simulation using $`\Omega_H`$. This remains true for tests that adapt
later inputs to past reports. More generally, running the very same
circuit with any initial joint meter state defines a CPTP mapping from
that state into each causal tester's final output, including all
classical records. Thus a purified-distance approximation to
$`\Omega_H`$ controls the whole-process error by contractivity.

Conversely, the established fresh-product tester at each slot supplies
$`|++\rangle`$, archives the quantum output, applies the correction
determined by the *reported* sign (Alice's $`X`$ for $`s_i=-1`$), and uses
local Hadamards. For each fixed seed and each observed sign string,
the corrected archived state is $`|\Phi_u\rangle`$. Indeed each true
sign is fair conditioned on the seed, because $`|++\rangle`$ and
$`Z_AZ_B|++\rangle`$ are orthogonal. The corrected relative phase is
$`r_i s_i=(-1)^{u\cdot h_i}`$. The joint sign distribution is fair
conditioned on the seed since these inputs are fresh, so averaging and
discarding the reports recovers $`\Omega_H`$ exactly. This tester is LOCC,
supplies no initial entanglement and counts every branch. An accepted
process approximation therefore yields a state within the specified
purified distance of $`\Omega_H`$ by applying this same tester.

### Optimal deterministic Bell supply

For any integer $`R`$, the states obtainable from a maximally entangled
pair of dimension $`R`$ by deterministic LOCC are exactly the bipartite
states of Schmidt number at most $`R`$. For necessity, each LOCC branch
has Schmidt rank at most $`R`$, and local discards and classical mixing
preserve this bound. For sufficiency, take a finite pure-state
decomposition of the state with all Schmidt ranks at most $`R`$, sample
its label using shared randomness and perform deterministic pure-state
conversion from the maximally entangled resource by majorization.
For Bell supply $`m`$, substitute $`R=2^m`$ throughout; all catalyst and
unused-pair resources are included as in the existing model.

Let $`\sigma`$ have Schmidt number at most $`R`$. Locally measure the
syndrome projectors on each laboratory's $`N`$ archived meter qubits,
forget the measurement outcomes, and call the result $`\bar\sigma`$.
This local pinching leaves $`\Omega_H`$ invariant, never increases
Schmidt number, and cannot decrease root fidelity with $`\Omega_H`$.
Write $`q_z`$ for the probability of both measured syndromes equaling
$`z`$. Their sum may be below one because mismatched sectors are
allowed for an arbitrary approximant. The normalized matching block
$`\sigma_z`$ has Schmidt number at most $`R`$. In that block the normalized
target is $`|\psi_z\rangle=|v_z\rangle/\sqrt{\lambda_z}`$, for
$`\lambda_z>0`$. The pure-state Schmidt-overlap bound in
[the existing Bell cost](bell_cost.md) gives

```math
\langle\psi_z|\sigma_z|\psi_z\rangle
\le S_z(R)/\lambda_z.
```

Direct-sum fidelity and Cauchy-Schwarz now imply

```math
\begin{aligned}
F(\sigma,\Omega_H)
 &\le F(\bar\sigma,\Omega_H)\\
 &\le \sum_{z}\sqrt{q_z S_z(R)}
 \le \sqrt{\sum_z S_z(R)}.
\end{aligned}
```

No successful branch is renormalized and counted for free: the second
inequality includes its probability $`q_z`$, and the third uses
$`\sum_z q_z\le1`$. Zero-weight sectors contribute zero.

Conversely let $`S=\sum_z S_z(R)`$ and prepare a classical mixture as
follows. Choose syndrome $`z`$ with probability $`S_z(R)/S`$, then
deterministically prepare the normalized truncation of $`|v_z\rangle`$
to its $`R`$ largest components. This uses a fixed supply of $`\lceil \log_2 R\rceil`$ Bell pairs regardless of the selected sector, and the
sampled label remains inside the simulator. Each pure state has
Schmidt rank at most $`R`$. The squared root fidelity of this normalized
mixture with $`\Omega_H`$ equals $`S`$ exactly: the conditional squared
overlap is $`S_z(R)/\lambda_z`$, and the direct-sum fidelity is
$`\sum_zS_z(R)/\sqrt S=\sqrt S`$. Contractivity gives the stated upper
bound on process error; the tester and preceding converse give the
matching lower bound, because purified error at most $`\varepsilon`$
means squared root fidelity at least $`1-\varepsilon^2`$.

The theorem is therefore exact, not an optimization restricted to
independent meters, pure simulator states, or measurement-by-measurement
error guarantees.

## A family matching arbitrarily many local diagnostics

Set $`N=2^\ell`$ and label the $`N`$ slots by distinct binary-extension-field
elements $`v\in\mathbb F_N`$. For any fixed integer $`s\ge0`$, take the
binary columns

```math
h_v=(1,v,v^3,\ldots,v^{2s-1}),
```

expanding each field coordinate in a fixed binary basis. For $`s=0`$ this
is just a single row of ones. The seed has at most $`1+s\ell`$ bits;
redundant rows do not affect a uniform character average. This is an
extended binary BCH parity-check construction (the odd-power matrix
for the nonzero field elements and its use in constructing limited-
independence bits is classical; see the attribution below). Including
the zero field element is convenient for $`N=2^\ell`$ slots.

Any nonempty binary dependence of at most $`2s+1`$ distinct columns
would have even size $`L\le2s`$ by the first row. The remaining rows
would give vanishing odd power sums through exponent $`2s-1`$. Each
even positive exponent below $`2s`$ is an odd power times a power of
two; Frobenius in characteristic two then gives its vanishing power
sum as well. The sum of zeroth powers vanishes because $`L`$ is even.
Consequently the $`L\times L`$ Vandermonde matrix of the distinct
field elements, with rows of exponents $`0,\ldots,L-1`$, annihilates
the vector of all ones, contradicting its invertibility. For $`s=0`$ the
first row directly excludes a dependence of size one.

Every subset of up to $`2s+1`$ columns is therefore binary linearly
independent, so its dot products with a uniform seed have exactly
independent fair binary values. The corrupted-sign pattern has the
same joint law as iid fair corruption on every such selected subset,
arbitrary gaps included. This is not a claim that full process tests
retaining outputs or reports from other slots are indistinguishable.
If only those selected slots are used for record-access tests and all
other signs are unavailable, unread operations at the unused slots
do not reveal the hidden seed; the selected instrument marginals are
then exactly the same because they are determined by the common
input-independent marginal sign-error law.

### Fixed-duration optimal Bell law

Retain the project's exact semigroup discretization
$`p_N=(1-e^{-2\mu/N})/2`$, fixed $`\mu>0`$, and fixed positive
$`\varepsilon\lt 1`$. Define the usual Poisson quantile

```math
k=\min\{j\ge0:\Pr[\mathrm{Pois}(\mu)\le j]\ge1-\varepsilon^2\}.
```

For the BCH-derived sign family above, the following sharp logarithmic
law holds along $`N=2^\ell`$ as $`\ell\to\infty`$ for fixed $`s,\mu,\varepsilon`$:

```math
\boxed{
 C_{P,H}^{\varepsilon}(N,p_N)
 = (k-s)_+\log_2 N+O_{s,\mu,\varepsilon}(1).
}
```

If $`k\le s`$, the cost is exactly zero for every $`N`$ in this family,
not merely bounded as $`N`$ grows. Independent fair signs likewise
cost zero for every $`N`$, error included, regardless of $`k`$.

To prove the upper bound, no two different strings of weight at most
$`s`$ can share a syndrome, because their nonzero difference has weight
at most $`2s`$. In a fixed syndrome, two distinct supports of equal
weight $`j>s`$ must have intersection at most $`j-s-1`$, since their
difference would otherwise have even weight at most $`2s`$. Hence
each $`(j-s)`$-subset of the $`N`$ slots belongs to at most one of the
weight-$`j`$ supports in that syndrome. The number of such supports is
at most $`\binom N{j-s}/\binom j s=O_{j,s}(N^{j-s})`$. For $`k>s`$
it follows that every sector has at most $`O_{k,s}(N^{k-s})`$ strings
of weight at most $`k`$; for $`k\le s`$ it has at most one. Retaining
all of them captures the full binomial CDF through weight $`k`$.

The [existing Poisson comparison](poisson_limit.md) uses iid
$`X_i\sim\mathrm{Pois}(\mu/N)`$ and $`Y_i=X_i\bmod2`$ to
couple $`\sum_iY_i\sim\mathrm{Bin}(N,p_N)`$ below
$`\sum_iX_i\sim\mathrm{Pois}(\mu)`$ pointwise. Thus the
captured probability is at least $`1-\varepsilon^2`$ at every $`N`$,
including when this tolerance is exactly on a Poisson CDF boundary.
The finite-rank theorem gives the upper bound and zero-cost case.

For $`k>s`$, let $`F_N`$ be the binomial CDF, and
$`w_{k,N}=(1-p_N)^{N-k}p_N^k`$ the probability of an individual
weight-$`k`$ string. There are at most $`2N^s`$ syndromes. Since
$`0\lt p_N\lt 1/2`$, each retained string of weight at least $`k`$ has weight
at most $`w_{k,N}`$. Therefore

```math
\sum_z S_z(R)\le F_N(k-1)+2N^s R w_{k,N}.
```

The first term converges to a number strictly less than
$`1-\varepsilon^2`$ by definition of $`k`$. The second uses
$`w_{k,N}\sim e^{-\mu}\mu^kN^{-k}`$. Meeting the same fidelity
criterion forces $`R=\Omega_{s,\mu,\varepsilon}(N^{k-s})`$.
Together with the upper, taking the Bell-pair ceiling proves the
stated law. No fixed positive error has been silently identified with
the zero-error limit.

### Examples and consequences

- A common hidden fair sign ($`s=0`$) completely erases one-slot contrast,
  yet the cost has *the same* $`k\log_2N+O(1)`$ coefficient as the
  fully efficient record. The independent zero-efficiency instrument
  remains free.
- The affine family $`h_v=(1,v)`$ ($`s=1`$) has exactly independent fair
  marginal sign errors on up to three arbitrary slots, yet its Bell
  coefficient is $`(k-1)_+`$. At $`\mu=1,\varepsilon=0.1`$ this gives
  $`3\log_2N+O(1)`$ rather than zero, since $`k=4`$.
- The next family $`h_v=(1,v,v^3)`$ matches up to five sign marginals
  and has coefficient $`(k-2)_+`$; for the same example it gives
  $`2\log_2N+O(1)`$. Every prescribed fixed diagnostic order is covered
  by choosing $`s`$ large enough, with divergence when the tolerance
  requires the corresponding $`k>s`$. This is an existence theorem for
  the specified correlated law, not a universal cost formula for all
  limited-independence errors.

Thus zero marginal efficiency, even supplemented by any prescribed
finite collection order of flag calibrations, need not determine
whether the complete causal process is expensive in Bell supply.
The record/no-record distinction is an operational joint-resource
question; unnoticed correlations can change it radically. The
bound concerns hidden, temporally nonlocal but classically generated
sign corruption; it does not turn this engineered law into a generic
laboratory error claim. All meter storage and local preparation remain
free exactly as in the original resource account.

## Attribution and comparison

- N. Alon, L. Babai and A. Itai, *A fast and simple randomized parallel
  algorithm for the maximal independent set problem*, J. Algorithms 7,
  567–583 (1986), DOI [10.1016/0196-6774(86)90019-2](https://doi.org/10.1016/0196-6774(86)90019-2),
  Proposition 6.5, explicitly uses the odd-power BCH parity-check
  matrix to construct uniform limited-independent bits. The same
  construction with the zero coordinate included is the inherited
  algebraic ingredient here, justified directly above.
- T. Theurer, K. Fang and G. Gour, *Single-shot entanglement manipulation
  of states and channels revisited*, IEEE Trans. Inf. Theory 71, 5330–5360
  (2025), [arXiv:2312.17088](https://arxiv.org/abs/2312.17088).
  The retrieved author manuscript's Appendix B, equations B70–B71,
  explicitly identifies attainable LOCC states from rank $`R`$
  maximally entangled input with Schmidt number at most $`R`$ and
  optimizes squared fidelity accordingly. The present exact
  sector-sum evaluation is a specialization, and the added
  contribution is its evaluation for the shrinking-slot process,
  including the paired identical finite-order diagnostics and the
  different paid Bell supply. No general new dilution theorem is
  claimed. Bäuml, Das, Wang and Wilde,
  [arXiv:1907.04181](https://arxiv.org/abs/1907.04181), and the meter
  references of the existing account supply the independent
  simulation/recovery ingredients.
- [Quantum-Phase-Drift-Capacity](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/3860b81d41bcd3fba95311e9a54c26d10156a725/science/indistinguishability.md)
  already gives exact selected-carrier indistinguishability for three
  and higher prescribed orders for phase channels with different
  communication rates. [Temporal-Parity-Memory](https://github.com/GoGoKo699/Temporal-Parity-Memory/tree/225b1b037bbca486dae1867c5abf390e2a758389)
  already compares weak rotations with hidden parity and memory-
  dependent discrimination cost. [Correlated-Erasure-Capacity](https://github.com/GoGoKo699/Correlated-Erasure-Capacity/tree/80e01317d45c7bb7538228cab5504939a157ad84)
  compares pairwise-independent flagged erasures and channel capacity.
  The distinction here is the deterministic initial entanglement supply
  of two remote laboratories for simulation of the full recorded weak
  instrument, not a channel-communication or discrimination-rate result.
  The generic insufficiency of low-order correlations is inherited;
  this is a specified quantitative implementation-cost consequence.

## Finite checks

Run [the accompanying verifier](../tools/verify_correlated_sign_cost.py) with Python 3
and NumPy. It checks the BCH-column sums and exact uniform seed marginals,
compares syndrome histograms from brute enumeration and an independent
weight-by-syndrome dynamic program, verifies within-sector packing counts,
and evaluates the finite optimal-rank criterion. The large-$`N`$ runs
truncate only the high-weight tail, retaining an explicit upper bound on
the omitted probability and checking both adjacent candidate Bell supplies.
All rank decisions and tail calculations use exact integers for the supplied
60-digit decimal approximation to the physical Schmidt probability. For the
displayed cases the rank decisions are additionally certified by enclosing the
physical probability with consecutive alternating Taylor sums for the exponential.
A product Bernoulli coupling changes any fixed set of strings’ probability by at
most the sum of coordinate-level probability differences; the strict adjacent-rank
margins dominate this bound. This is not a general transcendental-equality
algorithm; the analytical Poisson coupling controls those boundaries.

For the specified $`\mu=1`$, $`\varepsilon=0.1`$,
the tested counts are:

| Slots | Common sign (one-wise) | Affine (three-wise) | Five-wise |
|---:|---:|---:|---:|
| 16 | 10 | 6 | 2 |
| 32 | 14 | 9 | 4 |
| 64 | 19 | 13 | 7 |
| 128 | 23 | 16 | 9 |

The same IID fair comparator is exactly free at every count. The matrix
tests directly average uniform seed phases and compare their density to
the sector decomposition at four and eight slots. The largest discrepancy
was below $`8\times10^{-16}`$. Squared fidelity of the explicit
rank-truncated mixture agreed with the analytical formula below
$`7\times10^{-16}`$; sampled rank-constrained approximants did not
exceed it. These sampled checks do not prove the converse.

For four slots, a separate chronological calculation with history-dependent
unitary controls and a reference-entangled input compares every report
branch obtained by direct hidden-sign Kraus averaging to the sector-meter
expansion. The largest matrix discrepancy was below
$`3\times10^{-17}`$ and total probability equaled one to floating
precision. A direct one-slot fresh-input calculation verifies the correction
for each true/reported sign relation. See the [recorded JSON](../verification/correlated_sign_results.json) for the full
test extent. The arbitrary-LOCC converse and asymptotic law remain
analytical statements.
