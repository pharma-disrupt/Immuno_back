---
layout: page
title: About
permalink: /about/
---

Immuno_back is the backbone repository of the pharma-disrupt immunology program. It
consolidates code, reproducible pipelines, versioned data pointers, documentation and
this website into one public, agent-native repository.

## How it is organized

| Zone | Purpose |
|---|---|
| `src/immuno/` | Reusable analysis package: flow cytometry, immunoassays, BCR/TCR repertoires, epitope tools |
| `pipelines/` | Snakemake workflows with per-rule environments |
| `data/` | Tiered data: metadata in git; raw and processed datasets via DVC |
| `analyses/` | Frozen analysis snapshots — reproducible, never edited in place |
| `site/` | This website |
| `docs/` | Internal working memory and the decision log |

## Data & ethics policy

This is a public repository. Raw instrument data is versioned with
[DVC](https://dvc.org) into private storage — never committed directly. Patient-
identifiable or collaborator-confidential data never enters this repository in any form.

## License

Code is released under the MIT license; website content under CC BY 4.0. See the
[LICENSE](https://github.com/pharma-disrupt/Immuno_back/blob/main/LICENSE) file.
