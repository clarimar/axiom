# AXIOM general pipeline.  Usage:
#   make all            validate + all tests + report + plan PDF
#   make project P=P02  project pipeline (validate + P02 tests + P02 report)
#   make docs           build the plan PDF (needs latexmk)

P ?=
export BIBINPUTS := $(CURDIR)/bibliography:

.PHONY: all validate test report project docs clean

all: validate test report docs

validate:
	uv run axiom validate

test:
	uv run python -m pytest -q

report:
	uv run axiom report

project:
	@test -n "$(P)" || (echo "usage: make project P=P01|P02|P03" && exit 2)
	uv run axiom run --project $(P)

docs:
	mkdir -p build
	cd docs/plan && latexmk -pdf -interaction=nonstopmode -outdir=../../build AXIOM_plano_geral_v1.2.1.tex
	cd docs/protocols && latexmk -pdf -interaction=nonstopmode -outdir=../../build 01_protocolo_cientifico.tex
	cp bibliography/referencias.bib docs/proofs/
	cd docs/proofs && latexmk -pdf -interaction=nonstopmode -outdir=../../build CON-001_proof.tex

clean:
	rm -rf build .pytest_cache
