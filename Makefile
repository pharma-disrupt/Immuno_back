# Immuno_back — one stable command surface (agents and CI rely on these names)
PYTHON ?= python3

.PHONY: lint test graph verify site

lint:
	$(PYTHON) -m ruff check src scripts tests

test:
	$(PYTHON) -m pytest -q tests

graph verify:
	$(PYTHON) scripts/context.py verify

site:
	cd site && bundle exec jekyll serve
