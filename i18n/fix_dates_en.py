#!/usr/bin/env python3
"""Rewrite the English blog dates from the date plan.

Two places carry a post's date in English: the card on any blog page
(`post-meta` right above the title) and the post's own kicker and date line.
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import date_plan  # noqa: E402

ROOT = HERE.parent

CARD = re.compile(r'(<p class="post-meta">)([^<]*)(</p>\s*<h3>)([^<]*)(</h3>)')


def card_date(title):
    for slug, (en_title, old, new) in date_plan.POSTS.items():
        if title.strip() == en_title:
            return date_plan.fmt("en", *new)
    return None


changed_cards = 0
for path in sorted(ROOT.glob("blog/*.html")):
    text = path.read_text(encoding="utf-8")

    def sub(m):
        global changed_cards
        new = card_date(m.group(4))
        if new and m.group(2).strip() != new:
            changed_cards += 1
            return m.group(1) + new + m.group(3) + m.group(4) + m.group(5)
        return m.group(0)

    new_text = CARD.sub(sub, text)
    if new_text != text:
        path.write_text(new_text, encoding="utf-8")

# own page: kicker and the date + read time line
own = 0
for slug, (en_title, old, new) in date_plan.POSTS.items():
    path = ROOT / "blog" / f"{slug}.html"
    if not path.exists():
        print("missing page", slug)
        continue
    text = path.read_text(encoding="utf-8")
    old_s = date_plan.fmt("en", *old)
    new_s = date_plan.fmt("en", *new)
    if old_s == new_s:
        continue
    before = text
    text = text.replace("BLOG · " + old_s.upper(), "BLOG · " + new_s.upper())
    text = text.replace(old_s + " &middot; ", new_s + " &middot; ")
    text = text.replace(old_s + " · ", new_s + " · ")
    if text != before:
        path.write_text(text, encoding="utf-8")
        own += 1

print(f"{changed_cards} cards, {own} post pages rewritten")
