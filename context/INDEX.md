# Context INDEX — read-when map

Always-loaded (~1 screen). One line per entry: what it is and *when* you actually need
to open it. If a file isn't listed here and isn't reachable from `graph.yaml`, ask
before reading it.

| Path | What it is | Read when |
|---|---|---|
| `AGENTS.md` | Commands, boundaries, workflow | Start of every session |
| `docs/STATE.md` | Working memory, in-flight work | Start + end of every session |
| `docs/DECISIONS.md` | ADR log | Before proposing a structural change |
| `context/graph.yaml` | Machine-readable repo graph | When `context.py` queries aren't enough |
| `scripts/context.py` | find / impact / map / verify | Before reading code; before any PR |
| `src/immuno/` | Reusable package (flow, assays, repertoire, epitope, utils) | Adding analysis code |
| `src/immuno/flow/` | Flow cytometry (placeholder) | Touching FCS parsing or gating — read `context/notes/flow.md` first |
| `src/immuno/repertoire/` | BCR/TCR repertoire (placeholder) | VDJ work — read `context/notes/repertoire.md` first |
| `src/scripts/` | Task entry points | Running a one-off job |
| `pipelines/Snakefile` | Snakemake workflows | Modifying any analysis pipeline — see `pipelines/AGENTS.md` first |
| `data/AGENTS.md` | Data tiering rules | Anything touching data |
| `data/metadata/` | Sample sheets | Adding samples or changing the schema |
| `data/external/` | Public datasets + fetch scripts | Downloading reference data |
| `analyses/` | Frozen analysis snapshots | Only if referenced — never edit, never extend |
| `notebooks/` | Exploratory notebooks | Rough work; promote to `analyses/` when formal |
| `site/` | Public website (GitHub Pages) | Publishing protocols, guides, updates |
| `tests/` | Pytest suite | Before and while changing `src/` |
| `envs/` | conda / pip environments | Dependency changes (ask a human first) |
| `.github/workflows/` | CI + Pages deploy | Changing checks or deployment |
