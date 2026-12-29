# DECISIONS — architecture decision log

Short, immutable, append-only. New decision → new ADR at the bottom. Never edit an
accepted ADR; supersede it.

---

## ADR-0001 — One public backbone repo
Date: 2026-12-29 · Status: accepted

All immunological work lives in this monorepo: code, pipelines, analyses, data
pointers, docs, website.
Consequence: one map for humans and agents; large or sensitive data stays out (ADR-0003).

## ADR-0002 — `site/` vs `docs/` split
Date: 2026-12-29 · Status: accepted

The website source lives in `site/`; internal working docs in `docs/`.
Reason: Jekyll renders everything in its source folder — keeping STATE/DECISIONS in a
`docs/` site source would publish internal working memory to the public website.
Consequence: the Pages workflow points at `site/`; `docs/` is never rendered.

## ADR-0003 — Data tiering with DVC
Date: 2026-12-29 · Status: accepted

Metadata and small curated tables in git; raw + processed data via DVC with a private
remote. The CI path-guard blocks raw data, big binaries and secrets.
Consequence: the repo stays cloneable; data is still versioned and reproducible.

## ADR-0004 — CI as the enforcer
Date: 2026-12-29 · Status: accepted

Rules that matter are enforced mechanically (path-guard, graph verify, protected `main`,
PR checklist), not by prose mandates.
Consequence: AGENTS.md stays short and advisory; "never ignore" is structural.

## ADR-0005 — Context layer: query, don't crawl
Date: 2026-12-29 · Status: accepted

`context/INDEX.md` (always-loaded map) + `context/graph.yaml` (machine-readable graph) +
`scripts/context.py` (find / impact / map / verify).
Consequence: agents read a ~3k-token targeted view instead of crawling the repo;
`verify` keeps the graph honest.

## ADR-0006 — MIT for code, CC BY 4.0 for site content
Date: 2026-12-29 · Status: accepted

Permissive defaults for a public research repo. Change via a new ADR if the program
needs otherwise.
