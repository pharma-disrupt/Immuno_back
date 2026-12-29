---
layout: page
title: Environment setup
permalink: /guides/environment-setup/
---

## Clone & install

```bash
git clone https://github.com/pharma-disrupt/Immuno_back.git
cd Immuno_back

# pip
pip install -r envs/requirements.txt

# or conda
conda env create -f envs/environment.yml && conda activate immuno_back
```

## The checks (run before every PR)

```bash
make lint     # ruff
make test     # pytest
make graph    # context/graph.yaml matches the filesystem
```

## Data (DVC)

Raw and processed datasets are versioned with DVC — the bytes live in a private
remote, never in git:

```bash
dvc pull                          # fetch data after cloning
dvc add data/raw/<dataset>        # version a new dataset (commit the .dvc pointer)
dvc push                          # upload bytes to the remote
```

The remote is configured once: `dvc remote add -d storage <url>` (see `data/AGENTS.md`).

## Local website preview

```bash
make site       # Jekyll dev server on http://127.0.0.1:4000/Immuno_back/
```

Requires Ruby + `gem install jekyll` locally — or skip it: the site rebuilds
automatically on GitHub Pages whenever `site/` changes on `main`.
