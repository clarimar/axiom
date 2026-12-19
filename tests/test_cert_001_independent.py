"""CERT-001: second, independent implementation of the C* enclosure (standard library only).

projects/P02_existence/derivations/certify_cstar_independent.py uses outward-rounded integer
intervals at scale 10**40, a Taylor enclosure of exp on [0, 1], cofactor weights for the lower bound,
and a complete binary subdivision of [-1, 0] (the residual is even) with the mean-value form for the
upper bound. No Arb, no floats in the certification. Source: AI-assisted audit of 2026-12-19,
sha256 of the received file 3027628ac6b4c090a682521f9d35acdb7b12df78589ab6dc9684ec9430532b06.
"""

import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.P02

SCRIPT = Path(__file__).resolve().parents[1] / "projects" / "P02_existence" / "derivations" / "certify_cstar_independent.py"


def _run(*flags):
    return subprocess.run([sys.executable, *flags, str(SCRIPT)], capture_output=True, text=True, timeout=600)


def test_independent_certificate_reproduces_published_interval():
    out = _run()
    assert out.returncode == 0, out.stderr
    assert "Exact lower comparison passed" in out.stdout
    assert "Exact upper comparison passed" in out.stdout
    assert "'boxes': 2051, 'leaves': 1026" in out.stdout
    assert "CERTIFIED TARGET ENCLOSURE: 2.165124650e-6 <= C* <= 2.165125170e-6" in out.stdout


def test_independent_certificate_refuses_optimized_mode():
    # assertions are part of the certification; python -O would remove them
    out = _run("-O")
    assert out.returncode != 0
    assert "Run without -O" in out.stderr


def test_published_endpoints_agree_with_arb_certificate():
    import json
    stored = json.loads((SCRIPT.parent / "cstar_certificate.json").read_text())
    assert stored["C_star_published"] == ["2.165124650e-06", "2.165125170e-06"]
