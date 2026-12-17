"""Registry of research records (controls, questions, conjectures, counterexamples, decisions).

Each record is a YAML file under ``registry/<kind>/<ID>.yaml``. This module loads the
records and validates them against the program rules: identifier format, required
fields, allowed values, existing bibliography keys, existing dependencies and tests.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
REGISTRY_DIR = ROOT / "registry"
BIB_FILE = ROOT / "bibliography" / "referencias.bib"

PROJECTS = {
    "P01": "P01_learnability",
    "P02": "P02_existence",
    "P03": "P03_generalization",
    "PROGRAM": None,
}

# Identifier prefixes used in the plan (section "Rastreabilidade e validacao").
TYPES = {
    "CTRL": "controls",
    "QST": "questions",
    "CON": "conjectures",
    "CEX": "counterexamples",
    "DEC": "decisions",
    "CERT": "certificates",
}

# Research cycle (plan, section "Ciclo de investigacao").
CYCLE_STAGES = [
    "control",
    "reconstruction",
    "variation",
    "question",
    "anteriority",
    "record",
]

EVIDENCE_LEVELS = ["E0", "E1", "E2", "E3", "E4", "E5"]
STATUSES = ["draft", "active", "done", "archived"]
DECISIONS = ["pending", "proceed", "archive", "replace", "approved"]
ANTERIORITY = ["not_applicable", "not_done", "quick", "systematic"]

ID_PATTERN = re.compile(r"^(CTRL|CEX|CON|DEC|CERT)-\d{3}$|^QST-P0[1-3]-\d{3}$")

REQUIRED = ["id", "type", "title", "project", "status", "evidence", "statement"]
REQUIRED_BY_TYPE = {
    "CTRL": ["cycle_stage", "refutation", "premises", "references", "tests"],
    "QST": ["cycle_stage", "refutation", "derived_from", "anteriority"],
    "CON": ["cycle_stage", "refutation", "derived_from", "anteriority"],
    "CEX": ["cycle_stage", "premises", "tests"],
    "DEC": ["decision", "date"],
    "CERT": ["derived_from", "code", "certificate", "commit", "trusted_base", "reproduction", "audit", "tests"],
}


@dataclass
class Record:
    path: Path
    data: dict

    @property
    def id(self) -> str:
        return str(self.data.get("id", ""))

    @property
    def type(self) -> str:
        return str(self.data.get("type", ""))

    @property
    def project(self) -> str:
        return str(self.data.get("project", ""))


@dataclass
class ValidationReport:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


def bib_keys(bib_file: Path = BIB_FILE) -> set[str]:
    text = bib_file.read_text(encoding="utf-8")
    return set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", text))


def load_records(registry_dir: Path = REGISTRY_DIR) -> list[Record]:
    records = []
    for path in sorted(registry_dir.glob("*/*.yaml")):
        with path.open(encoding="utf-8") as fh:
            data = yaml.safe_load(fh) or {}
        records.append(Record(path=path, data=data))
    return records


def validate(records: list[Record] | None = None, root: Path = ROOT) -> ValidationReport:
    records = load_records() if records is None else records
    report = ValidationReport()
    keys = bib_keys(root / "bibliography" / "referencias.bib")
    ids = [r.id for r in records]

    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        report.errors.append(f"duplicate id {dup}")
    known = set(ids)

    for r in records:
        where = r.path.relative_to(root)
        d = r.data
        for f in REQUIRED + REQUIRED_BY_TYPE.get(r.type, []):
            if f not in d or d[f] in (None, "", []):
                report.errors.append(f"{where}: missing field '{f}'")
        if not ID_PATTERN.match(r.id):
            report.errors.append(f"{where}: invalid id '{r.id}'")
        if r.type not in TYPES:
            report.errors.append(f"{where}: unknown type '{r.type}'")
        elif r.path.parent.name != TYPES[r.type]:
            report.errors.append(f"{where}: type {r.type} must live in registry/{TYPES[r.type]}/")
        if r.path.stem != r.id:
            report.errors.append(f"{where}: file name must equal id '{r.id}'")
        if r.project not in PROJECTS:
            report.errors.append(f"{where}: unknown project '{r.project}'")
        _check_value(report, where, d, "status", STATUSES)
        _check_value(report, where, d, "evidence", EVIDENCE_LEVELS)
        _check_value(report, where, d, "cycle_stage", CYCLE_STAGES)
        _check_value(report, where, d, "decision", DECISIONS)
        _check_value(report, where, d, "anteriority", ANTERIORITY)

        for key in d.get("references", []) or []:
            if key not in keys:
                report.errors.append(f"{where}: bibliography key '{key}' not in referencias.bib")
        for dep in (d.get("derived_from", []) or []) + (d.get("dependencies", []) or []):
            if dep not in known:
                report.errors.append(f"{where}: dependency '{dep}' is not a registered record")
        for key in ("code", "certificate"):
            if d.get(key) and not (root / d[key]).exists():
                report.errors.append(f"{where}: {key} file '{d[key]}' not found")
        if r.type == "CERT":
            for item in d.get("audit", []) or []:
                if item.get("status") not in ("pending", "automated", "passed", "failed"):
                    report.errors.append(f"{where}: audit item {item.get('id')} has invalid status")
            if d.get("evidence") in ("E4", "E5") and any(i.get("status") in ("pending", "failed") for i in d.get("audit", [])):
                report.errors.append(f"{where}: E4/E5 requires every audit item passed or automated")
        for test in d.get("tests", []) or []:
            if not (root / test).exists():
                report.errors.append(f"{where}: test file '{test}' not found")

        if r.type in {"QST", "CON"} and d.get("novelty_claimed") and d.get("anteriority") != "systematic":
            report.errors.append(f"{where}: novelty claimed without systematic anteriority search")
        if d.get("evidence") == "E5" and not d.get("independent_reviewer"):
            report.errors.append(f"{where}: E5 requires 'independent_reviewer'")
    return report


def _check_value(report: ValidationReport, where: Path, d: dict, key: str, allowed: list[str]) -> None:
    if key in d and d[key] not in allowed:
        report.errors.append(f"{where}: {key}='{d[key]}' not in {allowed}")
