"""Checks for QST-P02-002, Lemma B (projects/P02_existence/derivations/QST-P02-002_B.md)."""

import numpy as np
import pytest

pytestmark = pytest.mark.P02

X = np.linspace(-1.0, 1.0, 2001)


def dsig(x):
    e = np.exp(-x)
    return e / (1.0 + e) ** 2


def Q(v, x):
    return sum((-np.exp(-x)) ** j for j in range(v))


def test_factorization_odd_weights():
    """1 + e^{-v x} = (1 + e^{-x}) Q_v for odd v."""
    for v in (1, 3, 5, 7):
        lhs = 1 + np.exp(-v * X)
        assert np.max(np.abs(lhs - (1 + np.exp(-X)) * Q(v, X))) < 1e-13 * np.max(np.abs(lhs))


def test_numerator_for_odd_weights():
    """sigma' D_* = (1/4) e^{-x} Q_{w1} Q_{w2}, with exponents -1..-(w1+w2-1) and nonzero coefficients."""
    for w1 in (1, 3, 5):
        for w2 in (1, 3, 5):
            Dstar = (1 + np.exp(-w1 * X)) * (1 + np.exp(-w2 * X)) / 4
            lhs = dsig(X) * Dstar
            nu = np.convolve(np.ones(w1), np.ones(w2))  # nu_k >= 1
            assert np.all(nu >= 1) and len(nu) == w1 + w2 - 1
            rhs = 0.25 * sum((-1) ** k * nu[k] * np.exp(-(k + 1) * X) for k in range(len(nu)))
            assert np.max(np.abs(lhs - rhs)) < 1e-13 * np.max(np.abs(rhs))


def _admissible(w1, w2):
    v1, v2 = abs(w1), abs(w2)
    s = sum(abs(w) for w in (w1, w2) if w < 0)
    spectrum = {s - 1 - k for k in range(v1 + v2 - 1)}
    return spectrum <= {0, -w1, -w2, -(w1 + w2)}


def test_only_unit_weights_admissible():
    """Step 4, without sign normalization: among odd |w| <= 15 only w in {+-1}^2 survive."""
    odd = [w for w in range(-15, 16) if w % 2]
    ok = sorted((a, b) for a in odd for b in odd if _admissible(a, b))
    assert ok == [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def test_mixed_signs_is_the_flip():
    """(w1, w2) = (1, -1), b = 0: sigma' D_* is the constant 1/4."""
    Dstar = (1 + np.exp(-X)) * (1 + np.exp(X)) / 4
    assert np.max(np.abs(dsig(X) * Dstar - 0.25)) < 1e-14
