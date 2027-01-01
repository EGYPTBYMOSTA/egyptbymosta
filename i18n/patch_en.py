#!/usr/bin/env python3
"""
Add the language switcher and the hreflang alternates to the English pages.

Nothing else on those pages changes: the switcher is one block in the header
and one in the footer, and the hreflang block sits under the canonical link.
Safe to run twice; it skips a page that already has them.
"""

import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import build  # noqa: E402

ROOT = build.ROOT

PAGES = [
    "index.html",
    "destinations/index.html",
    "destinations/cairo.html",
    "destinations/luxor.html",
    "destinations/aswan.html",
    "destinations/red-sea.html",
    "destinations/siwa.html",
]

EN_PATH = {
    "index.html": "/",
    "destinations/index.html": "/destinations",
    "destinations/cairo.html": "/destinations/cairo",
    "destinations/luxor.html": "/destinations/luxor",
    "destinations/aswan.html": "/destinations/aswan",
    "destinations/red-sea.html": "/destinations/red-sea",
    "destinations/siwa.html": "/destinations/siwa",
}

FOOTER_NAV = re.compile(r'(<nav class="footer-links"[^>]*>.*?</nav>)', re.S)


def patch(rel):
    path = ROOT / rel
    html = path.read_text(encoding="utf-8")
    en_path = EN_PATH[rel]
    changed = []

    if 'hreflang="ar"' not in html:
        m = re.search(r'(\s*<link rel="canonical" href="[^"]+">)', html)
        if not m:
            raise SystemExit(f"no canonical in {rel}")
        html = html.replace(m.group(1), m.group(1) + "\n" + build.alternates(en_path), 1)
        changed.append("hreflang")

    if 'class="lang-switch' not in html:
        html = html.replace(
            "</header>",
            "  " + build.lang_switch("en", en_path) + "\n</header>",
            1,
        )
        changed.append("header switch")

        m = FOOTER_NAV.search(html)
        if not m:
            raise SystemExit(f"no footer links in {rel}")
        html = html.replace(
            m.group(1),
            m.group(1) + "\n      " + build.lang_switch("en", en_path, "lang-switch footer-lang"),
            1,
        )
        changed.append("footer switch")

    if changed:
        path.write_text(html, encoding="utf-8")
    print(f"{rel}: {', '.join(changed) if changed else 'already done'}")


if __name__ == "__main__":
    for rel in PAGES:
        patch(rel)
