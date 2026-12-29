# Notes — immune repertoires (`src/immuno/repertoire/`)

Status: scaffolded placeholder — no code yet.

Planned scope: BCR/TCR repertoire analysis — clone clustering, diversity metrics,
frequency tables, AIRR-standard output.
Prior art in the org: `VDJ_SITES`, `VDJ_V2` — import the reusable parts here; keep
site-specific apps in their own repos.

Open questions (settle via an ADR in `docs/DECISIONS.md`):
- Input format: AIRR TSV (from IgBlast / IMGT / Change-O pipelines)?
- Which diversity metrics (Hill numbers, rarefaction, both)?
- Heavy dependency tree (`scirpy`) vs minimal numpy implementation?
