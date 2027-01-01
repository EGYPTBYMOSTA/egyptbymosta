# Translations

Fourteen languages: English at the root, then ar, es, fr, pl, pt, it, zh, ja,
de, ru, ko, nl, he. English is the source of truth for markup and design; every
other language is generated from it.

## Build

    bash i18n/render.sh

One pass, in this order, because each step feeds the next:

1. `i18n/stage2.py build` — the hand-written English pages (about, gallery,
   work with me, faq, contact, the four pillar pages, the blog index and the
   twelve posts) are copied and their visible strings swapped for the
   translation. Stage two runs first so the language menus can see which of
   those pages already exist.
2. `i18n/build.py` — the stage-one pages (homepage, destinations index, five
   destination pages) built from `i18n/content/<lang>.json`.
3. `i18n/patch_en.py` — the English stage-one pages get the switcher and the
   hreflang block.
4. `i18n/stage2.py patch-en` — the same for the English stage-two pages.
5. `i18n/stage2.py build` again, so the stage-two pages pick up the menu
   entries for pages that now exist.
6. `i18n/sitemap.py` — sitemap.xml.

## Content

- `i18n/content/<lang>.json` — stage one copy (homepage, destinations, five
  destination pages), one file per language.
- `i18n/stage2/source/<page>.json` — every visible string on an English
  stage-two page, extracted in document order. `python3 i18n/stage2.py extract`
  refreshes these after an English page changes.
- `i18n/stage2/<lang>/common.json` — the chrome (nav, call to action, footer),
  generated once per language from `i18n/content/<lang>.json`.
- `i18n/stage2/<lang>/<page>.json` — that page's strings, keyed by the English
  string. A page is only built for a language once this file exists, so a
  half-translated page never ships.

## Rules

- A translated menu offers only pages that exist in that language; an item
  appears when its translation lands. The language switcher always lists all
  fourteen. English is never changed except for the switcher and hreflang.
- `python3 i18n/stage2.py build --check` rebuilds each English page with no
  dictionary and must produce no diff: that proves the markup is untouched.
- Stylesheets: `ar.css` carries the right-to-left layout and is shared with
  Hebrew, `he.css` the Hebrew type, `cjk.css` Chinese, Japanese and Korean,
  `ru.css` Russian.

## Still to translate

gallery, work with me, faq, contact, travel, podcast, then the blog index and
the twelve posts. The blog index and the posts must land together, otherwise
the index sends readers into English.
