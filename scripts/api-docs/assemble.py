#!/usr/bin/env python3
"""Assemble generated extraction output into the docsify site tree.

Copies module pages into docs/api/<section>/ and builds a README.md index
per section grouping modules by their first path segments.
"""
import json
import os
import shutil
import sys
from collections import defaultdict

def assemble(section, gendir, siteroot, title, blurb):
    outdir = os.path.join(siteroot, "api", section)
    os.makedirs(outdir, exist_ok=True)
    index_path = os.path.join(gendir, "_index.json")
    entries = json.load(open(index_path))
    # entries: (rel, page, ntypes/classes, nfuncs, [lang])
    groups = defaultdict(list)
    total_t = total_f = 0
    for e in entries:
        rel, page, nt, nf = e[0], e[1], e[2], e[3]
        total_t += nt
        total_f += nf
        parts = rel.split("/")
        grp = "/".join(parts[:2]) if len(parts) > 2 else parts[0]
        groups[grp].append((rel, page, nt, nf))
        src = os.path.join(gendir, page + ".md")
        if os.path.exists(src):
            shutil.copyfile(src, os.path.join(outdir, page + ".md"))
    curated_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "curated", section + ".md")
    curated = open(curated_path).read().strip() if os.path.exists(curated_path) else ""
    lines = [f"# {title}\n", blurb + "\n"]
    if curated:
        lines.append(curated + "\n")
    lines.append(f"**{len(entries)} modules · {total_t} classes/types · {total_f} public functions**\n")
    lines.append("## Modules\n")
    for grp in sorted(groups):
        mods = sorted(groups[grp])
        lines.append(f"### `{grp}/`\n")
        for rel, page, nt, nf in mods:
            mod = rel[:-3].replace("/", ".") if rel.endswith(".py") else rel
            lines.append(f"- [`{mod}`](api/{section}/{page}.md) — {nt} classes/types, {nf} functions")
        lines.append("")
    with open(os.path.join(outdir, "README.md"), "w") as f:
        f.write("\n".join(lines))
    print(f"{section}: {len(entries)} modules indexed, {total_t} types, {total_f} funcs")

if __name__ == "__main__":
    assemble(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
