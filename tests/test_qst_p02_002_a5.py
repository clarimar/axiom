"""Checks for QST-P02-002, A.5 and A.8 (projects/P02_existence/derivations/QST-P02-002_A5.md)."""

import numpy as np
import pytest

pytestmark = pytest.mark.P02


def sig(z):
    return 1.0 / (1.0 + np.exp(-z))


def dsig(z):
    s = sig(z)
    return s * (1.0 - s)


def test_steep_factor_normalization():
    """A.5: on I at distance delta from the transition, the normalized factor is within e^{-w delta} of 1."""
    I = np.linspace(0.2, 0.5, 301)
    for t in (-0.5, -5.0, 0.8, 4.0):
        for w in (20.0, 80.0, 320.0):
            n = w * (I - t)
            delta = np.min(np.abs(I - t))
            excess = np.exp(-n) if t < I[0] else np.exp(n)  # normalized factor minus 1, right / left
            assert np.max(excess) <= np.exp(-w * delta) * (1 + 1e-12)


def test_merging_basis_identity_and_limit():
    """A.8: g = c0 + a sigma(n2) + 2 c1 rho Delta exactly, and Delta -> (kx + h) sigma' as rho -> 0."""
    x = np.linspace(-1, 1, 2001)
    rng = np.random.default_rng(1)
    for rho in (1e-1, 1e-2, 1e-3):
        ang = rng.uniform(0, np.pi)
        om, h = rho * np.cos(ang), rho * np.sin(ang)
        wb, bb = 1 + rho, -rho
        c0, c1, c2 = rng.normal(size=3)
        n1, n2 = (wb + om) * x + bb + h, (wb - om) * x + bb - h
        g = c0 + c1 * sig(n1) + c2 * sig(n2)
        Delta = (sig(n1) - sig(n2)) / (2 * rho)
        assert np.max(np.abs(g - (c0 + (c1 + c2) * sig(n2) + 2 * c1 * rho * Delta))) < 1e-12
        lim = (np.cos(ang) * x + np.sin(ang)) * dsig(x)
        assert np.max(np.abs(Delta - lim)) < 3 * rho


def test_steep_neuron_cannot_fit_sigma_prime():
    """Consistency with A.5: best fit of sigma' by span{1, sigma(w1 x + b1), sigma(W(x - t))}, W = 200,
    over a grid of (w1, b1, t), stays far above the merging-pair errors (~1e-6 at moderate norms)."""
    opt = pytest.importorskip("scipy.optimize")
    x = np.linspace(-1, 1, 801)
    f = dsig(x)
    best = np.inf
    for w1 in np.linspace(0.0, 3.0, 13):
        for b1 in np.linspace(-2, 2, 9):
            for t in np.linspace(-1.2, 1.2, 13):
                V = np.column_stack([np.ones_like(x), sig(w1 * x + b1), sig(200 * (x - t))])
                cobj = np.array([0, 0, 0, 1.0])
                A = np.vstack([np.hstack([V, -np.ones((len(x), 1))]), np.hstack([-V, -np.ones((len(x), 1))])])
                res = opt.linprog(cobj, A_ub=A, b_ub=np.concatenate([f, -f]),
                                  bounds=[(None, None)] * 3 + [(0, None)], method="highs")
                best = min(best, res.x[-1])
    assert best > 1e-4
