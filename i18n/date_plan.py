"""The blog date plan.

Every post gets its own day, nothing dated after 1 January 2027, and the dates
interleave with the older posts without collisions. `old` is what the files
carry today; `new` is what they should carry.
"""

# slug: (english title, old date, new date)
POSTS = {
    "how-egypt-eats": ("How Egypt eats: the street, the Friday lunch and the regions", (1, 1, 2027), (1, 1, 2027)),
    "what-a-trip-costs": ("What a trip to Egypt costs, and when to come", (1, 1, 2027), (30, 12, 2026)),
    "valley-of-the-whales": ("The Valley of the Whales: forty million years in the sand", (1, 1, 2027), (29, 12, 2026)),
    "islamic-cairo": ("Islamic Cairo: Muizz street, the mosques and the bazaar", (1, 1, 2027), (28, 12, 2026)),
    "saqqara-and-dahshur": ("Saqqara and Dahshur: the pyramids before Giza", (1, 1, 2027), (26, 12, 2026)),
    "fayoum": ("Fayoum: the lake, the pottery and the desert behind it", (1, 1, 2027), (24, 12, 2026)),
    "white-desert": ("The White Desert: a night among the chalk", (1, 1, 2027), (23, 12, 2026)),
    "alexandria-underneath": ("Alexandria underneath: the Roman city, the catacombs and the library", (1, 1, 2027), (21, 12, 2026)),
    "old-cairo": ("Old Cairo: the Roman walls, the churches and Ben Ezra", (1, 1, 2027), (20, 12, 2026)),
    "new-alamein": ("New Alamein: a city built on the North Coast", (1, 1, 2027), (19, 12, 2026)),
    "beaches-of-egypt": ("The beaches of Egypt: the North Coast, the Red Sea and Sinai", (1, 1, 2027), (17, 12, 2026)),
    "al-azhar-park": ("Al-Azhar Park: the view of Cairo nobody expects", (8, 1, 2027), (16, 12, 2026)),
    "esna-temple": ("Esna: the temple below the street", (6, 1, 2027), (15, 12, 2026)),
    "khan-el-khalili": ("Khan El Khalili: how to walk the old bazaar", (4, 1, 2027), (13, 12, 2026)),
    "nubian-villages": ("The Nubian villages near Aswan: colour, water and a language of their own", (1, 1, 2027), (12, 12, 2026)),
    "siwa-place-by-place": ("Siwa, place by place: Shali, the salt lakes, the sand sea and the groves", (1, 1, 2027), (11, 12, 2026)),
}

MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July",
           "August", "September", "October", "November", "December"],
    "ar": ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو",
           "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"],
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
           "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
    "fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
           "août", "septembre", "octobre", "novembre", "décembre"],
    "it": ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio",
           "agosto", "settembre", "ottobre", "novembre", "dicembre"],
    "pt": ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
           "agosto", "setembro", "outubro", "novembro", "dezembro"],
    "pl": ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca",
           "sierpnia", "września", "października", "listopada", "grudnia"],
    "de": ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli",
           "August", "September", "Oktober", "November", "Dezember"],
    "ru": ["января", "февраля", "марта", "апреля", "мая", "июня", "июля",
           "августа", "сентября", "октября", "ноября", "декабря"],
    "nl": ["januari", "februari", "maart", "april", "mei", "juni", "juli",
           "augustus", "september", "oktober", "november", "december"],
    "he": ["בינואר", "בפברואר", "במרץ", "באפריל", "במאי", "ביוני", "ביולי",
           "באוגוסט", "בספטמבר", "באוקטובר", "בנובמבר", "בדצמבר"],
    "zh": [], "ja": [], "ko": [],
}


def fmt(lang, day, month, year):
    """The date as that language writes it in the site's pages."""
    if lang in ("zh", "ja"):
        return f"{year}年{month}月{day}日"
    if lang == "ko":
        return f"{year}년 {month}월 {day}일"
    name = MONTHS[lang][month - 1]
    if lang == "es":
        return f"{day} de {name} de {year}"
    if lang == "pt":
        return f"{day} de {name} de {year}"
    if lang == "de":
        return f"{day}. {name} {year}"
    if lang == "fr":
        return f"{'1er' if day == 1 else day} {name} {year}"
    if lang == "he":
        return f"{day} {name} {year}"
    return f"{day} {name} {year}"
