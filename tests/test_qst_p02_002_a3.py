"""Checks for QST-P02-002, sublemma A.3 (projects/P02_existence/derivations/QST-P02-002_A3.md)."""

import math

import numpy as np
import pytest

pytestmark = pytest.mark.P02

X = np.linspace(-1.0, 1.0, 4001)
RNG = np.random.default_rng(20261218)


def sig(z):
    return 1.0 / (1.0 + np.exp(-z))


def dsig(z):
    s = sig(z)
    return s * (1.0 - s)


def test_network_times_denominator_is_exponential_sum():
    """g*D lies in span{1, e^{-w1 x}, e^{-w2 x}, e^{-(w1+w2) x}} (key identity)."""
    for _ in range(20):
        c0, c1, c2 = RNG.normal(size=3) * 3
        w1, w2 = RNG.uniform(-2, 2, size=2)
        b1, b2 = RNG.uniform(-3, 3, size=2)
        g = c0 + c1 * sig(w1 * X + b1) + c2 * sig(w2 * X + b2)
        a1, a2 = math.exp(-b1), math.exp(-b2)
        D = (1 + a1 * np.exp(-w1 * X)) * (1 + a2 * np.exp(-w2 * X))
        # exact coefficients from the identity
        N = (c0 + c1 + c2) + (c0 + c2) * a1 * np.exp(-w1 * X) + (c0 + c1) * a2 * np.exp(-w2 * X) \
            + c0 * a1 * a2 * np.exp(-(w1 + w2) * X)
        assert np.max(np.abs(g * D - N)) <= 1e-12 * np.max(np.abs(N)) + 1e-12


def test_slow_denominator_almost_constant():
    """Lemma Q: |D(x)/D(0) - 1| <= e^{|w1|+|w2|} - 1, for any biases."""
    for _ in range(200):
        w1, w2 = RNG.uniform(-0.3, 0.3, size=2)
        b1, b2 = RNG.uniform(-30, 30, size=2)
        a1, a2 = math.exp(-b1), math.exp(-b2)
        D = (1 + a1 * np.exp(-w1 * X)) * (1 + a2 * np.exp(-w2 * X))
        D0 = (1 + a1) * (1 + a2)
        assert np.max(np.abs(D / D0 - 1)) <= math.expm1(abs(w1) + abs(w2)) * (1 + 1e-12)


def _divided_difference_exp(nodes, x):
    """[t_1..t_j] e^{t x} (divided difference in t), confluent nodes allowed.

    Opitz formula: the divided differences of f at the nodes are the entries of f(J), J lower
    bidiagonal with the nodes on the diagonal and ones below; here f(t) = e^{t x}."""
    from scipy.linalg import expm

    j = len(nodes)
    J = np.diag(nodes) + np.diag(np.ones(j - 1), -1)
    out = np.empty_like(x)
    for i, xi in enumerate(x):
        out[i] = expm(xi * J)[j - 1, 0]
    return out


def test_hermite_genocchi_bound():
    """Lemma P: |phi_j - x^{j-1}/(j-1)!| <= |x|^{j-1}/(j-1)! (e^{tau*|x|}-1), confluent nodes included."""
    pytest.importorskip("scipy")
    xs = np.linspace(-1, 1, 41)
    for _ in range(10):
        w1, w2 = RNG.uniform(-0.2, 0.2, size=2)
        if RNG.random() < 0.3:
            w2 = w1  # confluent case
        nodes = np.array([0.0, -w1, -w2, -(w1 + w2)])
        tau = np.max(np.abs(nodes))
        for j in range(1, 5):
            phi = _divided_difference_exp(nodes[:j], xs)
            m = xs ** (j - 1) / math.factorial(j - 1)
            bound = np.abs(xs) ** (j - 1) / math.factorial(j - 1) * np.expm1(tau * np.abs(xs))
            assert np.all(np.abs(phi - m) <= bound + 1e-13)


def _dist_to_polys(f, deg, grid):
    """Best uniform approximation error of f on grid by polynomials of degree <= deg (LP)."""
    scipy_opt = pytest.importorskip("scipy.optimize")
    V = np.vander(grid, deg + 1, increasing=True)
    n = deg + 1
    # minimize t s.t. |f - V a| <= t
    cobj = np.zeros(n + 1)
    cobj[-1] = 1.0
    A = np.vstack([np.hstack([V, -np.ones((len(grid), 1))]), np.hstack([-V, -np.ones((len(grid), 1))])])
    b = np.concatenate([f, -f])
    res = scipy_opt.linprog(cobj, A_ub=A, b_ub=b, bounds=[(None, None)] * n + [(0, None)], method="highs")
    assert res.status == 0
    return res.x[-1]


def test_case_i_lower_bound_positive():
    """Case (i): liminf ||g - sigma'|| >= dist(sigma', P_3) > 0. Value recorded in the derivation."""
    grid = np.linspace(-1, 1, 2001)
    d3 = _dist_to_polys(dsig(grid), 3, grid)
    assert 1.06e-3 < d3 < 1.07e-3  # 1.0637e-3 (equals dist to P_2: sigma' is even)


def test_case_ii_affine_plus_neuron_is_not_sigma_prime():
    """Case (ii): dist(sigma', span{1, x, sigma(w x + b)}) > 0 for (w, b) on a grid (consistency check)."""
    grid = np.linspace(-1, 1, 801)
    f = dsig(grid)
    scipy_opt = pytest.importorskip("scipy.optimize")
    best = np.inf
    for w in np.linspace(-6, 6, 25):
        for b in np.linspace(-4, 4, 17):
            V = np.column_stack([np.ones_like(grid), grid, sig(w * grid + b)])
            cobj = np.array([0, 0, 0, 1.0])
            A = np.vstack([np.hstack([V, -np.ones((len(grid), 1))]), np.hstack([-V, -np.ones((len(grid), 1))])])
            res = scipy_opt.linprog(cobj, A_ub=A, b_ub=np.concatenate([f, -f]),
                                    bounds=[(None, None)] * 3 + [(0, None)], method="highs")
            best = min(best, res.x[-1])
    assert best > 1e-6
