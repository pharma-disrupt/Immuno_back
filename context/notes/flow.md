# Notes — flow cytometry (`src/immuno/flow/`)

Status: scaffolded placeholder — no code yet.

Planned scope: FCS loading (FlowIO), gating definitions as data rather than code,
standard plots (gate trees, population frequencies).
Prior art in the org: `VDJ_SITES`, `VDJ_V2` (repertoire side) — absorb what generalizes.

Open questions (settle via an ADR in `docs/DECISIONS.md`):
- Which cytometer / panels? (affects reader settings and compensation)
- Gate strategies stored per-experiment in `data/metadata/` vs code defaults?
- Minimal FlowIO dependency vs a full framework (`cytoflow`, `FlowCytometryTools`)?
