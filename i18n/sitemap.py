#!/usr/bin/env python3
"""
Rewrite sitemap.xml with the language alternates.

Every page that exists in all four languages gets an xhtml:link alternate for
each language plus x-default, and the /ar/, /es/ and /fr/ addresses are added
as their own entries. Run after i18n/build.py.
"""

import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import build  # noqa: E402

SITE = build.SITE
ROOT = build.ROOT
SITEMAP = ROOT / "sitemap.xml"

NS = 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml"'


def alternates(en_path, indent="    "):
    out = []
    for entry_ in build.LANGS:
        out.append(f'{indent}<xhtml:link rel="alternate" hreflang="{entry_["code"]}" href="{build.canonical(entry_["dir"], en_path)}"/>')
    out.append(f'{indent}<xhtml:link rel="alternate" hreflang="x-default" href="{build.canonical("en", en_path)}"/>')
    return "\n".join(out)


def entry(loc, en_path, priority="0.8"):
    return (
        "  <url>\n"
        f"    <loc>{loc}</loc>\n"
        f"{alternates(en_path)}\n"
        "    <changefreq>monthly</changefreq>\n"
        f"    <priority>{priority}</priority>\n"
        "  </url>"
    )


def main():
    """English pages first, then every language whose page exists."""
    import stage2

    blocks = []
    english = [(key, en, "1.0" if en == "/" else "0.8") for key, en, _ in build.PAGES]
    for key, en_path, priority in english:
        blocks.append(entry(SITE + en_path + ("/" if en_path == "/destinations" else ""), en_path, priority))

    for key, rel, url in stage2.PAGES:
        blocks.append(
            "  <url>\n"
            f"    <loc>{SITE + url + ('/' if url == '/blog' else '')}</loc>\n"
            f"{alternates(url)}\n"
            "    <changefreq>monthly</changefreq>\n"
            "    <priority>0.7</priority>\n"
            "  </url>"
        )

    blocks.append(
        "  <url>\n"
        f"    <loc>{SITE}/privacy</loc>\n"
        "    <changefreq>yearly</changefreq>\n"
        "    <priority>0.3</priority>\n"
        "  </url>"
    )

    for code in build.TRANSLATED:
        for key, en_path, _ in build.PAGES:
            blocks.append(entry(build.canonical(code, en_path), en_path, "0.9" if key == "home" else "0.7"))
        for key, rel, url in stage2.PAGES:
            if build.page_file(code, url) is not None:
                blocks.append(entry(build.canonical(code, url), url, "0.6"))

    out = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f"<urlset {NS}>\n"
        + "\n".join(blocks)
        + "\n</urlset>\n"
    )
    SITEMAP.write_text(out, encoding="utf-8")
    print(f"{len(blocks)} urls written to sitemap.xml")


if __name__ == "__main__":
    main()
