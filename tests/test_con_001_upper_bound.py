"""CON-001 / QST-P02-001: checks for the upper-bound proof in
projects/P02_existence/derivations/QST-P02-001.md (P02).
"""

import mpmath as mp
import pytest
import sympy as sp

pytestmark = pytest.mark.P02

mp.mp.dps = 50
ALPHA = mp.mpf("0.1748647897")
DELTA = mp.mpf("-0.0178081885")
BETA = mp.mpf("0.0252810503")
M = {2: 1 / (6 * mp.sqrt(3)), 3: mp.mpf(1) / 8, 4: mp.mpf("0.127683921967802"), 5: mp.mpf(1) / 4}


def sig(t):
    return 1 / (1 + mp.e ** (-t))


def d1(t):
    return sig(t) * (1 - sig(t))


def d2(t):
    return d1(t) * (1 - 2 * sig(t))


def d3(t):
    return d1(t) * (1 - 6 * d1(t))


def rho(x):
    return d3(x) / 6 + ALPHA * x * d2(x) + DELTA * d1(x) + BETA


def theta(n):
    w = 1 + ALPHA / n**2
    c = (n / 2) * (1 + DELTA / n**2)
    return [BETA / n**2, c, w, 1 / n, -c, w, -1 / n]


def phi(th, x):
    return th[0] + th[1] * sig(th[2] * x + th[3]) + th[4] * sig(th[5] * x + th[6])


K = (ALPHA**2 * M[3] / 2 + abs(ALPHA) * M[4] / 6 + abs(ALPHA * DELTA) * M[2]
     + abs(DELTA) * M[3] / 6 + (1 + abs(DELTA)) * M[5] / 120)
XS = mp.linspace(-1, 1, 201)


def test_derivative_suprema():
    s = sp.symbols("s")
    polys = [s]
    for _ in range(5):
        polys.append(sp.expand(sp.diff(polys[-1], s) * s * (1 - s)))
    for k in (2, 3, 4, 5):
        p = sp.lambdify(s, polys[k], "mpmath")
        grid_max = max(abs(p(mp.mpf(i) / 20000)) for i in range(20001))
        assert grid_max <= M[k] * (1 + mp.mpf(10) ** -12)
        assert grid_max >= M[k] * (1 - mp.mpf(10) ** -6)


@pytest.mark.parametrize("n", [3, 10, 100, 1000])
def test_lemma1_remainder_within_K(n):
    n = mp.mpf(n)
    th = theta(n)
    rem = max(abs(phi(th, x) - d1(x) - rho(x) / n**2) for x in XS)
    assert n**4 * rem <= K


@pytest.mark.parametrize("n", [1, 10, 1000])
def test_lemma2_norm_bound(n):
    n = mp.mpf(n)
    c_prime = 2 + max(DELTA, 0) + DELTA**2 / 2 + 4 * abs(ALPHA) + 2 * ALPHA**2 + 2 + BETA**2
    assert sum(t**2 for t in theta(n)) <= n**2 / 2 + c_prime


def test_lemma3_pole_orders():
    w = sp.symbols("w")
    z = w + sp.I * sp.pi
    s = 1 / (1 + sp.exp(-z))
    d1s = sp.diff(s, w)
    d2s = sp.diff(s, w, 2)
    d3s = sp.diff(s, w, 3)
    assert sp.limit(w**4 * d3s, w, 0) != 0          # order 4
    assert sp.limit(w**4 * z * d2s, w, 0) == 0      # order <= 3
    assert sp.limit(w**4 * d1s, w, 0) == 0          # order 2


def test_constant_converges_to_c_star_interval():
    n = mp.mpf(1000)
    th = theta(n)
    err = max(abs(phi(th, x) - d1(x)) for x in XS)
    r2 = sum(t**2 for t in th)
    assert mp.mpf("2.1651e-6") <= r2 * err <= mp.mpf("2.1806e-6") * (1 + 2 * 10 / n)
