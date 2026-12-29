# Task entry points

One script per one-off job. Convention:

- argparse CLI with `--input` / `--output` paths,
- logic imported from `src/immuno/` — never inline,
- when a script is used twice, its logic gets promoted into the package.
