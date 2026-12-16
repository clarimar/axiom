"""CTRL-004: non-closedness of fixed-width sigmoid networks and parameter divergence (P02).

Checks the ingredients of the proof: the forward-difference approximation rate and the
pole orders of sigma and sigma' at i*pi. Parameter divergence follows from these by
compactness and is not tested numerically.
"""

import mpmath as mp
import pytest
import sympy as sp

from axiom.controls.sigmoid import dsigma, forward_difference, sup_error

pytestmark = pytest.mark.P02

mp.mp.dps = 40
SIGMA2_SUP = 1 / (6 * mp.sqrt(3))  # sup |sigma''|


@pytest.mark.parametrize("n", [10, 100, 1000])
def test_forward_difference_within_taylor_bound(n):
    err = sup_error(lambda x: forward_difference(n, x), dsigma)
    assert err <= SIGMA2_SUP / (2 * n)


def test_sup_sigma_second_derivative():
    t = sp.symbols("t", real=True)
    s = 1 / (1 + sp.exp(-t))
    d2 = sp.diff(s, t, 2)
    crit = mp.findroot(lambda x: mp.diff(lambda y: 1 / (1 + mp.e ** (-y)), x, 3), 1.3)
    assert mp.almosteq(abs(sp.lambdify(t, d2, "mpmath")(crit)), SIGMA2_SUP, rel_eps=1e-20)


def test_pole_orders_at_i_pi():
    z = sp.symbols("z")
    s = 1 / (1 + sp.exp(-z))
    w = sp.symbols("w")  # w = z - i*pi
    s_local = sp.simplify(s.subs(z, w + sp.I * sp.pi))
    ds_local = sp.simplify(sp.diff(s, z).subs(z, w + sp.I * sp.pi))
    # sigma: simple pole with residue 1; sigma': double pole with coefficient -1
    assert sp.limit(w * s_local, w, 0) == 1
    assert sp.limit(w**2 * ds_local, w, 0) == -1
    assert sp.limit(w * ds_local, w, 0) in (sp.oo, -sp.oo, sp.zoo)
