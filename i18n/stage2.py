#!/usr/bin/env python3
"""
Stage two: the blog, the posts and the remaining pages, in every language.

The English pages are hand-written HTML with the design already in them, so
this does not rebuild their markup. It walks each English page, pulls out the
text a reader actually sees (text nodes, alt text, labels, the head metadata)
and swaps in the translation for the same string from

    i18n/stage2/<lang>/<page>.json      {"English string": "translated string"}

Everything else - classes, sections, images, links, script tags - stays byte
for byte as it is on the English page, so the design cannot drift.

    python3 i18n/stage2.py extract        # refresh i18n/stage2/source/*.json
    python3 i18n/stage2.py build          # write every localized page
    python3 i18n/stage2.py build --check  # build and verify an identity build
"""

import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import build  # noqa: E402

ROOT = build.ROOT
STAGE2 = HERE / "stage2"

POSTS = [
    "how-egypt-eats",
    "what-a-trip-costs",
    "valley-of-the-whales",
    "saqqara-and-dahshur",
    "fayoum",
    "islamic-cairo",
    "alexandria-underneath",
    "old-cairo",
    "new-alamein",
    "beaches-of-egypt",
    "white-desert",
    "nubian-villages",
    "siwa-place-by-place",
    "seven-days-in-egypt",
    "when-to-come-to-egypt",
    "what-to-eat-in-egypt",
    "beyond-the-pyramids",
    "first-timer-mistakes-in-egypt",
    "luxor-in-two-days",
    "aswan-and-abu-simbel",
    "red-sea-without-diving",
    "siwa-and-the-western-desert",
    "alexandria-the-city-most-visitors-skip",
    "what-a-nile-cruise-is-actually-like",
    "taking-photos-in-egypt",
    "khan-el-khalili",
    "esna-temple",
    "al-azhar-park",
]

# key, English file, URL path
PAGES = [
    ("about", "about.html", "/about"),
    ("gallery", "gallery.html", "/gallery"),
    ("work", "work-with-me.html", "/work-with-me"),
    ("faq", "faq.html", "/faq"),
    ("contact", "contact.html", "/contact"),
    ("culture", "culture.html", "/culture"),
    ("hidden-gems", "hidden-gems.html", "/hidden-gems"),
    ("travel", "travel.html", "/travel"),
    ("podcast", "podcast.html", "/podcast"),
    ("blog", "blog/index.html", "/blog"),
    ("privacy", "privacy.html", "/privacy"),
] + [(f"post-{slug}", f"blog/{slug}.html", f"/blog/{slug}") for slug in POSTS]

SKIP_BLOCKS = re.compile(r"<(script|style)\b.*?</\1>|<details class=\"lang-menu[^\"]*\">.*?</details>", re.S | re.I)
TEXT_NODE = re.compile(r">([^<>]+)<")
ATTRS = ("alt", "aria-label", "placeholder", "title")
ATTR_RE = re.compile(r'\b(' + "|".join(ATTRS) + r')="([^"]*)"')


def visible(s):
    return any(ch.isalpha() for ch in s)


def extract(html_text):
    """Every distinct string a reader sees, in document order."""
    body = SKIP_BLOCKS.sub("", html_text)
    seen, out = set(), []

    def add(s):
        s = s.strip()
        if s and visible(s) and s not in seen:
            seen.add(s)
            out.append(s)

    for m in TEXT_NODE.finditer(body):
        add(html.unescape(m.group(1)))
    for m in ATTR_RE.finditer(body):
        add(html.unescape(m.group(2)))
    # head strings the page shows in a browser tab or a link preview
    for pat in (
        r"<title>(.*?)</title>",
        r'<meta name="description" content="([^"]*)"',
        r'<meta property="og:title" content="([^"]*)"',
        r'<meta property="og:description" content="([^"]*)"',
    ):
        for m in re.finditer(pat, body, re.S):
            add(html.unescape(m.group(1)))
    return out


def head_for(lang, en_html, url_path, tr):
    """Localized head: lang, dir, fonts, canonical, hreflang, title and previews."""
    entry = build.BY_DIR[lang]
    out = en_html

    out = re.sub(r'<html lang="[^"]*"( dir="[^"]*")?>',
                 f'<html lang="{entry["lang"]}"' + (' dir="rtl">' if entry["dir_attr"] == "rtl" else ">"),
                 out, count=1)
    out = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{build.canonical(lang, url_path)}">', out, count=1)
    out = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{build.canonical(lang, url_path)}">', out, count=1)
    out = re.sub(r'<meta property="og:locale" content="[^"]*">', f'<meta property="og:locale" content="{entry["locale"]}">', out, count=1)
    out = re.sub(r'<meta property="og:site_name" content="[^"]*">', '<meta property="og:site_name" content="Egypt By Mosta">', out, count=1)

    # hreflang block, right under the canonical link
    out = re.sub(r'\n[ \t]*<link rel="alternate" hreflang="[^"]+"[^>]*>', "", out)
    canon = re.search(r'<link rel="canonical" href="[^"]*">', out)
    out = out.replace(canon.group(0), canon.group(0) + "\n" + build.alternates(url_path), 1)

    # fonts and the language-only stylesheets
    fonts = {"ar": build.FONTS_ARABIC, "zh": build.FONTS_ZH, "ja": build.FONTS_JA,
             "ru": build.FONTS_RU, "ko": build.FONTS_KO, "he": build.FONTS_HE}.get(lang, build.FONTS_LATIN)
    out = re.sub(r'fonts\.googleapis\.com/css2\?[^"\']*',
                 "fonts.googleapis.com/css2?" + fonts + "&display=swap", out)
    for css in {"ar": ["/ar.css"], "he": ["/ar.css", "/he.css"],
                "zh": ["/cjk.css"], "ja": ["/cjk.css"], "ko": ["/cjk.css"],
                "ru": ["/ru.css"]}.get(lang, []):
        if css not in out:
            out = out.replace('<link rel="stylesheet" href="/styles.css">',
                              f'<link rel="stylesheet" href="/styles.css">\n  <link rel="stylesheet" href="{css}">', 1)
    if lang == "ru" and "/ru.css" not in out:
        out = out.replace('<link rel="stylesheet" href="/styles.css">',
                          '<link rel="stylesheet" href="/styles.css">\n  <link rel="stylesheet" href="/ru.css">', 1)
    if lang in ("zh", "ja") and "/cjk.css" not in out:
        out = out.replace('<link rel="stylesheet" href="/styles.css">',
                          '<link rel="stylesheet" href="/styles.css">\n  <link rel="stylesheet" href="/cjk.css">', 1)

    # absolute asset links so the deeper directories still resolve
    out = out.replace('href="styles.css"', 'href="/styles.css"')
    return out


def apply(lang, en_html, url_path, tr):
    """Swap the translatable strings, leave every tag exactly where it was."""
    out = head_for(lang, en_html, url_path, tr) if lang else en_html

    # text nodes
    def text_sub(m):
        raw = m.group(1)
        s = raw.strip()
        if not s or not visible(s):
            return m.group(0)
        key = html.unescape(s)
        if key not in tr:
            return m.group(0)
        lead = raw[: len(raw) - len(raw.lstrip())]
        tail = raw[len(raw.rstrip()):]
        return ">" + lead + html.escape(tr[key], quote=False) + tail + "<"

    # Script and style bodies are not prose: park them, substitute, put them back.
    parked = []

    def stash(m):
        parked.append(m.group(0))
        return f"\x00{len(parked) - 1}\x00"

    out = SKIP_BLOCKS.sub(stash, out)
    out = TEXT_NODE.sub(text_sub, out)

    def attr_sub(m):
        name, val = m.group(1), html.unescape(m.group(2))
        if val not in tr:
            return m.group(0)
        return f'{name}="{html.escape(tr[val])}"'

    out = ATTR_RE.sub(attr_sub, out)
    out = re.sub(r"\x00(\d+)\x00", lambda m: parked[int(m.group(1))], out)

    if lang:
        # menu first: it drops the links this language has no page for, then
        # the links that stay get pointed at their translated copy.
        out = drop_untranslated(lang, out, tr)
        out = localize_body_links(lang, out)
        out = with_menu(lang, out, url_path)

    for pat, wrap in (
        (r"<title>(.*?)</title>", "<title>{}</title>"),
        (r'<meta name="description" content="([^"]*)"', '<meta name="description" content="{}"'),
        (r'<meta property="og:title" content="([^"]*)"', '<meta property="og:title" content="{}"'),
        (r'<meta property="og:description" content="([^"]*)"', '<meta property="og:description" content="{}"'),
        (r'<meta name="twitter:title" content="([^"]*)"', '<meta name="twitter:title" content="{}"'),
        (r'<meta name="twitter:description" content="([^"]*)"', '<meta name="twitter:description" content="{}"'),
    ):
        m = re.search(pat, out, re.S)
        if not m:
            continue
        key = html.unescape(m.group(1))
        if key in tr:
            out = out.replace(m.group(0), wrap.format(html.escape(tr[key])), 1)
    return out


def out_path(lang, url_path):
    """Where a localized copy of this page goes."""
    rel = url_path.strip("/")
    if url_path == "/blog":
        rel = "blog/index"
    return ROOT / lang / (rel + ".html")


def load_dict(lang, key):
    """Chrome strings first, then this page's own strings on top."""
    out = {}
    for name in ("common", key):
        path = STAGE2 / lang / f"{name}.json"
        if path.exists():
            out.update(json.loads(path.read_text(encoding="utf-8")))
    return out


FOOTER_NAV = re.compile(r'(<nav class="footer-links"[^>]*>.*?</nav>)', re.S)


HEADER_BLOCK = re.compile(r"<header\b.*?</header>", re.S)
FOOTER_LINKS = re.compile(r'<nav class="footer-links"[^>]*>.*?</nav>', re.S)
SITE_LINK = re.compile(r'\s*<a\b[^>]*href="(/[^"]*)"[^>]*>.*?</a>', re.S)


BODY_HREF = re.compile(r'href="(/[^"]*)"')


def body_href(lang, path):
    """Where a body link should point on a translated page.

    A link to a page this language has goes to the translated copy. A link to
    a page it does not have stays as it is, so the reader still reaches it."""
    base = path.split("#")[0].split("?")[0]
    if not base.startswith("/") or base.startswith(f"/{lang}/"):
        return path
    if base == "/":
        return f"/{lang}/"
    rel = base.strip("/")
    if base in build.BUILT:
        return build.localized_href(lang, base)
    if (ROOT / lang / (rel + ".html")).exists():
        return f"/{lang}/{rel}"
    if (ROOT / lang / rel / "index.html").exists():
        return f"/{lang}/{rel}/"
    return path


def localize_body_links(lang, out):
    def repl(m):
        return f'href="{body_href(lang, m.group(1))}"'
    return BODY_HREF.sub(repl, out)


NEEDS_TRANSLATION = re.compile(r'\n?[ \t]*<section[^>]*data-en="([^"]*)"[^>]*>.*?</section>', re.S)


def drop_untranslated(lang, out, tr):
    """A translated page must not send the reader to an English page from its
    own menu: an item appears only once that page exists in this language."""
    if lang == "":
        return out

    def clean(block):
        def repl(m):
            anchor, path = m.group(0), m.group(1)
            if not build.has_page(lang, path):
                return ""
            return anchor.replace(f'href="{path}"', f'href="{build.localized_href(lang, path)}"', 1)
        return SITE_LINK.sub(repl, block)

    out = HEADER_BLOCK.sub(lambda m: clean(m.group(0)), out, count=1)
    out = FOOTER_LINKS.sub(lambda m: clean(m.group(0)), out, count=1)

    # A section that is not translated yet is left out, not shown in English.
    def keep(m):
        return m.group(0) if m.group(1) in tr else ""

    return NEEDS_TRANSLATION.sub(keep, out)


MENU_BLOCK = re.compile(r'[ \t]*<details class="lang-menu[^"]*">.*?</details>\n?', re.S)


def with_menu(lang, out, url_path):
    """One switcher in the header, one in the footer, same page in both.

    The English page already carries an English switcher; it is removed first
    so the copy shows this language as the current one, not English."""
    out = MENU_BLOCK.sub("", out)
    out = out.replace("</header>", "  " + build.lang_menu(lang, url_path) + "\n</header>", 1)
    m = FOOTER_NAV.search(out)
    if m:
        out = out.replace(m.group(1), m.group(1) + "\n      " + build.lang_menu(lang, url_path, "lang-menu footer-lang"), 1)
    return out


def cmd_extract():
    (STAGE2 / "source").mkdir(parents=True, exist_ok=True)
    total = 0
    for key, rel, url in PAGES:
        strings = extract((ROOT / rel).read_text(encoding="utf-8"))
        (STAGE2 / "source" / f"{key}.json").write_text(
            json.dumps(strings, ensure_ascii=False, indent=1), encoding="utf-8")
        total += len(strings)
        print(f"{key}: {len(strings)} strings")
    print(f"{total} strings across {len(PAGES)} pages")


def cmd_patch_en():
    """English keeps its markup; it only gains the switcher and the alternates."""
    for key, rel, url in PAGES:
        path = ROOT / rel
        src = path.read_text(encoding="utf-8")
        out = head_for("", src, url, {}) if 'hreflang="en"' not in src else src
        out = with_menu("", out, url)
        if out != src:
            path.write_text(out, encoding="utf-8")
            print(f"{rel}: patched")
        else:
            print(f"{rel}: already done")


def cmd_build(check=False):
    if check:
        # identity build: no language, no dictionary -> must equal the source file
        bad = 0
        for key, rel, url in PAGES:
            src = (ROOT / rel).read_text(encoding="utf-8")
            out = apply("", src, url, {})
            if out != src:
                bad += 1
                print(f"IDENTITY FAIL {rel}")
        print("identity build clean" if not bad else f"{bad} pages differ")
        return

    written = 0
    for lang in build.TRANSLATED:
        for key, rel, url in PAGES:
            # a page is built only once its own strings are translated
            if not (STAGE2 / lang / f"{key}.json").exists():
                continue
            tr = load_dict(lang, key)
            src = (ROOT / rel).read_text(encoding="utf-8")
            dest = out_path(lang, url)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(apply(lang, src, url, tr), encoding="utf-8")
            written += 1
    print(f"{written} localized pages written")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "build"
    if cmd == "extract":
        cmd_extract()
    elif cmd == "patch-en":
        cmd_patch_en()
    elif cmd == "build":
        cmd_build("--check" in sys.argv)
    else:
        raise SystemExit(f"unknown command {cmd}")
