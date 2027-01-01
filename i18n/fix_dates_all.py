#!/usr/bin/env python3
"""Apply the blog date plan everywhere.

Three places carry a date:
  * a post's own kicker and date line (its own source list);
  * a related card's date, which is the string right before that post's title
    in somebody else's source list;
  * the blog index cards, which translate a whole "date · read time" string
    through blog.json.

The translated dicts are maps of English source string -> translation, so a new
date means a new key as well as a new value. Keys are added, never rewritten in
place, because thirteen posts shared one date string and each now has its own.
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import date_plan  # noqa: E402

STAGE = HERE / "stage2"
LANGS = ["ar", "es", "fr", "it", "pt", "pl", "de", "zh", "ja", "ru", "ko", "nl", "he"]
DATE_EN = re.compile(r"^\d{1,2} (January|February|March|April|May|June|July|August|September|October|November|December) \d{4}$")


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def save(p, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


TITLE_TO_NEW = {en: date_plan.fmt("en", *new) for en, old, new in date_plan.POSTS.values()}

# 1. related cards in every source list
card_edits = 0
for p in sorted((STAGE / "source").glob("post-*.json")):
    src = load(p)
    changed = False
    for i in range(1, len(src)):
        item = src[i]
        if item in TITLE_TO_NEW and DATE_EN.match(str(src[i - 1])):
            want = TITLE_TO_NEW[item]
            if src[i - 1] != want:
                src[i - 1] = want
                card_edits += 1
                changed = True
    if changed:
        save(p, src)

# 2. own kicker and date line in the sources (idempotent: only if still stale)
own_edits = 0
for slug, (en_title, old, new) in date_plan.POSTS.items():
    old_en, new_en = date_plan.fmt("en", *old), date_plan.fmt("en", *new)
    if old_en == new_en:
        continue
    p = STAGE / "source" / f"post-{slug}.json"
    if not p.exists():
        continue
    src = load(p)
    changed = False
    for i, item in enumerate(src[:20]):
        if item.startswith("BLOG") and old_en.upper() in item:
            src[i] = item.replace(old_en.upper(), new_en.upper())
            changed = True
        elif item.startswith(old_en):
            src[i] = new_en + item[len(old_en):]
            changed = True
    if changed:
        save(p, src)
        own_edits += 1

# 3. every language: add the new keys with their translated dates
for lang in LANGS:
    d = STAGE / lang
    n = 0
    for slug, (en_title, old, new) in date_plan.POSTS.items():
        old_en, new_en = date_plan.fmt("en", *old), date_plan.fmt("en", *new)
        if old_en == new_en:
            continue
        old_loc, new_loc = date_plan.fmt(lang, *old), date_plan.fmt(lang, *new)
        for p in sorted(d.glob("post-*.json")):
            obj = load(p)
            add = {}
            for k, v in obj.items():
                if old_en in k:
                    add[k.replace(old_en, new_en)] = v.replace(old_loc, new_loc)
            if add:
                obj.update(add)
                save(p, obj)
                n += 1
        bpath = d / "blog.json"
        if bpath.exists():
            b = load(bpath)
            add = {}
            for k, v in b.items():
                if old_en in k:
                    add[k.replace(old_en, new_en)] = v.replace(old_loc, new_loc)
            if add:
                b.update(add)
                save(bpath, b)
    print(lang, n, "post dicts updated")

print(f"{card_edits} related cards, {own_edits} own date lines")
