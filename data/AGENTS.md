# AGENTS.md — data/

The most important rules in this repo. `data/` is tiered; the tier decides where the
bytes live.

| Tier | Examples | Where |
|---|---|---|
| Metadata & manifests | sample sheets, plate layouts | git (`data/metadata/`) |
| Small curated tables | summarized CSVs < ~10 MB | git |
| Public reference data | downloaded datasets | `data/external/` + fetch script (git) |
| Raw instrument data | FCS, FASTQ, BCL exports | **DVC** (`data/raw/` — never git) |
| Processed datasets | gated FCS, count matrices | **DVC** (`data/processed/` — never git) |

## Commands

```bash
dvc add data/raw/<dataset>     # after copying files in → creates a .dvc pointer; commit the pointer
dvc push                       # bytes → the private remote
dvc pull                       # bytes ← the remote
```

## Hard rules (CI-enforced)

1. Nothing under `data/raw/` or `data/processed/` is ever git-tracked — pointers only.
2. **Patient-identifiable or collaborator-confidential data never enters this repo or
   its DVC remote, in any form.** Use pseudonymized IDs only; if data is sensitive, it
   does not come here at all — ask a human about a private data store.
3. No `*.fcs`, `*.fastq.gz`, `.env`, or files >10 MB anywhere in git.
4. `data/raw` is immutable: never overwrite a dataset; add a new one.

## Remote

Set once: `dvc remote add -d storage <url>` (see `.dvc/config`). Until a remote is
configured, `dvc add` still version-controls data locally.
