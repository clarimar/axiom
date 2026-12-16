"""CTRL-001: non-invariance of curvature under reparametrization (P02)."""

import pytest
import sympy as sp

pytestmark = pytest.mark.P02

a, b, c = sp.symbols("a b c", real=True, nonzero=True)
J = sp.Rational(1, 2) * (a * b - 1) ** 2
H = sp.hessian(J, (a, b))
H_min = sp.simplify(H.subs({a: c, b: 1 / c}))


def test_hessian_on_minimizers():
    assert sp.simplify(H_min - sp.Matrix([[c**-2, 1], [1, c**2]])) == sp.zeros(2, 2)


def test_eigenvalues():
    eig = {sp.simplify(e) for e in H_min.eigenvals()}
    assert eig == {0, sp.simplify(c**2 + c**-2)}


def test_tangent_vector_in_kernel():
    v = sp.Matrix([c, -1 / c])
    assert sp.simplify(H_min * v) == sp.zeros(2, 1)
    # tangent to ab = 1: orthogonal to grad(ab) = (b, a)
    assert sp.simplify(v.dot(sp.Matrix([1 / c, c]))) == 0


def test_positive_eigenvalue_minimum_and_divergence():
    lam = c**2 + c**-2
    crit = sp.solve(sp.diff(lam, c), c)
    assert {sp.simplify(abs(x)) for x in crit} == {1}
    assert lam.subs(c, 1) == 2
    assert sp.limit(lam, c, sp.oo) == sp.oo
    assert sp.limit(lam, c, 0, "+") == sp.oo
