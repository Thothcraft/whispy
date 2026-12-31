#!/usr/bin/env python3
"""Heuristic API extractor for Dart, Swift, TypeScript, C/C++.

Regex/brace-based parsing: captures doc comments, class/struct/enum/
protocol/interface/extension declarations, methods, and top-level functions.
Not a full grammar — tuned for documentation extraction, not compilation.
"""
import os
import re
import sys
import json

LANG_BY_EXT = {
    ".dart": "dart", ".swift": "swift", ".ts": "ts", ".tsx": "ts",
    ".c": "c", ".h": "c", ".cpp": "cpp", ".cc": "cpp", ".hpp": "cpp",
}

TYPE_KEYWORDS = {
    "dart": r"(?:class|mixin|enum|extension)\s+(\w+)([^{;]*)\{",
    "swift": r"(?:class|struct|enum|protocol|extension|actor)\s+(\w+)([^{;]*)\{",
    "ts": r"(?:class|interface|enum|type|namespace)\s+(\w+)([^{;]*)\{",
    "c": r"(?:struct|enum|union)\s+(\w+)([^{;]*)\{",
    "cpp": r"(?:class|struct|enum|union|namespace)\s+(\w+)([^{;]*)\{",
}

FUNC_PATTERNS = {
    # return type + name + params — heuristic
    "c": re.compile(r"^[\w\s\*&<>]+?\s+(\w+)\s*\(([^;{}]*)\)\s*\{"),
    "cpp": re.compile(r"^[\w\s\*&<>:]+?\s+([\w:~]+)\s*\(([^;{}]*)\)\s*(?:const)?\s*(?:noexcept)?\s*\{"),
    "dart": re.compile(r"^(?:static\s+)?(?:[\w<>\?,\s]+?\s+)?(\w+)\s*\(([^;{}]*)\)\s*(?:async\s*)?(?:async\*\s*)?(?:sync\*\s*)?\{"),
    "swift": re.compile(r"^func\s+(\w+)\s*\(([^;{}]*)\)"),
    "ts": re.compile(r"^(?:async\s+)?(?:function\s+)?(\w+)\s*(?:<[\w,<> ]+>)?\s*\(([^;{}]*)\)\s*(?::\s*[^\{;]+)?\s*\{"),
}


def strip_strings_comments(line):
    return line


def parse_file(path, lang):
    """Parse a source file; return types[] and functions[] with docs."""
    try:
        src = open(path, encoding="utf-8", errors="replace").read()
    except Exception:
        return {"types": [], "functions": [], "error": "unreadable"}
    raw_lines = src.split("\n")
    # merge lines where the opening brace sits alone on the next line
    lines = []
    i = 0
    while i < len(raw_lines):
        cur = raw_lines[i]
        if cur.rstrip().endswith((")", ">", "const", "noexcept", "override")) and i + 1 < len(raw_lines) and raw_lines[i + 1].strip() == "{":
            lines.append(cur.rstrip() + " {")
            i += 2
        else:
            lines.append(cur)
            i += 1
    types = []
    functions = []
    # brace-depth scan collecting doc comments
    depth = 0
    # stack of (name, kind, depth) for type scopes
    scope = []
    pending_doc = []
    pending_decor = []
    type_kw = TYPE_KEYWORDS[lang]
    type_re = re.compile(r"^\s*(?:export\s+)?(?:public\s+)?(?:open\s+)?(?:final\s+)?(?:abstract\s+)?(?:static\s+)?(?:typedef\s+)?" + type_kw)
    fre = FUNC_PATTERNS[lang]

    def flush_doc():
        doc = "\n".join(pending_doc).strip()
        pending_doc.clear()
        return doc

    for i, raw in enumerate(lines):
        line = raw.strip()
        # collect doc comments
        if line.startswith("///") or line.startswith("##"):
            pending_doc.append(line.lstrip("/# "))
            continue
        if line.startswith("/**") or line.startswith("/*"):
            # gather block comment
            block = []
            j = i
            txt = line
            while "*/" not in txt and j < len(lines) - 1:
                block.append(txt.lstrip("/* "))
                j += 1
                txt = lines[j].strip()
            block.append(txt.split("*/")[0].lstrip("/* "))
            for b in block:
                b = b.strip().lstrip("* ")
                if b:
                    pending_doc.append(b)
            continue
        if line.startswith("//"):
            continue
        if line.startswith("@"):
            pending_decor.append(line.split("(")[0].strip("@"))
        # type declaration?
        tm = type_re.match(raw if lang in ("c", "cpp") else line)
        if tm and "(" not in line.split("{")[0]:
            doc = flush_doc()
            kind_m = re.match(r"^\s*(?:export\s+)?(?:public\s+)?(?:open\s+)?(?:final\s+)?(?:abstract\s+)?(?:static\s+)?(?:typedef\s+)?(class|struct|enum|union|protocol|extension|interface|mixin|actor|namespace|type)", raw if lang in ("c", "cpp") else line)
            kind = kind_m.group(1) if kind_m else "type"
            name = tm.group(1)
            heritage = tm.group(2).strip() if tm.group(2) else ""
            entry = {"name": name, "kind": kind, "heritage": heritage, "doc": doc,
                     "lineno": i + 1, "members": [], "decorators": pending_decor[:]}
            pending_decor.clear()
            types.append(entry)
            scope.append((entry, depth + line.count("{") - line.count("}")))
            depth += line.count("{") - line.count("}")
            continue
        # function/method?
        fm = fre.match(line)
        if fm and lang in ("c",) and raw[:1] in (" ", "\t"):
            fm = None
        if fm and len(fm.group(1)) > 1 and fm.group(1) not in (
            "if", "for", "while", "switch", "return", "catch", "do", "else",
            "sizeof", "new", "delete", "require", "import", "when", "guard",
            "init", "deinit", "set", "get", "repeat", "try"):
            doc = flush_doc()
            name = fm.group(1)
            params = re.sub(r"\s+", " ", fm.group(2))[:200]
            entry = {"name": name, "params": params, "doc": doc, "lineno": i + 1,
                     "decorators": pending_decor[:]}
            pending_decor.clear()
            # attach to innermost type scope if any
            target = None
            for ent, close_depth in reversed(scope):
                if depth >= close_depth - 1:
                    target = ent
                    break
            if target is not None and depth > 0 and scope:
                scope[-1][0]["members"].append(entry)
            else:
                functions.append(entry)
        else:
            if line and not pending_doc and line.startswith(("import", "export", "package", "#include", "using")):
                pass
            elif line and not line.startswith(("import", "export", "package", "#include", "using")) and pending_doc:
                # doc comment not followed by decl — discard
                pending_doc.clear()
        depth += line.count("{") - line.count("}")
        while scope and depth < scope[-1][1]:
            scope.pop()
    # de-duplicate member names keeping first occurrence
    for t in types:
        seen = set()
        uniq = []
        for m in t["members"]:
            if m["name"] not in seen:
                seen.add(m["name"])
                uniq.append(m)
        t["members"] = uniq
    seen = set()
    ufn = []
    for f in functions:
        if f["name"] not in seen:
            seen.add(f["name"])
            ufn.append(f)
    return {"types": types, "functions": ufn, "error": None}


def render(relpath, data, repo_link, lang):
    lines = [f"# `{os.path.basename(relpath)}`\n"]
    lines.append(f"<small>`{relpath}` ({lang}) · [source]({repo_link}/{relpath})</small>\n")
    for t in sorted(data["types"], key=lambda t: t["lineno"]):
        heritage = f" {t['heritage']}" if t["heritage"] and len(t["heritage"]) < 120 else ""
        lines.append(f"## {t['kind']} `{t['name']}{heritage}`\n")
        if t["doc"]:
            lines.append(t["doc"] + "\n")
        for m in t["members"]:
            lines.append(f"### `{m['name']}({m['params']})`\n")
            if m["doc"]:
                lines.append(m["doc"] + "\n")
    if data["functions"]:
        lines.append("## Functions\n")
        for f in sorted(data["functions"], key=lambda f: f["lineno"]):
            lines.append(f"### `{f['name']}({f['params']})`\n")
            if f["doc"]:
                lines.append(f["doc"] + "\n")
    return "\n".join(lines)


def scan(root, langs, include=None, exclude=None, exclude_re=None):
    out = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in (
            ".git", "node_modules", ".dart_tool", "build", "dist", ".build",
            "Pods", "libs", "third_party", "vendor", ".venv", "venv", "__pycache__")]
        for fn in sorted(filenames):
            ext = os.path.splitext(fn)[1]
            lang = LANG_BY_EXT.get(ext)
            if not lang or lang not in langs:
                continue
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, root)
            if include and not any(rel.startswith(i) for i in include):
                continue
            if exclude and any(rel.startswith(e) for e in exclude):
                continue
            if exclude_re and re.search(exclude_re, rel):
                continue
            data = parse_file(p, lang)
            if data["types"] or data["functions"]:
                out[rel] = (lang, data)
    return out


def main():
    root, outdir, repo_link, langs = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4].split(",")
    include = sys.argv[5].split(",") if len(sys.argv) > 5 and sys.argv[5] else None
    exclude = sys.argv[6].split(",") if len(sys.argv) > 6 and sys.argv[6] else None
    excl_re = sys.argv[7] if len(sys.argv) > 7 else None
    scanres = scan(root, set(langs), include, exclude, excl_re)
    os.makedirs(outdir, exist_ok=True)
    index = []
    total_types = total_funcs = 0
    for rel, (lang, data) in sorted(scanres.items()):
        page = rel.replace("/", "_").replace(".", "_")
        md = render(rel, data, repo_link, lang)
        with open(os.path.join(outdir, page + ".md"), "w") as f:
            f.write(md)
        nt = len(data["types"])
        nf = len(data["functions"])
        total_types += nt
        total_funcs += nf
        index.append((rel, page, nt, nf, lang))
    with open(os.path.join(outdir, "_index.json"), "w") as f:
        json.dump(index, f)
    print(f"{len(scanres)} files, {total_types} types, {total_funcs} top-level functions")


if __name__ == "__main__":
    main()
