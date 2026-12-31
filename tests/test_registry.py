"""Program-level checks: the registry is valid and the validator enforces the rules."""

import copy

from axiom import registry as reg


def test_registry_is_valid():
    report = reg.validate()
    assert report.ok, report.errors


def test_novelty_claim_requires_systematic_search():
    records = reg.load_records()
    qst = next(r for r in records if r.id == "QST-P02-001")
    bad = copy.deepcopy(qst)
    bad.data["novelty_claimed"] = True
    bad.data["anteriority"] = "quick"
    others = [r for r in records if r.id != qst.id]
    report = reg.validate(others + [bad])
    assert any("novelty claimed" in e for e in report.errors)


def test_unknown_bibliography_key_is_rejected():
    records = reg.load_records()
    ctrl = copy.deepcopy(next(r for r in records if r.id == "CTRL-001"))
    ctrl.data["references"] = ["no_such_key"]
    others = [r for r in records if r.id != ctrl.id]
    report = reg.validate(others + [ctrl])
    assert any("no_such_key" in e for e in report.errors)


def test_cert_cannot_reach_e4_with_pending_audit():
    records = reg.load_records()
    cert = copy.deepcopy(next(r for r in records if r.id == "CERT-001"))
    cert.data["evidence"] = "E4"
    # CERT-001 itself has no pending items since 2026-12-31; force one to test the rule.
    cert.data["audit"][0]["status"] = "pending"
    others = [r for r in records if r.id != cert.id]
    report = reg.validate(others + [cert])
    assert any("E4/E5 requires every audit item" in e for e in report.errors)


def test_cert_may_reach_e4_when_audit_complete():
    records = reg.load_records()
    cert = copy.deepcopy(next(r for r in records if r.id == "CERT-001"))
    cert.data["evidence"] = "E4"
    for item in cert.data["audit"]:
        item["status"] = "passed" if item["status"] == "pending" else item["status"]
    others = [r for r in records if r.id != cert.id]
    report = reg.validate(others + [cert])
    assert not any("E4/E5 requires every audit item" in e for e in report.errors)
