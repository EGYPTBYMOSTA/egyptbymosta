#!/usr/bin/env python3
"""
Rebuild the hreflang block on every English page from build.alternates().

A page's own head block can go stale when a language is added: the switcher
picks it up, the head block does not. This pass replaces the alternate links
on every English HTML page with a freshly generated set, and touches nothing
else.
"""

import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import build  # noqa: E402

ALT = re.compile(r'\n[ \t]*<link rel="alternate" hreflang="[^"]+"[^>]*>')


def en_path_for(rel):
    if rel.endswith("index.html"):
        url = "/" + rel[: -len("index.html")]
        return url.rstrip("/") or "/"
    return "/" + rel[:-5]


def main():
    root = build.ROOT
    changed = 0
    for path in sorted(list(root.glob("*.html")) + list(root.glob("blog/*.html")) + list(root.glob("destinations/*.html"))):
        rel = path.relative_to(root).as_posix()
        if rel == "404.html":
            continue
        html = path.read_text(encoding="utf-8")
        if not ALT.search(html):
            continue
        new = ALT.sub("", html)
        m = re.search(r'(<link rel="canonical" href="[^"]+">)', new)
        if not m:
            continue
        new = new.replace(m.group(1), m.group(1) + "\n" + build.alternates(en_path_for(rel)), 1)
        if new != html:
            path.write_text(new, encoding="utf-8")
            changed += 1
    print(f"{changed} pages: hreflang block rebuilt")


if __name__ == "__main__":
    main()
