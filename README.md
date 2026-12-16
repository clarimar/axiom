# AXIOM

Mathematical foundations and limits of learning: a critical investigation of deep learning.
Research program led by Clarimar José Coelho (PUC Goiás). Base document:
[`docs/plan/AXIOM_plano_geral_v1.2.1.tex`](docs/plan/AXIOM_plano_geral_v1.2.1.tex) (Portuguese).

## Layout

| Path | Content |
|---|---|
| `docs/plan/` | Base plan (LaTeX). |
| `docs/protocols/` | Operational protocols: `01_protocolo_cientifico.tex` (research cycle, records, evidence, anteriority, audit, versioning). |
| `bibliography/referencias.bib` | Single bibliography; each entry carries a verification status comment. |
| `registry/` | One YAML record per controlled object: `controls/` (CTRL), `questions/` (QST), `conjectures/` (CON), `counterexamples/` (CEX), `decisions/` (DEC). |
| `projects/P01_learnability/`, `P02_existence/`, `P03_generalization/` | Notes, derivations and experiments of each anchor project. |
| `src/axiom/` | Registry validation, pipelines (CLI) and reusable mathematical objects. |
| `tests/` | Executable checks of the registered results, marked by project (`-m P01`, ...). |
| `workpackages/` | WP folders are created only when a WP is activated. |
| `experiments/`, `results/` | Reproducible experiments; generated results are not versioned. |

## Research cycle

Every registered result follows the cycle of the plan:
control → reconstruction → variation → question → anteriority → record.
The `cycle_stage` field of each record says where it stands. An anteriority search is
required only before claiming novelty (`novelty_claimed: true` needs
`anteriority: systematic`; the validator enforces it).

## Pipelines

Requires [uv](https://docs.astral.sh/uv/). LaTeX (`latexmk`) only for `make docs`.

```bash
uv sync
make all              # general pipeline: validate, all tests, report, plan PDF
make project P=P02    # project pipeline: validate, P02 tests, P02 report
uv run axiom new QST --project P02 --title "..."   # new record from template
```

Reports are written to `build/`. GitHub Actions runs the same checks on every push and
uploads the report and the plan PDF as artifacts.

## Current state

| Project | Records |
|---|---|
| P01 | CTRL-002 |
| P02 | CTRL-001, CTRL-003, CTRL-004, QST-P02-001 |
| P03 | CTRL-005 |
| Program | DEC-001 (plan v1.2.1 approved), DEC-002 (repository organization) |
