#!/usr/bin/env python3
"""One photo per place: a post keeps a picture only when the picture is of that
place, and a related card only shows the picture of the post it points at.

Generic site images were being reused across posts, including cards whose alt
text described a different place entirely. Anything unverified comes out.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
BLOG = ROOT / "blog"

# posts whose own hero is a real photo of that place
KEEP = {
    "al-azhar-park": ("/images/al-azhar-park.webp", "Al-Azhar Park above the old walls of Cairo"),
    "esna-temple": ("/images/esna-temple.webp", "The columns of the temple of Esna, below street level"),
    "khan-el-khalili": ("/images/khan-el-khalili.webp", "A street in Khan el-Khalili, Cairo"),
    "nubian-villages": ("/images/nubian-village-aswan.webp", "White domed roofs of a Nubian village on the bank of the Nile at Aswan"),
    "alexandria-the-city-most-visitors-skip": ("/alexandria.webp", "The corniche and waterfront in Alexandria"),
    "luxor-in-two-days": ("/luxor.webp", "Temple columns on the west bank at Luxor"),
    "red-sea-without-diving": ("/red-sea.webp", "The Red Sea shore with the desert behind it"),
    "seven-days-in-egypt": ("/Cairo.webp", "The Pyramids and Sphinx on the Giza plateau at sunrise"),
}

# posts carrying a hero that belongs to another place
DROP_HERO = {"aswan-and-abu-simbel", "siwa-and-the-western-desert", "what-to-eat-in-egypt",
             "beyond-the-pyramids", "first-timer-mistakes-in-egypt", "taking-photos-in-egypt",
             "what-a-nile-cruise-is-actually-like", "when-to-come-to-egypt"}

hero_removed = cards_fixed = cards_dropped = 0

for path in sorted(BLOG.glob("*.html")):
    text = path.read_text(encoding="utf-8")
    slug = path.stem

    if slug in DROP_HERO:
        new = re.sub(r'\s*<div class="place-photo">.*?</div>\s*\n(\s*<p class="photo-credit">.*?</p>\s*\n)?', "\n", text, flags=re.S)
        if new != text:
            text = new
            hero_removed += 1

    def fix_card(m):
        global cards_fixed, cards_dropped
        block = m.group(0)
        target = m.group(1).rstrip("/").split("/")[-1]
        photo = KEEP.get(target)
        if photo:
            src, alt = photo
            block = re.sub(r'<img[^>]*>', f'<img src="{src}" alt="{alt}" width="600" height="340" loading="lazy" decoding="async">', block, count=1)
            cards_fixed += 1
        else:
            block = re.sub(r'\s*<img[^>]*>', "", block, count=1)
            cards_dropped += 1
        return block

    text = re.sub(r'<a class="blog-card" href="/blog/([a-z0-9-]+)/?">.*?</a>', fix_card, text, flags=re.S)
    path.write_text(text, encoding="utf-8")

print(f"{hero_removed} heroes removed, {cards_fixed} card photos matched to their place, {cards_dropped} card photos removed")
