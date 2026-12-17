"""Exact small-sector and chronological checks for the correlated-sign law."""
from collections import defaultdict
from fractions import Fraction
from math import comb
import unittest
import numpy as np

from tools.verify_correlated_sign_cost import (
    columns, counts_dp, mass_rank_exact, syndromes,
    verify_limited_independence, fidelity_check, causal_check,
)


class CorrelatedSignCostTests(unittest.TestCase):
    def test_affine_four_slot_exact_worked_example(self):
        p = Fraction(19,100)
        count = counts_dp(columns(4,1))
        self.assertEqual(mass_rank_exact(count,4,p,1), Fraction(905418,1000000))
        self.assertEqual(mass_rank_exact(count,4,p,2), 1)
        self.assertEqual(mass_rank_exact(counts_dp([1,2,4,8]),4,p,1),1)

    def test_brute_sector_weights_against_dp(self):
        for n,s in ((4,0),(4,1),(8,1),(8,2)):
            h=columns(n,s)
            p=Fraction(1,7)
            count=counts_dp(h)
            weights=defaultdict(list)
            for x,z in enumerate(syndromes(h)):
                weights[int(z)].append(p**x.bit_count()*(1-p)**(n-x.bit_count()))
            for R in range(1,9):
                brute=sum(sum(sorted(ws,reverse=True)[:R]) for ws in weights.values())
                self.assertEqual(mass_rank_exact(count,n,p,R),brute)
            self.assertEqual(sum(int(count[j].sum()) for j in range(n+1)),2**n)

    def test_affine_and_fivewise_marginals(self):
        for n,s in ((4,1),(8,2)):
            result=verify_limited_independence(n,s)
            self.assertEqual(result["explicit_seed_joint_checks"],sum(comb(n,j) for j in range(1,2*s+2)))

    def test_matrix_and_history_dependent_branches(self):
        rng=np.random.default_rng(173)
        for s in (0,1,2):
            self.assertLess(fidelity_check(4,s,.19,rng)["optimal_fidelity_discrepancy"],1e-12)
            self.assertLess(causal_check(4,s,.19,rng)["adaptive_branch_max_error"],1e-12)
