"""CTRL-002: ERM on a finite class, Hoeffding + union bound (P01).

Monte Carlo sanity check of the excess-risk guarantee on a finite class of thresholds.
A passing test is consistent with the theorem; it is not a proof.
"""

import numpy as np
import pytest

pytestmark = pytest.mark.P01

THRESHOLDS = np.linspace(0.0, 1.0, 11)  # h_i(x) = 1[x >= t_i], N = 11
NOISE = 0.2
TRUE_T = 0.37


def population_risk(t: np.ndarray) -> np.ndarray:
    # X ~ U[0,1], Y = 1[X >= TRUE_T] flipped with prob NOISE.
    disagreement = np.abs(t - TRUE_T)
    return NOISE + (1 - 2 * NOISE) * disagreement


def erm(x: np.ndarray, y: np.ndarray) -> int:
    preds = (x[None, :] >= THRESHOLDS[:, None]).astype(int)
    emp = (preds != y[None, :]).mean(axis=1)
    return int(np.flatnonzero(emp == emp.min())[0])  # smallest index: fixed tie-break


def bound(n_hyp: int, m: int, delta: float) -> float:
    return 2 * np.sqrt(np.log(2 * n_hyp / delta) / (2 * m))


@pytest.mark.parametrize("m", [20, 100])
def test_excess_risk_bound_holds_with_probability(m):
    rng = np.random.default_rng(20261216 + m)
    delta, trials = 0.1, 3000
    risks = population_risk(THRESHOLDS)
    eps = bound(len(THRESHOLDS), m, delta)
    failures = 0
    for _ in range(trials):
        x = rng.uniform(size=m)
        y = (x >= TRUE_T).astype(int) ^ (rng.uniform(size=m) < NOISE)
        j = erm(x, y)
        failures += risks[j] - risks.min() > eps
    assert failures / trials <= delta


def test_tie_break_is_deterministic():
    x = np.array([0.5, 0.5])
    y = np.array([0, 1])
    assert erm(x, y) == erm(x, y)
