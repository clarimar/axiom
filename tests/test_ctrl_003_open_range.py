"""CTRL-003: infimum not attained because sigma has open range (P02)."""

import mpmath as mp
import pytest

from axiom.controls.sigmoid import sigma

pytestmark = pytest.mark.P02

mp.mp.dps = 60


def J(a):
    return (sigma(a) - 1) ** 2


def test_strictly_positive_and_decreasing():
    values = [J(mp.mpf(a)) for a in range(-20, 120, 5)]
    assert all(v > 0 for v in values)
    assert all(v1 > v2 for v1, v2 in zip(values, values[1:]))


def test_infimum_is_zero():
    # Exact identity J(a) = e^{-2a} / (1 + e^{-a})^2, hence J(a) -> 0 as a -> infinity.
    for a in [10, 50, 100]:
        a = mp.mpf(a)
        exact = mp.e ** (-2 * a) / (1 + mp.e ** (-a)) ** 2
        assert mp.almosteq(J(a), exact, rel_eps=mp.mpf(10) ** -40)
    assert J(mp.mpf(100)) < mp.mpf(10) ** -80
