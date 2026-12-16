"""Logistic sigmoid, its derivatives and the two-neuron finite-difference constructions.

Used by CTRL-003, CTRL-004 and QST-P02-001. Functions accept mpmath numbers so that
error constants can be checked at high precision.
"""

from __future__ import annotations

import mpmath as mp
import numpy as np


def sigma(t):
    return 1 / (1 + mp.e ** (-t))


def dsigma(t):
    s = sigma(t)
    return s * (1 - s)


def d3sigma(t):
    u = dsigma(t)
    return u * (1 - 6 * u)


def sigma_np(t: np.ndarray) -> np.ndarray:
    return 0.5 * (1.0 + np.tanh(0.5 * t))


def dsigma_np(t: np.ndarray) -> np.ndarray:
    s = sigma_np(t)
    return s * (1.0 - s)


def forward_difference(n, x):
    """g_n(x) = n [sigma(x + 1/n) - sigma(x)] (CTRL-004)."""
    return n * (sigma(x + mp.mpf(1) / n) - sigma(x))


def central_difference(n, x):
    """g~_n(x) = (n/2) [sigma(x + 1/n) - sigma(x - 1/n)] (QST-P02-001)."""
    h = mp.mpf(1) / n
    return (n / 2) * (sigma(x + h) - sigma(x - h))


def forward_params(n) -> list:
    """Parameters (c0, c1, w1, b1, c2, w2, b2) of g_n."""
    n = mp.mpf(n)
    return [0, n, 1, 1 / n, -n, 1, 0]


def central_params(n) -> list:
    """Parameters (c0, c1, w1, b1, c2, w2, b2) of g~_n."""
    n = mp.mpf(n)
    return [0, n / 2, 1, 1 / n, -n / 2, 1, -1 / n]


def euclidean_norm(theta) -> mp.mpf:
    return mp.sqrt(mp.fsum(mp.mpf(t) ** 2 for t in theta))


def sup_error(f, g, a=-1, b=1, points: int = 401) -> mp.mpf:
    """Sup of |f - g| on a uniform grid of [a, b] (a lower estimate of the sup norm)."""
    xs = mp.linspace(a, b, points)
    return max(abs(f(x) - g(x)) for x in xs)
