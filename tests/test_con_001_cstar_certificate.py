"""CON-001: computer-assisted certificate for C* (P02).

Re-runs both halves of projects/P02_existence/derivations/certify_cstar.py in Arb ball
arithmetic and checks them against the stored certificate.
"""

import importlib.util
import json
import os
from fractions import Fraction
from pathlib import Path

import pytest

pytestmark = pytest.mark.P02
# In CI the Arb certificate is mandatory: a missing python-flint must fail, not skip
# (recommendation of the CERT-001 audit of 2026-12-21).
if os.environ.get("CI"):
    import flint  # noqa: F401
else:
    flint = pytest.importorskip("flint")

DERIV = Path(__file__).resolve().parents[1] / "projects" / "P02_existence" / "derivations"
spec = importlib.util.spec_from_file_location("certify_cstar", DERIV / "certify_cstar.py")
cert_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cert_mod)
STORED = json.loads((DERIV / "cstar_certificate.json").read_text())


def _mid(s: str) -> float:
    return float(s.strip("[]").split(" +/-")[0])


def test_lower_certificate_reproduces():
    pts = [Fraction(p) for p in STORED["lower"]["points"]]
    lb = cert_mod.cofactor_bound(pts)
    assert lb.lower() > 0
    assert abs(float(lb.mid()) - _mid(STORED["lower"]["lower_bound_m"])) < 1e-18


def test_cofactor_weights_annihilate_basis():
    # sum_i y_i phi_j(x_i) must contain 0 for each basis function (identity, enclosed in balls)
    pts = [Fraction(p) for p in STORED["lower"]["points"]]
    cols = [cert_mod.basis_and_target(cert_mod.q(p))[0] for p in pts]
    ys = []
    for i in range(4):
        sub = [c for k, c in enumerate(cols) if k != i]
        ys.append((-1) ** i * cert_mod.det3([[sub[c][r] for c in range(3)] for r in range(3)]))
    for j in range(3):
        assert sum(y * col[j] for y, col in zip(ys, cols)).contains(0)


def test_upper_certificate_reproduces():
    up = cert_mod.certify_upper()
    assert up["boxes"] == STORED["upper"]["boxes"]
    assert abs(_mid(up["upper_bound_m"]) - _mid(STORED["upper"]["upper_bound_m"])) < 1e-18


def test_interval_is_consistent_and_inside_previous_estimate():
    lo = _mid(STORED["C_star_interval"][0])
    hi = _mid(STORED["C_star_interval"][1])
    assert 2.1651e-6 <= lo <= hi <= 2.1806e-6
    assert (hi - lo) / lo < 1e-6


@pytest.mark.parametrize("prec", [100, 200, 400])
def test_certificate_stable_across_precisions(prec):
    # AUD-C11: same points, same box count and the same bounds to 1e-18 at each precision
    old = flint.ctx.prec
    try:
        flint.ctx.prec = prec
        pts = [Fraction(p) for p in STORED["lower"]["points"]]
        lb = cert_mod.cofactor_bound(pts)
        up = cert_mod.certify_upper()
    finally:
        flint.ctx.prec = old
    assert abs(float(lb.mid()) - _mid(STORED["lower"]["lower_bound_m"])) < 1e-18
    assert up["boxes"] == STORED["upper"]["boxes"]
    assert up["covered_length"] == "2"


def _raw_bounds():
    """Raw Arb endpoints L (lower, from the stored points) and U (upper), as exact Arb numbers."""
    pts = [Fraction(p) for p in STORED["lower"]["points"]]
    L = cert_mod.cofactor_bound(pts).lower()
    _, U = cert_mod.certify_upper(return_bound=True)
    return L, U


@pytest.mark.parametrize("prec", [100, 200, 400])
def test_published_endpoints_enclose_raw_bounds_exactly(prec):
    # AUD-C09, AUD-C12, AUD-C13: exact rational comparison with the raw Arb endpoints, no floats,
    # no parsing of display strings (audit of 2026-12-19).
    old = flint.ctx.prec
    try:
        flint.ctx.prec = prec
        L, U = _raw_bounds()
        lo_c, up_c = cert_mod._exact_fraction((L / 2).lower()), cert_mod._exact_fraction((U / 2).upper())
    finally:
        flint.ctx.prec = old
    pub_lo, pub_hi = (Fraction(v) for v in STORED["C_star_published"])
    assert pub_lo <= lo_c <= up_c <= pub_hi
    rec = (Path(__file__).resolve().parents[1] / "registry" / "certificates" / "CERT-001.yaml").read_text()
    assert STORED["C_star_published"][0] in rec and STORED["C_star_published"][1] in rec


def _decimal_reference(v: Fraction, digits: int, upward: bool) -> str:
    """Independent reference: Python's decimal module with directed rounding, same output format."""
    import decimal
    ctx = decimal.Context(prec=digits, rounding=decimal.ROUND_CEILING if upward else decimal.ROUND_FLOOR)
    d = ctx.divide(decimal.Decimal(v.numerator), decimal.Decimal(v.denominator))
    sign, digs, exp = d.as_tuple()
    digs = "".join(map(str, digs)).ljust(digits, "0")
    e10 = exp + len("".join(map(str, d.as_tuple()[1]))) - 1
    return f"{digs[0]}.{digs[1:]}0e{e10:+03d}"


@pytest.mark.parametrize("value", [
    Fraction(2496108413947051, 2**70),       # ~2.1651e-6, the size of C*
    Fraction(2**60 - 1, 2**60) / 10**6,      # just below 1e-6: upward rounding crosses the decade
    Fraction(1, 2**10),                      # 9.765625e-4, exact in 7 digits: no rounding
    Fraction(5, 1),
])
def test_round_endpoint_cases(value):
    if value.denominator & (value.denominator - 1):  # not dyadic: build it exactly from a dyadic
        value = Fraction(round(value * 2**90), 2**90)
    x = flint.arb(value.numerator) / flint.arb(value.denominator)
    assert x.rad() == 0
    for upward in (False, True):
        assert cert_mod._round_endpoint(x, 9, upward=upward) == _decimal_reference(value, 9, upward)


def test_round_endpoint_outward_random():
    import random
    rng = random.Random(20261219)
    for _ in range(500):
        num, den = rng.randint(1, 10**30), rng.randint(1, 10**30)
        x = flint.arb(flint.fmpq(num, den))
        for upward in (False, True):
            e = x.upper() if upward else x.lower()
            v = cert_mod._exact_fraction(e)
            out = Fraction(cert_mod._round_endpoint(x, 9, upward=upward))
            assert (out >= v) if upward else (out <= v)
            assert abs(out - v) <= v * Fraction(1, 10**8)  # within one unit of the 9th digit

@pytest.mark.parametrize("points", [
    [-3, -2, -1, 0],       # outside the domain: previously produced a false lower bound
    [-1, 0, 1],           # too few points
    [-1, -1, 0, 1],       # duplicate point
    [-1, -0.5, 0, 0.5, 1],  # too many points
])
def test_cofactor_rejects_invalid_points(points):
    with pytest.raises(ValueError, match="four distinct rational points"):
        cert_mod.cofactor_bound([Fraction(p) for p in points])


def test_stored_rational_witnesses_match_code():
    params = {k: Fraction(v) for k, v in STORED["upper"]["params"].items()}
    assert params == cert_mod.PARAMS
    assert Fraction(STORED["upper"]["tol"]) == cert_mod.TOL
    pts = [Fraction(p) for p in STORED["lower"]["points"]]
    assert len(pts) == len(set(pts)) == 4
    assert all(-1 <= p <= 1 for p in pts)


@pytest.mark.parametrize("limits", [{"max_boxes": 1}, {"max_depth": 0}])
def test_upper_certificate_fails_closed_at_resource_limits(limits):
    with pytest.raises(RuntimeError, match="did not converge"):
        cert_mod.certify_upper(**limits)


def test_derivs_at_known_points():
    # Human review AUD-C04 (2026-12-30): exact values at x = 0 and x = ln 2.
    from flint import arb as _arb
    cases = [
        (_arb(0), (Fraction(1, 4), Fraction(0), Fraction(-1, 8), Fraction(0))),
        (_arb(2).log(), (Fraction(2, 9), Fraction(-2, 27), Fraction(-2, 27), Fraction(10, 81))),
    ]
    for x, exact in cases:
        for got, want in zip(cert_mod.derivs(x), exact):
            assert got.contains(cert_mod.q(want)), (x, got, want)
