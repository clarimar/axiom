"""CON-001: computer-assisted certificate for C* (P02).

Re-runs both halves of projects/P02_existence/derivations/certify_cstar.py in Arb ball
arithmetic and checks them against the stored certificate.
"""

import importlib.util
import json
from fractions import Fraction
from pathlib import Path

import pytest

pytestmark = pytest.mark.P02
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


def test_published_endpoints_are_outward_rounded():
    # AUD-C09 and AUD-C12
    pub_lo, pub_hi = (float(v) for v in STORED["C_star_published"])
    assert pub_lo <= _mid(STORED["C_star_interval"][0]) - 1e-20
    assert pub_hi >= _mid(STORED["C_star_interval"][1]) + 1e-20
    rec = (Path(__file__).resolve().parents[1] / "registry" / "certificates" / "CERT-001.yaml").read_text()
    assert STORED["C_star_published"][0] in rec and STORED["C_star_published"][1] in rec
