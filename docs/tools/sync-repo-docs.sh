#!/usr/bin/env bash
# Copy each repo's docs/requirements.md + docs/design.md into docs/repos/<name>/.
# Run from the whispy repo with sibling checkouts of the other repos
# (copies keep the docs site self-contained and versioned with it).
#   WORKSPACE=/path/to/parent bash docs/tools/sync-repo-docs.sh
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
WS="${WORKSPACE:-$(dirname "$ROOT")}"
for pair in apps:thothcraft-apps iot:thothcraft-iot brain:thothcraft-brain whispy:whispy; do
  key="${pair%%:*}"; repo="${pair#*:}"
  dir="$WS/$repo"; [ "$key" = whispy ] && dir="$ROOT"
  sub=docs; pre=""; [ "$key" = apps ] && { sub=design; pre=apps-; }
  mkdir -p "$ROOT/docs/repos/$key"
  for f in requirements design; do
    src="$dir/$sub/$pre$f.md"
    if [ ! -f "$src" ]; then echo "missing $src" >&2; continue; fi
    {
      printf '> Source: `%s/'"$sub/$pre"'%s.md` — edit there, then run `docs/tools/sync-repo-docs.sh`.\n\n' "$repo" "$f"
      cat "$src"
    } > "$ROOT/docs/repos/$key/$f.md"
  done
done
echo synced
