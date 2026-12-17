"""Command-line entry point for the AXIOM pipelines.

    axiom validate                 validate every registry record
    axiom report [--project P02]   write a status report (Markdown) to build/
    axiom run --project P02        project pipeline: validate + project tests + report
    axiom run                      general pipeline: validate + all tests + report
    axiom new QST --project P02 --title "..."   create a record from the template
"""

from __future__ import annotations

import argparse
import datetime as dt
import subprocess
import sys
from pathlib import Path

import yaml

from . import registry as reg

BUILD = reg.ROOT / "build"


def cmd_validate(_: argparse.Namespace) -> int:
    report = reg.validate()
    for w in report.warnings:
        print(f"warning: {w}")
    for e in report.errors:
        print(f"error: {e}")
    n = len(reg.load_records())
    print(f"registry: {n} records, {len(report.errors)} errors")
    return 0 if report.ok else 1


def build_report(project: str | None = None) -> str:
    records = [r for r in reg.load_records() if project is None or r.project == project]
    title = f"AXIOM status report{' - ' + project if project else ''}"
    lines = [f"# {title}", "", f"Generated: {dt.date.today().isoformat()}", ""]
    groups = [project] if project else list(reg.PROJECTS)
    for p in groups:
        rows = [r for r in records if r.project == p]
        if not rows:
            continue
        lines += [f"## {p}", "", "| ID | Title | Stage | Evidence | Status | Decision |", "|---|---|---|---|---|---|"]
        for r in rows:
            d = r.data
            lines.append(
                f"| {r.id} | {d.get('title', '')} | {d.get('cycle_stage', '-')} | "
                f"{d.get('evidence', '')} | {d.get('status', '')} | {d.get('decision', '-')} |"
            )
        lines.append("")
    open_q = [r for r in records if r.type in {"QST", "CON"} and r.data.get("status") != "archived"]
    if open_q:
        lines += ["## Open questions", ""]
        for r in open_q:
            lines.append(f"- **{r.id}** ({r.data.get('anteriority')}): {r.data.get('title')}")
            for q in r.data.get("open_items", []) or []:
                lines.append(f"  - {q}")
        lines.append("")
    return "\n".join(lines)


def cmd_report(args: argparse.Namespace) -> int:
    BUILD.mkdir(exist_ok=True)
    name = f"report_{args.project}.md" if args.project else "report.md"
    out = BUILD / name
    out.write_text(build_report(args.project), encoding="utf-8")
    print(f"report written to {out.relative_to(reg.ROOT)}")
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    steps = []
    print("[1/3] validate registry")
    steps.append(cmd_validate(args))
    print("[2/3] run tests" + (f" for {args.project}" if args.project else ""))
    pytest_cmd = [sys.executable, "-m", "pytest", "-q"]
    if args.project:
        pytest_cmd += ["-m", args.project]
    steps.append(subprocess.call(pytest_cmd, cwd=reg.ROOT))
    print("[3/3] report")
    steps.append(cmd_report(args))
    status = 0 if all(s == 0 for s in steps) else 1
    print("pipeline:", "OK" if status == 0 else "FAILED")
    return status


TEMPLATES = {
    "CTRL": {"cycle_stage": "control", "refutation": "", "premises": [], "references": [], "tests": []},
    "QST": {"cycle_stage": "question", "refutation": "", "derived_from": [], "anteriority": "not_done", "open_items": []},
    "CON": {"cycle_stage": "question", "refutation": "", "derived_from": [], "anteriority": "not_done"},
    "CEX": {"cycle_stage": "reconstruction", "premises": [], "tests": []},
    "DEC": {"decision": "pending", "date": dt.date.today().isoformat()},
    "CERT": {"derived_from": [], "code": "", "certificate": "", "commit": "", "trusted_base": [],
             "reproduction": "", "audit": [], "tests": []},
}


def cmd_new(args: argparse.Namespace) -> int:
    kind = args.kind
    folder = reg.REGISTRY_DIR / reg.TYPES[kind]
    existing = sorted(p.stem for p in folder.glob("*.yaml"))
    if kind == "QST":
        prefix = f"QST-{args.project}-"
    else:
        prefix = f"{kind}-"
    nums = [int(s.rsplit("-", 1)[1]) for s in existing if s.startswith(prefix)]
    rid = f"{prefix}{(max(nums) + 1 if nums else 1):03d}"
    data = {
        "id": rid,
        "type": kind,
        "title": args.title,
        "project": args.project,
        "status": "draft",
        "evidence": "E0",
        "statement": "",
        **TEMPLATES[kind],
        "history": [{"date": dt.date.today().isoformat(), "note": "created"}],
    }
    path = folder / f"{rid}.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
    print(f"created {path.relative_to(reg.ROOT)}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="axiom")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate").set_defaults(func=cmd_validate)
    for name, func in [("report", cmd_report), ("run", cmd_run)]:
        p = sub.add_parser(name)
        p.add_argument("--project", choices=[k for k in reg.PROJECTS if k != "PROGRAM"])
        p.set_defaults(func=func)
    p = sub.add_parser("new")
    p.add_argument("kind", choices=list(reg.TYPES))
    p.add_argument("--project", required=True, choices=list(reg.PROJECTS))
    p.add_argument("--title", required=True)
    p.set_defaults(func=cmd_new)
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
