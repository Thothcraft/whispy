# API reference generator

Regenerates `docs/api/` — the exhaustive class/function reference published at
docs.thothcraft.com — from the four platform repositories.

## Usage

```bash
bash scripts/api-docs/regenerate.sh \
  /path/to/whispy /path/to/thothcraft-brain /path/to/thothcraft-iot /path/to/thothcraft-apps
```

Pass clean checkouts at the commit you want documented (typically `main`).
Output is written into `docs/api/` in this repo; commit and push to deploy
(Vercel auto-deploys `main`).

## Pieces

- `extract_python.py` — AST-exact extraction for Python trees.
- `extract_multi.py` — documentation-oriented extraction for Dart, Swift,
  TypeScript, C/C++.
- `assemble.py` — copies module pages into `docs/api/<section>/` and builds
  each section index, merging in the curated overview from `curated/<section>.md`.
- `curated/` — hand-written subsystem guides woven into each reference index.
  Edit these to change the narrative; they are the part of the reference that
  is not auto-generated.

Generated files (`*.g.dart`, l10n) and vendored third-party trees are excluded
by design.
