#!/usr/bin/env python3
"""Normalise the Google Fonts URL on every page.

Some pages were generated before the font substitution was fixed and carry a
malformed query (family=family=..., Playfair repeated). Google answers those
with 400, so the page loads no webfont at all. This rewrites the css2 query on
every html file to the correct one for that language.
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import build  # noqa: E402

ROOT = build.ROOT
FONTS = {"ar": build.FONTS_ARABIC, "zh": build.FONTS_ZH, "ja": build.FONTS_JA,
         "ru": build.FONTS_RU, "ko": build.FONTS_KO, "he": build.FONTS_HE}
PATTERN = re.compile(r'fonts\.googleapis\.com/css2\?[^"\']*')

changed = 0
for path in ROOT.rglob("*.html"):
    rel = path.relative_to(ROOT).parts
    if rel[0] in ("i18n", ".git", "node_modules"):
        continue
    lang = rel[0] if rel[0] in FONTS or rel[0] in {e["dir"] for e in build.LANGS} else "en"
    want = "fonts.googleapis.com/css2?" + FONTS.get(lang, build.FONTS_LATIN) + "&display=swap"
    text = path.read_text(encoding="utf-8")
    if not PATTERN.search(text):
        continue
    new = PATTERN.sub(want, text)
    if new != text:
        path.write_text(new, encoding="utf-8")
        changed += 1
print(f"{changed} pages: fonts url normalised")
