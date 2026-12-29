# AGENTS.md — analyses/

Formal analyses are frozen snapshots.

1. New analysis = new folder: `analyses/<YYYY-MM>_<short-name>/`.
2. Every folder contains: `README.md` (question → data → method → findings), `config.yaml`,
   a run script or pipeline reference, and `output/`.
3. **Never edit an existing analysis.** Fix or extend → create a new dated folder and
   reference the old one from the new README.
4. Inputs are referenced (DVC paths / metadata), never copied into the folder.
5. After creating a new analysis folder, update `context/graph.yaml` and `docs/STATE.md`.
