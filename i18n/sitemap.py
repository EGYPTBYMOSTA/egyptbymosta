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
    text = SITEMAP.read_text(encoding="utf-8")
    locs = re.findall(r"<loc>([^<]+)</loc>", text)
    english = [u.replace(SITE, "") or "/" for u in locs
               if not u.replace(SITE, "").startswith(("/ar/", "/es/", "/fr/"))]

    # English entry -> the page key we have translations for
    translated = {en: key for key, en, _ in build.PAGES}
    translated["/destinations/"] = "destinations"
    translated["/destinations/cairo"] = "cairo"
    translated["/destinations/luxor"] = "luxor"
    translated["/destinations/aswan"] = "aswan"
    translated["/destinations/red-sea"] = "red-sea"
    translated["/destinations/siwa"] = "siwa"

    blocks = []
    for path in english:
        loc = SITE + path + ("/" if path == "/destinations" else "")
        priority = "1.0" if path == "/" else "0.8"
        if path in translated:
            blocks.append(entry(loc, path, priority))
        else:
            blocks.append(
                "  <url>\n"
                f"    <loc>{loc}</loc>\n"
                "    <changefreq>monthly</changefreq>\n"
                f"    <priority>{priority}</priority>\n"
                "  </url>"
            )

    for code in build.TRANSLATED:
        for key, en_path, _ in build.PAGES:
            priority = "0.9" if key == "home" else "0.7"
            blocks.append(entry(build.canonical(code, en_path), en_path, priority))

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
