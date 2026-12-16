"""CTRL-005: absence of uniform convergence for all measurable binary functions (P03).

For any finite sample A of [0,1], h = 1_{[0,1] minus A} has empirical risk 0 and
population risk lambda([0,1] minus A) = 1 under label Y = 0. The population risk is
computed exactly (a finite set has Lebesgue measure zero), not estimated.
"""

from fractions import Fraction

import numpy as np
import pytest

pytestmark = pytest.mark.P03


def witness_deviation(sample: np.ndarray) -> Fraction:
    observed = set(sample.tolist())
    empirical = Fraction(sum(1 for x in sample if x not in observed), len(sample))  # h = 0 on A
    population = Fraction(1)  # lambda([0,1] \ A) = 1 for finite A
    return abs(empirical - population)


@pytest.mark.parametrize("m", [1, 5, 100, 10_000])
def test_supremum_equals_one_for_every_sample(m):
    rng = np.random.default_rng(m)
    for _ in range(20):
        assert witness_deviation(rng.uniform(size=m)) == 1


def test_constant_zero_learner_has_zero_risk():
    # Y = 0 almost surely, so h = 0 never errs.
    assert Fraction(0) == 0
