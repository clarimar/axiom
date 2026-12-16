"""QST-P02-001: approximation rate of sigma' under a parameter budget (P02).

Proposition in the plan: E_N(R) <= (1/96 + o(1)) R^{-2} via the central difference,
whereas the forward difference of CTRL-004 only gives O(R^{-1}).
These checks confirm the constants numerically; the lower-bound question stays open.
"""

import mpmath as mp
import pytest

from axiom.controls.sigmoid import (
    central_difference,
    central_params,
    d3sigma,
    dsigma,
    euclidean_norm,
    forward_difference,
    forward_params,
    sup_error,
)

pytestmark = pytest.mark.P02

mp.mp.dps = 50


def test_sup_third_derivative_is_one_eighth():
    xs = mp.linspace(-30, 30, 6001)
    assert mp.almosteq(max(abs(d3sigma(x)) for x in xs), mp.mpf(1) / 8, rel_eps=1e-12)


@pytest.mark.parametrize("n", [10, 100, 1000])
def test_central_difference_taylor_bound(n):
    err = sup_error(lambda x: central_difference(n, x), dsigma)
    assert err <= 1 / (48 * mp.mpf(n) ** 2)


def test_central_rate_constant_tends_to_one_over_96():
    n = 10_000
    err = sup_error(lambda x: central_difference(n, x), dsigma, points=201)
    R = euclidean_norm(central_params(n))
    assert abs(err * R**2 - mp.mpf(1) / 96) < 1e-6


def test_forward_rate_is_first_order():
    ratios = []
    for n in [100, 1000, 10_000]:
        err = sup_error(lambda x: forward_difference(n, x), dsigma, points=201)
        ratios.append(err * euclidean_norm(forward_params(n)))
    # err * R converges to a positive constant: forward difference is only O(1/R)
    assert ratios[-1] > 0.05
    assert abs(ratios[-1] - ratios[-2]) < 1e-3
