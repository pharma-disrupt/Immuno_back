# Immuno_back

Backbone repository for the pharma-disrupt immunology program. One public, agent-native
repo holding all immunological work: reusable analysis code, versioned data pointers,
reproducible pipelines, working docs, and a published website.

**Website:** <https://pharma-disrupt.github.io/Immuno_back/> &middot; **Source:** <https://github.com/pharma-disrupt/Immuno_back>

## What lives where

| Path | What it is |
|---|---|
| `src/immuno/` | Reusable Python package — `flow` (cytometry), `assays` (ELISA/qPCR), `repertoire` (BCR/TCR), `epitope`, `utils` |
| `src/scripts/` | Task entry points (one script per one-off job) |
| `pipelines/` | Snakemake workflows with per-rule conda envs |
| `notebooks/` | Dated exploratory analysis |
| `analyses/` | Formal analyses — frozen snapshots, never edited in place |
| `data/` | Tiered data: metadata in git; raw/processed via DVC (see `data/AGENTS.md`) |
| `site/` | Public website source, deployed to GitHub Pages |
| `docs/` | Internal working docs: `STATE.md` (working memory), `DECISIONS.md` (ADR log) |
| `context/` | Queryable repo map: `INDEX.md`, `graph.yaml`, domain notes |
| `scripts/` | `context.py` (find / impact / map / verify) |
| `tests/` `envs/` | Pytest suite; conda/pip environment definitions |
| `.github/` | CI (lint + tests + path-guard), Pages deploy, issue/PR templates |

## Quickstart

```bash
git clone https://github.com/pharma-disrupt/Immuno_back.git
cd Immuno_back
pip install -r envs/requirements.txt        # or: conda env create -f envs/environment.yml
make lint test                              # ruff + pytest
python scripts/context.py find <topic>      # query the repo instead of crawling it
```

Data (once the DVC remote is configured): `dvc pull` / `dvc push`.

## Data policy (public repo — read this once)

| Tier | Where it lives |
|---|---|
| Metadata, sample sheets, small curated tables | git |
| Raw instrument data (FCS, FASTQ, BCL) and processed datasets | **DVC** — bytes in a private remote, pointers in git |
| Public reference datasets | `data/external/` + scripted fetch |

Never committed, under any circumstances: patient-identifiable data,
collaborator-confidential data, secrets. CI's path-guard job rejects `data/raw/**`,
`*.fcs`, `*.fastq.gz`, `.env` and any file over 10 MB — the rule is enforced, not just
written down.

## For AI agents (and humans in a hurry)

- `AGENTS.md` — commands, boundaries, workflow (~30 lines, the source of truth)
- `docs/STATE.md` — current focus, in-flight work, session log (read first, append at end)
- `python scripts/context.py find|impact|map <term>` — query the repo map before reading code
- `docs/DECISIONS.md` — settled decisions; don't re-litigate, add a new ADR instead

## Governance

- `main` is protected: PRs only, CI must pass, path-guard must pass.
- Branch naming: `feat/…`, `analysis/…`, `site/…`, `docs/…`. Conventional commits.
- The website rebuilds automatically when `site/**` changes on `main`.

## License

Code: MIT. Website content (`site/`): CC BY 4.0. See `LICENSE`.
