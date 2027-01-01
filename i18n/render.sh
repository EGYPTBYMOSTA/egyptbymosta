#!/bin/bash
# One pass of the whole site: stage two first (so the language menus can see
# which stage-two pages exist), then the stage-one trees, then the English
# pages, then the sitemap.
set -e
cd "$(dirname "$0")/.."
python3 i18n/stage2.py build
python3 i18n/build.py >/dev/null
python3 i18n/patch_en.py >/dev/null
python3 i18n/stage2.py patch-en >/dev/null
python3 i18n/stage2.py build >/dev/null
python3 i18n/fix_alternates.py
python3 i18n/sitemap.py

python3 i18n/fix_fonts.py
