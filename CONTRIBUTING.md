# Contributing to Immuno_back

Everything below is mechanical on purpose — agents follow command sequences far better
than principles.

## Setup (once)

```bash
git clone https://github.com/pharma-disrupt/Immuno_back.git && cd Immuno_back
pip install -r envs/requirements.txt        # or: conda env create -f envs/environment.yml
```

## Branch → checks → PR

1. Start from the latest `main` — never stack on an old branch:

   ```bash
   git checkout main && git pull origin main
   git checkout -b feat/short-topic          # or analysis/… site/… docs/…
   ```

2. Work, then run the full check sequence — all three must pass:

   ```bash
   make lint
   make test
   make graph        # context/graph.yaml matches the filesystem
   ```

3. Update `docs/STATE.md` (append a session-log row) and `context/graph.yaml` if files
   were added, moved, or renamed.

4. Open a PR against `main`. The template checklist must be filled.

5. Squash-merge after CI is green. Conventional commits:
   `feat:` `fix:` `analysis:` `site:` `docs:` `chore:`.

## Rules the build enforces (don't fight the path-guard)

- Nothing under `data/raw/` or `data/processed/` may be git-tracked — DVC pointers only
  (see `data/AGENTS.md`).
- No `*.fcs`, `*.fastq.gz`, `.env`, or any file over 10 MB anywhere in git.
- Existing `analyses/<date>_<name>/` folders are frozen — create a new dated folder instead.
- `site/` changes deploy automatically on merge to `main`.

## Stop and ask a human before

- changing anything about `data/` boundaries or the DVC remote,
- adding a dependency (code or CI),
- editing a frozen analysis or an ADR's status,
- publishing anything that hasn't been public before.
