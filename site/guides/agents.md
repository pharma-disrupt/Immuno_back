---
layout: page
title: Working with AI agents
permalink: /guides/agents/
---

This repository is built to be worked on by AI agents (and humans) without crawling
every file. The loop:

1. **Read two small files first** — `AGENTS.md` (commands, boundaries, workflow) and
   `docs/STATE.md` (current focus, in-flight work).
2. **Query instead of reading** —
   `python scripts/context.py find <topic> | impact <path> | map <prefix>`
   answers "where is this", "what breaks if I change this", "which tests do I run".
3. **Open only the 2–3 files that matter.**
4. **Verify mechanically** — `make lint test graph`. CI re-runs the same checks plus a
   path-guard that rejects raw data, secrets and big blobs.

Rules that matter are enforced by CI, not just written down: `main` is protected,
pull requests must pass lint, tests and the data guard, and frozen `analyses/`
snapshots are never edited — new work goes in a new dated folder.

The reasoning behind all of this is in `docs/DECISIONS.md` in the repository.
