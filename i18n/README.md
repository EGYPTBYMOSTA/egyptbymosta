# Translations

The Arabic, Spanish and French pages are generated, so the copy lives in one
place instead of being spread over thirty HTML files.

```
python3 i18n/build.py     # writes /ar/, /es/ and /fr/
python3 i18n/patch_en.py  # adds the language switcher and hreflang to the English pages
python3 i18n/sitemap.py   # rewrites sitemap.xml with the alternates
```

Run all three after changing copy or adding a page.

- `content/ar.json`, `content/es.json`, `content/fr.json` hold every string, plus
  the title, description and share text for each page.
- `build.py` owns the markup: the head, the header and footer, the call to action
  panel and the three page shapes (home, destinations index, destination).
- `patch_en.py` touches the English pages only to add the switcher and the
  hreflang alternates; nothing else on them changes.
- `../ar.css` is loaded by the Arabic pages only: Amiri for headings, no
  letter-spacing, and the layout mirrored.

A page that is not translated yet keeps its English address, so a link never
lands on a 404. When a page is added to `PAGES` in `build.py` and given copy in
all three languages, its links switch over on the next build.
