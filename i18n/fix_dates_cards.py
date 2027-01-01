#!/usr/bin/env python3
"""Give the sixteen re-dated posts a full "date · read time" line on the blog
index, and teach every language how to say those dates.

The blog index translates a whole card line through blog.json, so a date with
no entry there falls back to English. The new cards carried a bare date and no
read time at all, which is why they showed English in every language.
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import date_plan  # noqa: E402

ROOT = HERE.parent
LANGS = ["ar", "es", "fr", "it", "pt", "pl", "de", "zh", "ja", "ru", "ko", "nl", "he"]
MINUTES = {
    "ar": "دقائق قراءة", "es": "min de lectura", "fr": "min de lecture",
    "it": "min di lettura", "pt": "min de leitura", "pl": "min czytania",
    "de": "Min. Lesezeit", "zh": "分钟阅读", "ja": "分で読めます",
    "ru": "мин чтения", "ko": "분 분량", "nl": "min leestijd",
    "he": "דקות קריאה",
}

# read time for each post, taken from its own page
read = {}
for slug in date_plan.POSTS:
    page = ROOT / "blog" / f"{slug}.html"
    text = page.read_text(encoding="utf-8")
    m = re.search(r'post-meta">[^<]*?&middot;\s*(\d+)\s*min read', text)
    if not m:
        m = re.search(r'post-meta">[^<]*?·\s*(\d+)\s*min read', text)
    read[slug] = int(m.group(1)) if m else 6

# 1. the English index cards get the read time back
index = ROOT / "blog" / "index.html"
text = index.read_text(encoding="utf-8")
changed = 0
for slug, (en_title, old, new) in date_plan.POSTS.items():
    want = f'{date_plan.fmt("en", *new)} &middot; {read[slug]} min read'
    pattern = re.compile(r'(<p class="post-meta">)([^<]*)(</p>\s*<h3>' + re.escape(en_title) + r'</h3>)')
    def sub(m, want=want):
        global changed
        if m.group(2) != want:
            changed += 1
            return m.group(1) + want + m.group(3)
        return m.group(0)
    text = pattern.sub(sub, text)
index.write_text(text, encoding="utf-8")

# 2. every language learns the new date strings
for lang in LANGS:
    bpath = HERE / "stage2" / lang / "blog.json"
    b = json.loads(bpath.read_text(encoding="utf-8"))
    added = 0
    for slug, (en_title, old, new) in date_plan.POSTS.items():
        en = date_plan.fmt("en", *new)
        loc = date_plan.fmt(lang, *new)
        n = read[slug]
        for key, val in ((en, loc), (f"{en} · {n} min read", f"{loc} · {n} {MINUTES[lang]}")):
            if b.get(key) != val:
                b[key] = val
                added += 1
    bpath.write_text(json.dumps(b, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lang, added, "entries")
print(changed, "index cards")
