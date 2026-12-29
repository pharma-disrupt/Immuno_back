# AGENTS.md — Immuno_back

Immunology research backbone. Public repo: never commit raw data, patient data, or secrets.

## Commands
- `make lint` / `make test` — ruff + pytest; must pass before any PR
- `make graph` — verify `context/graph.yaml` matches the filesystem
- `python scripts/context.py find|impact|map <topic-or-path>` — query before reading code
- `dvc pull` / `dvc push` — data in/out; bytes go to the DVC remote, never git

## Map
- `src/immuno/` — package: flow, assays, repertoire, epitope, utils · `src/scripts/` — entry points
- `pipelines/` — Snakemake workflows (see `pipelines/AGENTS.md`)
- `analyses/` — frozen snapshots: never edit; create a new dated folder (`analyses/AGENTS.md`)
- `data/` — tiered; raw & processed are DVC-only (`data/AGENTS.md` — most important rules here)
- `site/` — public website (GitHub Pages) · `docs/` — internal: STATE.md + DECISIONS.md

## Workflow
1. Read `docs/STATE.md` first. Branch: `feat/…` | `analysis/…` | `site/…` | `docs/…`
2. Query `scripts/context.py` before reading code. Update `graph.yaml` when files move; run `make graph`.
3. PRs only — `main` is protected. Fill the PR checklist. Append to the STATE.md session log.
4. Stop and ask a human before: changing `data/` boundaries, adding dependencies, editing frozen analyses.
