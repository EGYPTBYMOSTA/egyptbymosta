#!/usr/bin/env python3
"""
Build the Arabic, Spanish and French trees of egyptbymosta.

    python3 i18n/build.py            # writes /ar/, /es/, /fr/

The English pages stay the source of truth for markup and for the design:
this script only emits the localized copies, with their own head, chrome and
translated copy from i18n/content/<lang>.json. Run i18n/patch_en.py to add the
language switcher and the hreflang alternates to the English pages.
"""

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "i18n" / "content"
SITE = "https://egyptbymosta.pages.dev"

LANGS = [
    {"dir": "",   "code": "en",      "lang": "en",      "name": "English",   "locale": "en_US", "dir_attr": ""},
    {"dir": "ar", "code": "ar",      "lang": "ar",      "name": "العربية",   "locale": "ar_EG", "dir_attr": "rtl"},
    {"dir": "es", "code": "es",      "lang": "es",      "name": "Español",   "locale": "es_ES", "dir_attr": ""},
    {"dir": "fr", "code": "fr",      "lang": "fr",      "name": "Français",  "locale": "fr_FR", "dir_attr": ""},
    {"dir": "pl", "code": "pl",      "lang": "pl",      "name": "Polski",    "locale": "pl_PL", "dir_attr": ""},
    {"dir": "pt", "code": "pt-BR",   "lang": "pt-BR",   "name": "Português", "locale": "pt_BR", "dir_attr": ""},
    {"dir": "it", "code": "it",      "lang": "it",      "name": "Italiano",  "locale": "it_IT", "dir_attr": ""},
    {"dir": "zh", "code": "zh-Hans", "lang": "zh-Hans", "name": "中文",       "locale": "zh_CN", "dir_attr": ""},
    {"dir": "ja", "code": "ja",      "lang": "ja",      "name": "日本語",     "locale": "ja_JP", "dir_attr": ""},
    {"dir": "de", "code": "de",      "lang": "de",      "name": "Deutsch",   "locale": "de_DE", "dir_attr": ""},
    {"dir": "ru", "code": "ru",      "lang": "ru",      "name": "Русский",   "locale": "ru_RU", "dir_attr": ""},
    {"dir": "ko", "code": "ko",      "lang": "ko",      "name": "한국어",     "locale": "ko_KR", "dir_attr": ""},
    {"dir": "nl", "code": "nl",      "lang": "nl",      "name": "Nederlands","locale": "nl_NL", "dir_attr": ""},
    {"dir": "he", "code": "he",      "lang": "he",      "name": "עברית",     "locale": "he_IL", "dir_attr": "rtl"},
]
BY_DIR = {entry["dir"]: entry for entry in LANGS}
TRANSLATED = [entry["dir"] for entry in LANGS if entry["dir"]]

# key, English url, output path relative to the language root
PAGES = [
    ("home", "/", "index.html"),
    ("destinations", "/destinations", "destinations/index.html"),
    ("cairo", "/destinations/cairo", "destinations/cairo.html"),
    ("luxor", "/destinations/luxor", "destinations/luxor.html"),
    ("aswan", "/destinations/aswan", "destinations/aswan.html"),
    ("red-sea", "/destinations/red-sea", "destinations/red-sea.html"),
    ("siwa", "/destinations/siwa", "destinations/siwa.html"),
]

# Pages that exist in every language after this build. A link to anything else
# keeps its English address until the next stage translates that page.
BUILT = {en for _, en, _ in PAGES}

# Nav order follows the English header. localized href None -> English for now.
NAV = [
    ("home", "/", True),
    ("destinations", "/destinations", True),
    ("gallery", "/gallery", False),
    ("about", "/about", False),
    ("contact", "/contact", False),
    ("blog", "/blog", False),
    ("work", "/work-with-me", False),
    ("faq", "/faq", False),
]

WHATSAPP = (
    "https://wa.me/201004280294?text=Hello%20Mostafa%2C%20I%20am%20interested"
    "%20in%20Egypt%20travel%20experiences."
)
INSTAGRAM = "https://www.instagram.com/egyptbymosta"

SOCIALS = [
    ("facebook", "https://www.facebook.com/egyptbymostahassan",
     '<svg class="icon" viewBox="0 0 320 512" width="1em" height="1em" aria-hidden="true" focusable="false"><path d="M80 299.3V512H196V299.3h86.5l18-97.8H196V166.9c0-51.7 20.3-71.5 72.7-71.5c16.3 0 29.4 .4 37 1.2V7.9C291.4 4 256.4 0 236.2 0C129.3 0 80 50.5 80 159.4v42.1H14v97.8H80z"/></svg>'),
    ("instagram", "https://www.instagram.com/egyptbymosta",
     '<svg class="icon" viewBox="0 0 448 512" width="1em" height="1em" aria-hidden="true" focusable="false"><path d="M224.1 141c-63.6 0-114.9 51.3-114.9 114.9s51.3 114.9 114.9 114.9S339 319.5 339 255.9 287.7 141 224.1 141zm0 189.6c-41.1 0-74.7-33.5-74.7-74.7s33.5-74.7 74.7-74.7 74.7 33.5 74.7 74.7-33.6 74.7-74.7 74.7zm146.4-194.3c0 14.9-12 26.8-26.8 26.8-14.9 0-26.8-12-26.8-26.8s12-26.8 26.8-26.8 26.8 12 26.8 26.8zm76.1 27.2c-1.7-35.9-9.9-67.7-36.2-93.9-26.2-26.2-58-34.4-93.9-36.2-37-2.1-147.9-2.1-184.9 0-35.8 1.7-67.6 9.9-93.9 36.1s-34.4 58-36.2 93.9c-2.1 37-2.1 147.9 0 184.9 1.7 35.9 9.9 67.7 36.2 93.9s58 34.4 93.9 36.2c37 2.1 147.9 2.1 184.9 0 35.9-1.7 67.7-9.9 93.9-36.2 26.2-26.2 34.4-58 36.2-93.9 2.1-37 2.1-147.8 0-184.8zM398.8 388c-7.8 19.6-22.9 34.7-42.6 42.6-29.5 11.7-99.5 9-132.1 9s-102.7 2.6-132.1-9c-19.6-7.8-34.7-22.9-42.6-42.6-11.7-29.5-9-99.5-9-132.1s-2.6-102.7 9-132.1c7.8-19.6 22.9-34.7 42.6-42.6 29.5-11.7 99.5-9 132.1-9s102.7-2.6 132.1 9c19.6 7.8 34.7 22.9 42.6 42.6 11.7 29.5 9 99.5 9 132.1s2.7 102.7-9 132.1z"/></svg>'),
    ("tiktok", "https://www.tiktok.com/@egyptbymosta",
     '<svg class="icon" viewBox="0 0 448 512" width="1em" height="1em" aria-hidden="true" focusable="false"><path d="M448,209.91a210.06,210.06,0,0,1-122.77-39.25V349.38A162.55,162.55,0,1,1,185,188.31V278.2a74.62,74.62,0,1,0,52.23,71.18V0l88,0a121.18,121.18,0,0,0,1.86,22.17h0A122.18,122.18,0,0,0,381,102.39a121.43,121.43,0,0,0,67,20.14Z"/></svg>'),
    ("youtube", "https://www.youtube.com/@EgyptByMosta",
     '<svg class="icon" viewBox="0 0 576 512" width="1em" height="1em" aria-hidden="true" focusable="false"><path d="M549.655 124.083c-6.281-23.65-24.787-42.276-48.284-48.597C458.781 64 288 64 288 64S117.22 64 74.629 75.486c-23.497 6.322-42.003 24.947-48.284 48.597-11.412 42.867-11.412 132.305-11.412 132.305s0 89.438 11.412 132.305c6.281 23.65 24.787 41.5 48.284 47.821C117.22 448 288 448 288 448s170.78 0 213.371-11.486c23.497-6.321 42.003-24.171 48.284-47.821 11.412-42.867 11.412-132.305 11.412-132.305s0-89.438-11.412-132.305zm-317.51 213.508V175.185l142.739 81.205-142.739 81.201z"/></svg>'),
]

WHATSAPP_SVG = '<svg class="icon" viewBox="0 0 448 512" width="1em" height="1em" aria-hidden="true" focusable="false"><path d="M380.9 97.1C339 55.1 283.2 32 223.9 32c-122.4 0-222 99.6-222 222 0 39.1 10.2 77.3 29.6 111L0 480l117.7-30.9c32.4 17.7 68.9 27 106.1 27h.1c122.3 0 224.1-99.6 224.1-222 0-59.3-25.2-115-67.1-157zm-157 341.6c-33.2 0-65.7-8.9-94-25.7l-6.7-4-69.8 18.3L72 359.2l-4.4-7c-18.5-29.4-28.2-63.3-28.2-98.2 0-101.7 82.8-184.5 184.6-184.5 49.3 0 95.6 19.2 130.4 54.1 34.8 34.9 56.2 81.2 56.1 130.5 0 101.8-84.9 184.6-186.6 184.6zm101.2-138.2c-5.5-2.8-32.8-16.2-37.9-18-5.1-1.9-8.8-2.8-12.5 2.8-3.7 5.6-14.3 18-17.6 21.8-3.2 3.7-6.5 4.2-12 1.4-32.6-16.3-54-29.1-75.5-66-5.7-9.8 5.7-9.1 16.3-30.3 1.8-3.7.9-6.9-.5-9.7-1.4-2.8-12.5-30.1-17.1-41.2-4.5-10.8-9.1-9.3-12.5-9.5-3.2-.2-6.9-.2-10.6-.2-3.7 0-9.7 1.4-14.8 6.9-5.1 5.6-19.4 19-19.4 46.3 0 27.3 19.9 53.7 22.6 57.4 2.8 3.7 39.1 59.7 94.8 83.8 35.2 15.2 49 16.5 66.6 13.9 10.7-1.6 32.8-13.4 37.4-26.4 4.6-13 4.6-24.1 3.2-26.4-1.3-2.5-5-3.9-10.5-6.6z"/></svg>'

EYE_ICON = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' "
    "fill='none' stroke='%23D4AF63' stroke-width='1.55' stroke-linecap='round' "
    "stroke-linejoin='round'%3E%3Cpath d='M4 6.6C8.4 3.1 15.6 3.1 20 6.1'/%3E%3Cpath "
    "d='M2.7 11.7C7.3 7.8 16.7 7.8 21.3 11.3'/%3E%3Cpath d='M2.7 11.7c4.6 3.8 14 3.7 "
    "18.6-.4'/%3E%3Ccircle cx='12' cy='11.5' r='2.5' fill='%23D4AF63' stroke='none'/%3E"
    "%3Cpath d='M8.9 15.2C7.7 16.6 6.7 18.1 6.2 19.5c.9.35 1.9.1 2.5-.6'/%3E%3Cpath "
    "d='M12.4 14.7V21.2'/%3E%3C/svg%3E"
)

FONTS_LATIN = ("family=Cairo:wght@400;500;600;700;800"
               "&family=Playfair+Display:wght@500;600;700")
FONTS_KO = ("family=Noto+Sans+KR:wght@400;500;700"
            "&family=Noto+Serif+KR:wght@500;600;700"
            "&family=Cairo:wght@400;500;600;700;800"
            "&family=Playfair+Display:wght@500;600;700")
FONTS_HE = ("family=Frank+Ruhl+Libre:wght@400;500;700;900"
            "&family=Assistant:wght@400;500;600;700"
            "&family=Cairo:wght@400;500;600;700;800"
            "&family=Playfair+Display:wght@500;600;700")
FONTS_RU = ("family=PT+Serif:wght@400;700"
            "&family=PT+Sans:wght@400;700"
            "&family=Cairo:wght@400;500;600;700;800"
            "&family=Playfair+Display:wght@500;600;700")
FONTS_ZH = ("family=Noto+Sans+SC:wght@400;500;700"
            "&family=Noto+Serif+SC:wght@500;600;700"
            "&family=Cairo:wght@400;500;600;700;800"
            "&family=Playfair+Display:wght@500;600;700")
FONTS_JA = ("family=Noto+Sans+JP:wght@400;500;700"
            "&family=Noto+Serif+JP:wght@500;600;700"
            "&family=Cairo:wght@400;500;600;700;800"
            "&family=Playfair+Display:wght@500;600;700")
FONTS_ARABIC = ("family=Amiri:wght@400;700"
                "&family=Cairo:wght@400;500;600;700;800"
                "&family=Playfair+Display:wght@500;600;700")


def load(lang):
    with open(CONTENT / f"{lang}.json", encoding="utf-8") as fh:
        return json.load(fh)


def page_file(lang, en_path):
    """The file behind an English path in this language, or None.

    A page can be a flat file (ar/about.html) or a directory index
    (ar/blog/index.html), and both count as the page existing."""
    rel = en_path.strip("/")
    if not rel:
        return None
    flat = ROOT / lang / (rel + ".html")
    if flat.exists():
        return flat
    index = ROOT / lang / rel / "index.html"
    if index.exists():
        return index
    return None


def has_page(lang, en_path):
    """True when this language actually has that page. English has them all."""
    if lang == "":
        return True
    if en_path in BUILT:
        return True
    return page_file(lang, en_path) is not None


def localized_href(lang, en_path):
    """Address of an English path in the language `lang` (a directory code)."""
    if lang == "":
        return en_path
    if en_path == "/":
        return f"/{lang}/"
    if en_path in BUILT:
        return f"/{lang}{en_path}" + ("/" if en_path == "/destinations" else "")
    # stage two: the localized page exists as soon as its translation is built
    found = page_file(lang, en_path)
    if found is None:
        return en_path
    if found.name == "index.html":
        return f"/{lang}/{en_path.strip('/')}/"
    return f"/{lang}{en_path}"


def contact_href(lang):
    """A "write to me" button keeps the visitor in their language: the contact
    page when it exists, WhatsApp until then."""
    return localized_href(lang, "/contact") if has_page(lang, "/contact") else WHATSAPP


def canonical(lang, en_path):
    return SITE + localized_href(lang, en_path)


def alternates(en_path):
    out = []
    for entry in LANGS:
        out.append(f'  <link rel="alternate" hreflang="{entry["code"]}" href="{canonical(entry["dir"], en_path)}">')
    out.append(f'  <link rel="alternate" hreflang="x-default" href="{canonical("", en_path)}">')
    return "\n".join(out)


def lang_menu(lang, en_path, cls="lang-menu"):
    """Globe + current language, opening every language. Native <details>: it
    works without JavaScript, opens with Enter or Space and is tabbable."""
    current_entry = BY_DIR.get(lang, BY_DIR[""])
    items = []
    for entry in LANGS:
        code = entry["dir"]
        href = localized_href(code, en_path)
        current = ' aria-current="true"' if code == lang else ""
        items.append(
            f'      <li><a href="{href}" hreflang="{entry["code"]}" lang="{entry["lang"]}"{current}>{entry["name"]}</a></li>'
        )
    return f"""<details class="{cls}">
  <summary aria-label="{current_entry["name"]}">
    <svg class="icon lang-menu-globe" viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c2.8 3.4 2.8 14.6 0 18"/><path d="M12 3c-2.8 3.4-2.8 14.6 0 18"/></svg>
    <span class="lang-menu-current">{current_entry["name"]}</span>
    <span class="lang-menu-code">{entry["code"].split("-")[0].upper() if False else current_entry["code"].split("-")[0].upper()}</span>
  </summary>
  <ul class="lang-menu-list">
{chr(10).join(items)}
  </ul>
</details>"""


def head(lang, data, page_key, en_path, body_class=""):
    p = data["pages"][page_key]
    entry = BY_DIR[lang]
    fonts = {"ar": FONTS_ARABIC, "zh": FONTS_ZH, "ja": FONTS_JA, "ru": FONTS_RU,
             "ko": FONTS_KO, "he": FONTS_HE}.get(lang, FONTS_LATIN)
    font_url = f"https://fonts.googleapis.com/css2?{fonts}&display=swap"
    html_lang = entry["lang"]
    dir_attr = ' dir="rtl"' if entry["dir_attr"] == "rtl" else ""
    EXTRA_CSS = {"ar": ["/ar.css"], "he": ["/ar.css", "/he.css"],
                 "zh": ["/cjk.css"], "ja": ["/cjk.css"], "ko": ["/cjk.css"],
                 "ru": ["/ru.css"]}
    extra = "".join(f'\n  <link rel="stylesheet" href="{css}">' for css in EXTRA_CSS.get(lang, []))
    og_alts = "\n".join(
        f'  <meta property="og:locale:alternate" content="{BY_DIR[code]["locale"]}">'
        for code in TRANSLATED if code != lang
    )
    preloads = ""
    if page_key in ("home", "destinations"):
        preloads = (
            '\n  <link rel="preload" as="image" href="/egypt-background-1400.webp" '
            'media="(min-width: 701px)" fetchpriority="high">'
            '\n  <link rel="preload" as="image" href="/egypt-background-900.webp" '
            'media="(max-width: 700px)" fetchpriority="high">'
        )
    elif p.get("img"):
        preloads = f'\n  <link rel="preload" as="image" href="{p["img"]}" fetchpriority="high">'

    return f"""<!DOCTYPE html>
<html lang="{html_lang}"{dir_attr}>

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#090909">

  <title>{p["title"]}</title>

  <meta name="description" content="{p["desc"]}">
  <meta name="author" content="Mostafa Hassan">
  <meta name="robots" content="index, follow">

  <link rel="canonical" href="{canonical(lang, en_path)}">
{alternates(en_path)}

  <!-- Icons -->
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23D4AF63' stroke-width='1.55' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 6.6C8.4 3.1 15.6 3.1 20 6.1'/%3E%3Cpath d='M2.7 11.7C7.3 7.8 16.7 7.8 21.3 11.3'/%3E%3Cpath d='M2.7 11.7c4.6 3.8 14 3.7 18.6-.4'/%3E%3Ccircle cx='12' cy='11.5' r='2.5' fill='%23D4AF63' stroke='none'/%3E%3Cpath d='M8.9 15.2C7.7 16.6 6.7 18.1 6.2 19.5c.9.35 1.9.1 2.5-.6'/%3E%3Cpath d='M12.4 14.7V21.2'/%3E%3C/svg%3E">
  <link rel="icon" href="/favicon.ico" sizes="32x32">
  <link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">

  <!-- Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="preload" as="style" href="{font_url}" onload="this.onload=null;this.rel='stylesheet'">
  <noscript><link rel="stylesheet" href="{font_url}"></noscript>

  <link rel="stylesheet" href="/styles.css">{extra}

  <!-- Facebook, WhatsApp and X link previews -->
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Egypt By Mosta">
  <meta property="og:locale" content="{entry["locale"]}">
{og_alts}
  <meta property="og:title" content="{p["og_title"]}">
  <meta property="og:description" content="{p["og_desc"]}">
  <meta property="og:url" content="{canonical(lang, en_path)}">
  <meta property="og:image" content="{SITE}/social-preview.jpg">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Egypt By Mosta, Discover Egypt Differently">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{p["og_title"]}">
  <meta name="twitter:description" content="{p["og_desc"]}">
  <meta name="twitter:image" content="{SITE}/social-preview.jpg">
  <meta name="twitter:image:alt" content="Egypt By Mosta, Discover Egypt Differently">{preloads}
</head>

<body>
  <div class="page-bg{body_class}" aria-hidden="true"></div>

{header(lang, data, en_path)}

{main(lang, data, page_key, en_path)}

{footer(lang, data, en_path)}

  <a class="floating-whatsapp"
     href="https://wa.me/201004280294"
     target="_blank"
     rel="noopener noreferrer"
     aria-label="{data["ui"]["whatsapp_aria"]}">
    {WHATSAPP_SVG}
  </a>

  <script src="/app.js"></script>

  <script>
    document.getElementById("year").textContent = new Date().getFullYear();
  </script>

</body>
</html>
"""


def header(lang, data, en_path):
    ui = data["ui"]
    # A translated menu only offers pages that exist in that language: switching
    # language must not drop the visitor back into English.
    nav = "\n".join(
        f'  <a href="{localized_href(lang, en)}">{ui["nav"][key]}</a>'
        for key, en, _ in NAV if has_page(lang, en)
    )
    nav += (
        f'\n  <a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">'
        f'{ui["nav"]["plan"]}</a>'
    )
    socials = "\n".join(
        f'  <a href="{url}" target="_blank" rel="noopener noreferrer" aria-label="{name.capitalize()}">\n'
        f'    {svg}\n  </a>' for name, url, svg in SOCIALS
    )
    return f"""<header class="header">
  <a class="logo" href="{localized_href(lang, "/")}">
  <span class="brand-eye">𓂀</span> <bdi>EGYPT <span>BY MOSTA</span></bdi>
</a>

  <nav>
{nav}
  </nav>

  <div class="header-social">
{socials}
  </div>

  {lang_menu(lang, en_path)}
</header>"""


TRIP_LABELS = {
    "arrive": "Arrive", "leave": "Leave", "people": "People",
    "budget": "Budget per person", "under": "Under $500", "notsure": "Not sure yet",
    "see": "What you want to see", "hist": "History and monuments", "nile": "Nile cruise",
    "red": "Red Sea and beaches", "desert": "Desert", "food": "Food",
    "culture": "Culture and markets", "send": "Send it on WhatsApp",
}


def trip_form(ui):
    """The compact trip request form. The values stay English because they go
    into a WhatsApp message to Mosta; only the labels are translated."""
    t = ui.get("trip", {})
    label = {key: t.get(TRIP_LABELS[key], TRIP_LABELS[key]) for key in TRIP_LABELS}
    return f"""
      <form id="trip-form" class="trip-form trip-form-compact" novalidate>
        <div class="trip-row">
          <label for="trip-from">{label["arrive"]}
            <input type="date" id="trip-from" name="trip-from">
          </label>
          <label for="trip-to">{label["leave"]}
            <input type="date" id="trip-to" name="trip-to">
          </label>
        </div>
        <div class="trip-row">
          <label for="trip-people">{label["people"]}
            <input type="number" id="trip-people" name="trip-people" min="1" max="30" step="1" value="2" inputmode="numeric">
          </label>
          <label for="trip-budget">{label["budget"]}
            <select id="trip-budget" name="trip-budget">
              <option value="Under $500 per person">{label["under"]}</option>
              <option value="$500-1,000 per person" selected>$500-1,000</option>
              <option value="$1,000-2,000 per person">$1,000-2,000</option>
              <option value="$2,000+ per person">$2,000+</option>
              <option value="Not sure yet">{label["notsure"]}</option>
            </select>
          </label>
        </div>
        <fieldset class="trip-interests">
          <legend>{label["see"]}</legend>
          <label><input type="checkbox" name="trip-interest" value="History and monuments"> {label["hist"]}</label>
          <label><input type="checkbox" name="trip-interest" value="Nile cruise"> {label["nile"]}</label>
          <label><input type="checkbox" name="trip-interest" value="Red Sea and beaches"> {label["red"]}</label>
          <label><input type="checkbox" name="trip-interest" value="Desert"> {label["desert"]}</label>
          <label><input type="checkbox" name="trip-interest" value="Food"> {label["food"]}</label>
          <label><input type="checkbox" name="trip-interest" value="Culture and markets"> {label["culture"]}</label>
        </fieldset>
        <button type="submit" class="gold-button">{label["send"]}</button>
      </form>
      <p id="trip-status" class="form-status" role="status" aria-live="polite"></p>
"""


def cta_panel(data):
    ui = data["ui"]
    return f"""    <section class="section">
      <div class="cta-panel">
        <h2>{ui["cta"]["h2"]}</h2>
        <p>{ui["cta"]["p"]}</p>
        <div class="cta-actions">
          <a class="gold-button" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">{ui["cta"]["whatsapp"]}</a>
          <a class="cta-follow" href="{INSTAGRAM}" target="_blank" rel="noopener noreferrer">{ui["cta"]["instagram"]}</a>
        </div>{trip_form(ui)}
      </div>
    </section>"""


def main(lang, data, page_key, en_path):
    if page_key == "home":
        body = home_main(lang, data)
    elif page_key == "destinations":
        body = destinations_main(lang, data)
    else:
        body = destination_main(lang, data, page_key)
    return f"  <main>\n{body}\n\n{cta_panel(data)}\n  </main>"


def story_card(lang, c, target):
    """A story card is a link when its page exists in this language, and a
    plain card with no hover lift when it does not, so it never looks clickable
    and does nothing."""
    inner = f"""      <div class="fallback-story-image">
        <img src="{c["img"]}"
             alt="{c["alt"]}" width="{c["w"]}" height="{c["h"]}" loading="lazy" decoding="async">
      </div>
      <p class="eyebrow">{c["eyebrow"]}</p>
      <h3>{c["title"]}</h3>
      <p>{c["text"]}</p>"""
    if has_page(lang, target):
        return f'    <a class="fallback-story" href="{localized_href(lang, target)}">\n{inner}\n    </a>'
    return f'    <div class="fallback-story is-static">\n{inner}\n    </div>'


def home_main(lang, data):
    p = data["pages"]["home"]
    hero, about, pillars = p["hero"], p["about"], p["pillars"]
    stories, start, insta = p["stories"], p["start"], p["instagram"]
    latest = p.get("latest", {"eyebrow": "LATEST STORIES", "h2": "Newest from the <span>blog</span>", "intro": "The newest pieces about Egypt, most recent first."})

    pillar_cards = "\n".join(
        f"""    <a class="pillar-card" href="{localized_href(lang, href)}">
      <img class="pillar-image" src="{c["img"]}" alt="{c["alt"]}" width="{c["w"]}" height="{c["h"]}" loading="lazy" decoding="async">
      <div class="pillar-content">
        <h3>{c["title"]}</h3>
        <p>{c["text"]}</p>
      </div>
    </a>""" for c, href in zip(pillars["cards"], ["/travel", "/culture", "/hidden-gems", "/podcast"])
    )

    all_stories = ""
    if has_page(lang, "/blog"):
        all_stories = (
            '    <div class="stories-more"><a class="gold-button" '
            f'href="{localized_href(lang, "/blog")}">{data["ui"].get("all_stories", "All stories")}</a></div>'
        )

    story_cards = "\n".join(
        story_card(lang, c, target)
        for c, target in zip(stories["cards"], ["/blog/esna-temple", "/blog/khan-el-khalili", "/blog/al-azhar-park"])
    )

    blog_cards = "\n".join(
        f"""    <a class="blog-card" href="{localized_href(lang, c["href"])}">
      <img src="{c["img"]}" alt="{c["alt"]}" width="600" height="340" loading="lazy" decoding="async">
      <div class="blog-card-body">
        <p class="post-meta">{c["meta"]}</p>
        <h3>{c["title"]}</h3>
        <p>{c["text"]}</p>
        <span class="blog-more">{data["ui"]["read_more"]}</span>
      </div>
    </a>""" for c in start["cards"]
    )

    ig_posts = json.loads((pathlib.Path(__file__).resolve().parent / "ig_posts.json").read_text(encoding="utf-8"))
    instagram_cards = "\n".join(
        f"""    <a class="instagram-card" href="{c['link']}" target="_blank" rel="noopener noreferrer">
      <img src="{c['src']}" alt="" width="{c['w']}" height="{c['h']}" loading="lazy" decoding="async">
      {c["badge"]}<span class="instagram-caption">{c['cap']}</span>
    </a>""" for c in ig_posts
    )

    return f"""    <section class="hero hero-photo">
      <div class="hero-content">

        <p class="eyebrow">{hero["eyebrow"]}</p>

        <h1>
          {hero["h1_pre"]}<br>
          <span>{hero["h1_span"]}</span>
        </h1>

        <p class="intro">
          {hero["intro"]}
        </p>

        <a class="gold-button" href="#stories">{hero["button"]}</a>

      </div>
    </section>

    <section class="about section" id="about">
      <p class="eyebrow">{about["eyebrow"]}</p>

      <div class="profile-photo">
        <img src="/mosta-profile.webp" alt="Mostafa Hassan" width="600" height="605" decoding="async">
      </div>

      <h2>{about["h2"]}</h2>

      <p class="about-role">
        {about["role"]}
      </p>

      <p>
        {about["p1"]}
      </p>

      <p>
        {about["p2"]}
      </p>

      <div class="social-links">
{chr(10).join(f'  <a href="{url}" target="_blank" rel="noopener noreferrer">{name.capitalize()}</a>' for name, url, _ in SOCIALS)}
</div>

      <a class="gold-button" href="{WHATSAPP}" target="_blank" rel="noopener">
        {about["button"]}
      </a>
    </section>

    <section class="content-pillars section" id="discover">
      <p class="eyebrow">{pillars["eyebrow"]}</p>
      <h2>{pillars["h2"]}</h2>
      <p class="pillars-intro">
        {pillars["intro"]}
      </p>

      <div class="pillars-grid">

{pillar_cards}

      </div>
    </section>

    <section class="section stories" id="stories">
      <p class="eyebrow">{stories["eyebrow"]}</p>
      <h2>{stories["h2"]}</h2>

      <div id="photos" class="photo-grid">

{story_cards}\n{all_stories}

      </div>

      <p id="feed-status" class="feed-status"></p>

<a class="gold-button"
   href="{INSTAGRAM}/"
   target="_blank"
   rel="noopener noreferrer">
   {p["instagram_button"]}
</a>
    </section>

    <section class="section start-here">
      <p class="eyebrow">{start["eyebrow"]}</p>
      <h2>{start["h2"]}</h2>
      <div class="blog-grid">
{blog_cards}
      </div>
      <p class="start-here-line">{start["line"].replace('href="/contact"', f'href="{contact_href(lang)}"')}</p>
    </section>

    <section class="section latest-stories" id="latest">
      <p class="eyebrow">{latest["eyebrow"]}</p>
      <h2>{latest["h2"]}</h2>
      <p class="section-intro">{latest["intro"]}</p>
      <div class="blog-grid">
{latest_cards(lang)}
      </div>
    </section>

    <section class="section instagram-feed" id="instagram">
      <p class="eyebrow">{insta["eyebrow"]}</p>
      <h2>{insta["h2"]}</h2>

      <p class="instagram-intro">
        {insta["intro"]}
      </p>

      <div id="instagram-grid" class="instagram-grid">

{instagram_cards}

      </div>

      <p id="instagram-status" class="instagram-status"></p>

      <a class="gold-button" href="{INSTAGRAM}/" target="_blank" rel="noopener noreferrer">
        {insta["button"]}
      </a>
    </section>"""


LATEST_POSTS = [
    ("how-egypt-eats", "How Egypt eats: the street, the Friday lunch and the regions",
     "What the street sells at seven in the morning and at midnight, the Friday table at home, and the food of each region.",
     "1 January 2027 · 7 min read", "/images/ig"),
    ("what-a-trip-costs", "What a trip to Egypt costs, and when to come",
     "Hotels, transport, guides, tickets and three weekly budgets, and the months that move them.",
     "30 December 2026 · 7 min read", ""),
    ("valley-of-the-whales", "The Valley of the Whales: forty million years in the sand",
     "Fossil whales with hind legs in the desert west of Fayoum, and how to walk the trail.",
     "29 December 2026 · 5 min read", ""),
]


def latest_cards(lang):
    """The three newest posts, in the reader's language, straight from the blog index."""
    import json as _json
    import pathlib as _path
    blog = _json.loads((_path.Path(__file__).resolve().parent / "stage2" / lang / "blog.json").read_text(encoding="utf-8"))
    out = []
    for slug, en_title, en_desc, en_meta, _ in LATEST_POSTS:
        title = blog.get(en_title, en_title)
        desc = blog.get(en_desc, en_desc)
        meta = blog.get(en_meta, en_meta)
        out.append(f"""    <a class="blog-card" href="{localized_href(lang, "/blog/" + slug)}">
      <div class="blog-card-body">
        <p class="post-meta">{meta}</p>
        <h3>{title}</h3>
        <p>{desc}</p>
        <span class="blog-more">{data_read_more(lang)}</span>
      </div>
    </a>""")
    return "\n".join(out)


def data_read_more(lang):
    return {"ar": "اقرأ المقال", "es": "Leer el post", "fr": "Lire l'article", "it": "Leggi l'articolo",
            "pt": "Ler o post", "pl": "Czytaj artykuł", "de": "Beitrag lesen", "zh": "阅读文章",
            "ja": "記事を読む", "ru": "Читать запись", "ko": "글 읽기", "nl": "Lees het bericht",
            "he": "קראו את הפוסט"}.get(lang, "Read the post")


def destinations_main(lang, data):
    p = data["pages"]["destinations"]
    cards = "\n".join(
        f"""      <a class="pillar-card" href="{localized_href(lang, c["href"])}">
        <span class="pillar-icon">{c["icon"]}</span>
        <h3>{c["title"]}</h3>
        <p>{c["text"]}</p>
        <span class="place-more">{data["ui"]["explore"]}</span>
      </a>""" for c in p["cards"]
    )
    more = p["more"]
    return f"""    <section class="section">
      <p class="eyebrow">{p["eyebrow"]}</p>
      <h1>{p["h1"]}</h1>

      <p class="intro">
        {p["intro"]}
      </p>
    </section>

    <section class="section">
      <div class="pillars-grid">
{cards}
      </div>
    </section>

    <section class="section">
      <p class="eyebrow">{more["eyebrow"]}</p>
      <h2>{more["h2"]}</h2>

      <p>
        {more["p"]}
      </p>

      <a class="gold-button" href="{contact_href(lang)}">{more["button"]}</a>
    </section>"""


# Each card on a destination page opens the article that covers that place.
DEST_CARD_HREF = {
    "cairo": ["/blog/seven-days-in-egypt", "/blog/seven-days-in-egypt",
              "/blog/khan-el-khalili", "/blog/al-azhar-park"],
    "luxor": ["/blog/luxor-in-two-days"] * 4,
    "aswan": ["/blog/aswan-and-abu-simbel", "/blog/nubian-villages",
              "/blog/aswan-and-abu-simbel", "/blog/aswan-and-abu-simbel"],
    "red-sea": ["/blog/red-sea-without-diving"] * 4,
    "siwa": ["/blog/siwa-place-by-place"] * 4,
}


def destination_main(lang, data, key):
    p = data["pages"][key]
    hrefs = DEST_CARD_HREF.get(key, [])
    blocks = []
    for i, c in enumerate(p["cards"]):
        inner = f"""        <span class="pillar-icon">{c["icon"]}</span>
        <h3>{c["title"]}</h3>
        <p>{c["text"]}</p>"""
        if i < len(hrefs):
            blocks.append(
                f"""      <a class="pillar-card" href="{localized_href(lang, hrefs[i])}">
{inner}
      </a>"""
            )
        else:
            blocks.append(
                f"""      <article class="pillar-card">
{inner}
      </article>"""
            )
    cards = "\n".join(blocks)
    photo = ""
    if p.get("img"):
        photo = f"""
    <div class="place-photo">
      <img fetchpriority="high" src="{p["img"]}" alt="{p["alt"]}" width="{p["w"]}" height="{p["h"]}" decoding="async">
    </div>
"""
    return f"""    <section class="section">
      <p class="eyebrow">{p["eyebrow"]}</p>
      <h1>{p["h1"]}</h1>

      <p class="intro">
    {p["intro"]}
      </p>
{photo}
    </section>

    <section class="section">
      <p class="eyebrow">{p["what_eyebrow"]}</p>
      <h2>{p["what_h2"]}</h2>

      <div class="pillars-grid">
{cards}
      </div>
    </section>

    <section class="section">
      <p class="eyebrow">{p["suits_eyebrow"]}</p>
      <h2>{p["suits_h2"]}</h2>

      <p>
    {p["suits_p"]}
      </p>

      <p class="place-good">{p["tags"]}</p>
    </section>

    <section class="section">
      <p class="eyebrow">{p["plan_eyebrow"]}</p>
      <h2>{p["plan_h2"]}</h2>

      <p>
        {p["plan_p"]}
      </p>

      <a class="gold-button" href="{contact_href(lang)}">{p["plan_button"]}</a>
      <p class="place-back"><a href="{localized_href(lang, "/destinations")}">{p["back"]}</a></p>
    </section>"""


def footer_links(lang, ui):
    items = [
        ("/blog", ui["footer"]["blog"]),
        ("/work-with-me", ui["footer"]["work"]),
        ("/faq", ui["footer"]["faq"]),
        ("/privacy", ui["footer"].get("privacy", "Privacy")),
    ]
    return "\n".join(
        f'        <a href="{localized_href(lang, en)}">{label}</a>'
        for en, label in items if has_page(lang, en)
    )


def footer(lang, data, en_path):
    ui = data["ui"]
    socials = "\n".join(
        f"""      <a href="{url}" target="_blank" rel="noopener noreferrer" aria-label="{name.capitalize()}">
        {svg}
      </a>""" for name, url, svg in SOCIALS
    )
    return f"""  <footer>
    <p>{ui["footer"]["line"]}</p>

    <div class="footer-social">
{socials}
    </div>

    <p>{ui["footer"]["egypt"]}</p>
      <div class="footer-brand">
      <a class="logo footer-logo" href="{localized_href(lang, "/")}"><span class="brand-eye"></span> <bdi>EGYPT <span>BY MOSTA</span></bdi></a>
      <nav class="footer-links" aria-label="{ui["menu_label"]}">
{footer_links(lang, ui)}
      </nav>
      {lang_menu(lang, en_path, "lang-menu footer-lang")}
    </div>

  </footer>"""


ALL_DATA = {code: load(code) for code in TRANSLATED}


def main_build():
    written = 0
    for code, data in ALL_DATA.items():
        for key, en_path, out in PAGES:
            body_class = "" if key == "home" else " page-bg-deep"
            html = head(code, data, key, en_path, body_class)
            target = ROOT / code / out
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(html, encoding="utf-8")
            written += 1
            print(f"wrote {target.relative_to(ROOT)} ({len(html)} bytes)")
    print(f"{written} pages")


if __name__ == "__main__":
    main_build()
