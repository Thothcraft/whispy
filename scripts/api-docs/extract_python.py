#!/usr/bin/env python3
"""Extract API documentation from Python source trees using AST.

Outputs one markdown page per module. Captures classes, methods, functions,
signatures, docstrings, and decorators. Skips private (_prefixed) modules
unless they contain public symbols.
"""
import ast
import os
import sys
import json


def unparse(node):
    try:
        return ast.unparse(node)
    except Exception:
        return "..."


def format_args(args):
    parts = []
    posonly = getattr(args, "posonlyargs", [])
    all_pos = posonly + args.args
    defaults = args.defaults
    num_no_default = len(all_pos) - len(defaults)
    for i, a in enumerate(all_pos):
        s = a.arg
        if a.annotation:
            s += f": {unparse(a.annotation)}"
        di = i - num_no_default
        if di >= 0:
            s += f" = {unparse(defaults[di])}"
        parts.append(s)
    if args.vararg:
        s = "*" + args.vararg.arg
        if args.vararg.annotation:
            s += f": {unparse(args.vararg.annotation)}"
        parts.append(s)
    elif args.kwonlyargs:
        parts.append("*")
    for a, d in zip(args.kwonlyargs, args.kw_defaults):
        s = a.arg
        if a.annotation:
            s += f": {unparse(a.annotation)}"
        if d is not None:
            s += f" = {unparse(d)}"
        parts.append(s)
    if args.kwarg:
        s = "**" + args.kwarg.arg
        if args.kwarg.annotation:
            s += f": {unparse(args.kwarg.annotation)}"
        parts.append(s)
    return ", ".join(parts)


def sig_of(node):
    name = node.name
    args = format_args(node.args)
    ret = ""
    if node.returns:
        ret = f" -> {unparse(node.returns)}"
    prefix = "async " if isinstance(node, ast.AsyncFunctionDef) else ""
    return f"{prefix}{name}({args}){ret}"


def doc_of(node):
    doc = ast.get_docstring(node)
    return doc.strip() if doc else ""


def decorators_of(node):
    return [unparse(d) for d in node.decorator_list]


def extract_file(path):
    try:
        src = open(path, encoding="utf-8").read()
        tree = ast.parse(src)
    except Exception as e:
        return {"error": str(e), "classes": [], "functions": [], "constants": [], "moddoc": ""}
    classes, functions, constants = [], [], []
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            methods, attrs, nested = [], [], []
            for item in node.body:
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    methods.append({
                        "name": item.name,
                        "sig": sig_of(item),
                        "doc": doc_of(item),
                        "decorators": decorators_of(item),
                        "lineno": item.lineno,
                    })
                elif isinstance(item, ast.Assign):
                    for t in item.targets:
                        if isinstance(t, ast.Name) and not t.id.startswith("__"):
                            attrs.append({"name": t.id, "value": unparse(item.value)[:120], "lineno": item.lineno})
                elif isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name):
                    attrs.append({"name": item.target.id, "value": unparse(item.annotation), "lineno": item.lineno})
                elif isinstance(item, ast.ClassDef):
                    nested.append(item.name)
            bases = [unparse(b) for b in node.bases]
            classes.append({
                "name": node.name, "bases": bases, "doc": doc_of(node),
                "decorators": decorators_of(node),
                "methods": methods, "attrs": attrs, "nested": nested,
                "lineno": node.lineno,
            })
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            functions.append({
                "name": node.name, "sig": sig_of(node), "doc": doc_of(node),
                "decorators": decorators_of(node), "lineno": node.lineno,
            })
        elif isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and t.id.isupper():
                    constants.append({"name": t.id, "value": unparse(item.value)[:120] if (item := node) else "", "lineno": node.lineno})
    return {"classes": classes, "functions": functions, "constants": constants, "error": None, "moddoc": (ast.get_docstring(tree) or "").strip()}


def modname(root, path, pkg_roots):
    rel = os.path.relpath(path, root)
    parts = rel[:-3].split(os.sep) if rel.endswith(".py") else rel.split(os.sep)
    if parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(p for p in parts if p)


def scan_tree(root, include=None, exclude=None):
    """Walk root, return {relpath: extraction}."""
    out = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in (
            ".git", "__pycache__", "node_modules", ".venv", "venv", "build",
            ".dart_tool", "dist", "tests", "test")]
        for fn in sorted(filenames):
            if not fn.endswith(".py"):
                continue
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, root)
            if include and not any(rel.startswith(i) for i in include):
                continue
            if exclude and any(rel.startswith(e) for e in exclude):
                continue
            data = extract_file(p)
            if data["classes"] or data["functions"]:
                out[rel] = data
    return out


def render_module(relpath, data, repo_link):
    lines = []
    mod = relpath[:-3].replace("/", ".").replace(".__init__", "")
    lines.append(f"# `{mod}`\n")
    lines.append(f"<small>`{relpath}` · [source]({repo_link}/{relpath})</small>\n")
    if data.get("moddoc"):
        lines.append(data["moddoc"] + "\n")
    for c in data["constants"]:
        lines.append(f"**`{c['name']}`** = `{c['value']}`\n")
    if data["constants"]:
        lines.append("")
    for cls in sorted(data["classes"], key=lambda c: c["lineno"]):
        vis = "" if not cls["name"].startswith("_") else " *(internal)*"
        bases = f"({', '.join(cls['bases'])})" if cls["bases"] else ""
        lines.append(f"## class `{cls['name']}{bases}`{vis}\n")
        if cls["doc"]:
            lines.append(cls["doc"] + "\n")
        if cls["decorators"]:
            lines.append("Decorators: " + ", ".join(f"`{d}`" for d in cls["decorators"]) + "\n")
        for a in cls["attrs"]:
            lines.append(f"- **`{a['name']}`** = `{a['value']}`")
        if cls["attrs"]:
            lines.append("")
        if cls["nested"]:
            lines.append("Nested classes: " + ", ".join(f"`{n}`" for n in cls["nested"]) + "\n")
        pub = [m for m in cls["methods"] if not m["name"].startswith("_") or m["name"].startswith("__")]
        priv = [m for m in cls["methods"] if m["name"].startswith("_") and not m["name"].startswith("__")]
        for group, title in ((pub, None), (priv, "Internal methods")):
            if not group:
                continue
            if title:
                lines.append(f"**{title}**\n")
            for m in sorted(group, key=lambda m: m["lineno"]):
                lines.append(f"### `{m['sig']}`\n")
                if m["decorators"]:
                    lines.append(" ".join(f"`@{d}`" for d in m["decorators"]) + "\n")
                if m["doc"]:
                    lines.append(m["doc"] + "\n")
    pubf = [f for f in data["functions"] if not f["name"].startswith("_")]
    privf = [f for f in data["functions"] if f["name"].startswith("_")]
    for group, title in ((pubf, "## Functions"), (privf, "## Internal functions")):
        if not group:
            continue
        lines.append(f"{title}\n")
        for f in sorted(group, key=lambda f: f["lineno"]):
            lines.append(f"### `{f['sig']}`\n")
            if f["decorators"]:
                lines.append(" ".join(f"`@{d}`" for d in f["decorators"]) + "\n")
            if f["doc"]:
                lines.append(f["doc"] + "\n")
    return "\n".join(lines)


def main():
    root, outdir, repo_link = sys.argv[1], sys.argv[2], sys.argv[3]
    include = sys.argv[4].split(",") if len(sys.argv) > 4 and sys.argv[4] else None
    exclude = sys.argv[5].split(",") if len(sys.argv) > 5 and sys.argv[5] else None
    scan = scan_tree(root, include, exclude)
    os.makedirs(outdir, exist_ok=True)
    index = []
    total_classes = total_funcs = 0
    for rel, data in sorted(scan.items()):
        page = rel[:-3].replace("/", "_").replace(".__init__", "") or "__init__"
        page = page.replace("__init__", "init")
        md = render_module(rel, data, repo_link)
        with open(os.path.join(outdir, page + ".md"), "w") as f:
            f.write(md)
        nc = len(data["classes"])
        nf = len([x for x in data["functions"] if not x["name"].startswith("_")])
        total_classes += nc
        total_funcs += nf
        index.append((rel, page, nc, nf))
    with open(os.path.join(outdir, "_index.json"), "w") as f:
        json.dump(index, f)
    print(f"{len(scan)} modules, {total_classes} classes, {total_funcs} public functions")


if __name__ == "__main__":
    main()
