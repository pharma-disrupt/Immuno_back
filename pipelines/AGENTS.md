# AGENTS.md — pipelines/

Snakemake workflows, reproducible end to end.

## Rules
1. One rule = one step. Logic lives in `src/immuno/` — rules orchestrate, they don't compute.
2. Every rule gets a conda env: `pipelines/envs/<rule>.yaml` (`--use-conda`).
3. Configuration goes in `pipelines/config/<study>.yaml` — never hardcode paths in rules.
4. Outputs land in `data/processed/<study>/` (DVC territory) or `analyses/<date>_<name>/output/` for formal snapshots.
5. Run from the repo root: `snakemake -s pipelines/Snakefile --use-conda --cores 4`.
6. After adding or moving files here, update `context/graph.yaml` and run `make graph`.
