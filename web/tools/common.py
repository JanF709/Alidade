"""Společné části vnitřních stránek webu Alidade: hlava dokumentu, hlavička s menu, patička skriptů.
Používají generátory gen_*.py. Nová stránka = přidat do PAGES (pořadí = pořadí v menu)."""
import os, re

PUBLIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")

# (klíč = složka stránky, název CS, název EN) — jen hotové stránky v menu
PAGES = [
    ("why", "Proč Alidade", "Why Alidade"),
    ("features", "Funkce", "Features"),
    ("about", "O projektu", "About"),
    ("hardware", "Hardware", "Hardware"),
    ("download", "Ke stažení", "Download"),
    ("install", "Instalace", "Installation"),
    ("firmware", "Firmware focuseru", "Focuser firmware"),
    ("news", "Novinky", "What's new"),
    ("status", "Stav vývoje", "Development status"),
    ("bugs", "Hlášení chyb", "Bug reports"),
    ("testing", "Testování", "Testing"),
    ("vote", "Hlasování", "Vote"),
    ("support", "Podpora", "Support"),
]
# Menu ve skupinách (Honza 4.12.2026 — celé menu se nevešlo). Skupina = (klíč, název CS, název EN, [klíče stránek]).
# Novou stránku přidat do PAGES i do jedné skupiny (skupina „Vývoj“ je pro Stav vývoje, Hlášení chyb, později Hledáme testery).
# Samostatné položky menu bez skupiny (za skupinami); stránka musí být i v PAGES.
SOLO = ["support"]

GROUPS = [
    ("about", "Alidade", "Alidade", ["why", "features", "about"]),
    ("start", "Začínáme", "Get started", ["hardware", "download", "install", "firmware"]),
    # Vývoj: věci kolem vývoje (Honza 4.12.2026) — později i „Hledáme testery“
    ("dev", "Vývoj", "Development", ["news", "status", "bugs", "testing", "vote"]),
]
# Karty Předchozí / Další na konci stránky: všechny stránky menu v pořadí PAGES (Honza 16.12.2026,
# dřív jen cesta Proč Alidade → Instalace). Registrace a Zpracování údajů v PAGES nejsou, takže je nemají.
JOURNEY = [k for k, _, _ in PAGES]

def vote_a(lang):
    """Odkaz na stránku Hlasování (značka {vote} v textech, doplnit až po nbsp())."""
    return f'<a href="/{lang}/vote/">{"Hlasujte o\u00a0dalších zařízeních" if lang == "cs" else "Vote for more devices"}</a>'

def nbsp(x):
    """Čeština: jednopísmenné předložky a spojky nenechávat na konci řádku."""
    if isinstance(x, str): return re.sub(r'(?<![\w])([vskzouaiVSKZOUAI]) ', '\\1\u00a0', x)
    if isinstance(x, (list, tuple)): return type(x)(nbsp(i) for i in x)
    if isinstance(x, dict): return {k: nbsp(v) for k, v in x.items()}
    return x

SITE = "https://alidade.info"

def social(lang, path, title, desc):
    """Kanonická adresa a náhled pro sdílení (Open Graph, X/Twitter). Obrázek public/img/og.jpg
    1200×630 (zdroj tools/og_image.html, vyfotit headless Chromem přes http server ve public/)."""
    url = f"{SITE}/{lang}/{path}"
    loc = "cs_CZ" if lang == "cs" else "en_US"
    alt = "en_US" if lang == "cs" else "cs_CZ"
    return (f'<link rel="canonical" href="{url}">\n'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="Alidade">'
            f'<meta property="og:locale" content="{loc}"><meta property="og:locale:alternate" content="{alt}">\n'
            f'<meta property="og:url" content="{url}"><meta property="og:title" content="{title}">'
            f'<meta property="og:description" content="{desc}">\n'
            f'<meta property="og:image" content="{SITE}/img/og.jpg"><meta property="og:image:width" content="1200">'
            f'<meta property="og:image:height" content="630"><meta property="og:image:alt" content="Alidade">\n'
            f'<meta name="twitter:card" content="summary_large_image">')

BRAND = {"cs": " – Alidade, software pro astrofotografii", "en": " – Alidade astrophotography software"}

def head(lang, key, title, desc):
    # Titulek s popisem značky pro vyhledávače („Funkce – Alidade“ → „Funkce – Alidade, software pro astrofotografii“; 11.12.2026)
    if title.endswith(" – Alidade"):
        title = title[:-len(" – Alidade")] + BRAND[lang]
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{social(lang, key + "/", title, desc)}
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" hreflang="en" href="{SITE}/en/{key}/"><link rel="alternate" hreflang="cs" href="{SITE}/cs/{key}/"><link rel="alternate" hreflang="x-default" href="{SITE}/en/{key}/">
<link rel="preload" href="/fonts/montserrat-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<link rel="stylesheet" href="/page.css">
</head>
<body>
<div class="sky" id="sky" aria-hidden="true"></div>
'''

def _name(k, lang):
    for kk, cs, en in PAGES:
        if kk == k: return cs if lang == "cs" else en
    return k

CARET = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'

def header(lang, key):
    cur = ' aria-current="page"'
    lbl = "Hlavní menu" if lang == "cs" else "Main menu"
    reg = "Registrace desky" if lang == "cs" else "Register board"
    rcur = cur if key == "register" else ""
    groups = ""
    for gk, gcs, gen, keys in GROUPS:
        gname = gcs if lang == "cs" else gen
        here = key in keys
        links = "".join(f'<a href="/{lang}/{k}/"{cur if k == key else ""}>{_name(k, lang)}</a>' for k in keys)
        groups += (f'<div class="nav-grp{" here" if here else ""}">'
                   f'<button type="button" class="nav-top" aria-expanded="false" aria-controls="grp-{gk}">{gname}{CARET}</button>'
                   f'<div class="nav-drop" id="grp-{gk}"><p class="nav-gname">{gname}</p>{links}</div></div>')
    # Registrace desky: výrazné tlačítko vpravo v hlavičce; pod 1100 px první položka menu (Honza 4.12.2026)
    # Podpora jako samostatná položka bez rozbalování za skupinami (Honza 11.12.2026)
    solo = "".join(f'<a class="nav-solo" href="/{lang}/{k}/"{cur if k == key else ""}>{_name(k, lang)}</a>' for k in SOLO)
    items = f'<a class="nav-reg" href="/{lang}/register/"{rcur}>{reg}</a>' + groups + solo
    cur_en = ' aria-current="page"' if lang == "en" else ''
    cur_cs = ' aria-current="page"' if lang == "cs" else ''
    return f'''<header class="site-head">
  <a class="brand" href="/{lang}/"><img src="/logo-small.svg" alt="" width="36" height="36"><span>ALIDADE</span></a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mainnav"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>Menu</button>
  <nav class="mainnav" id="mainnav" aria-label="{lbl}">{items}</nav>
  <a class="reg-btn" href="/{lang}/register/"{rcur}>{reg}</a>
  <nav class="lang" aria-label="Language"><a href="/en/{key}/"{cur_en}>EN</a><a href="/cs/{key}/"{cur_cs}>CZ</a></nav>
</header>
'''

ARR_L = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>'
ARR_R = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'

def journey_bar(lang, key):
    """Lišta postupu pod hlavičkou (jen stránky cesty)."""
    if key not in JOURNEY: return ""
    i = JOURNEY.index(key)
    lbl = "Postup" if lang == "cs" else "Progress"
    steps = ""
    for n, k in enumerate(JOURNEY):
        st = "done" if n < i else ("now" if n == i else "next")
        cur = ' aria-current="step"' if n == i else ""
        steps += f'<li class="{st}"><a href="/{lang}/{k}/"{cur}><span class="jn">{n + 1}</span><span class="jt">{_name(k, lang)}</span></a></li>'
    return f'<nav class="journey" aria-label="{lbl}"><ol>{steps}</ol></nav>\n'

def journey_nav(lang, key):
    """Karty Předchozí / Další na konci stránky cesty."""
    if key not in JOURNEY: return ""
    i = JOURNEY.index(key)
    pv, nx = ("Předchozí", "Další") if lang == "cs" else ("Previous", "Next")
    out = ""
    if i > 0:
        k = JOURNEY[i - 1]
        out += f'<a class="jnav prev" href="/{lang}/{k}/" rel="prev">{ARR_L}<span><small>{pv}</small>{_name(k, lang)}</span></a>'
    else:
        out += '<span></span>'
    if i < len(JOURNEY) - 1:
        k = JOURNEY[i + 1]
        out += f'<a class="jnav next" href="/{lang}/{k}/" rel="next"><span><small>{nx}</small>{_name(k, lang)}</span>{ARR_R}</a>'
    return f'<nav class="jnav-wrap" aria-label="{pv} / {nx}">{out}</nav>\n'

def foot(extra_js=""):
    return f'''<script src="/stars.js"></script>
<script src="/menu.js"></script>
{extra_js}</body>
</html>
'''

def label_skupiny(lang, key, html):
    """Popisek nad H1 stejný jako H1 („Testování / Testování“) → skupina z menu (Vývoj, Začínáme, Alidade),
    stránky mimo skupiny „Alidade“. Jiný popisek zůstává. Honza 25. 12. 2026."""
    m = re.search(r'<p class="label">(.*?)</p>(.*?)<h1>(.*?)</h1>', html, re.S)
    if not m or m[1].replace("\u00a0", " ") != m[3].replace("\u00a0", " "):
        return html
    gname = next((cs if lang == "cs" else en for _, cs, en, keys in GROUPS if key in keys), "Alidade")
    return html[:m.start(1)] + gname + html[m.end(1):]

def write(lang, key, html):
    html = label_skupiny(lang, key, html)
    # Předchozí / Další na konec obsahu (jen stránky cesty). Lišta postupu journey_bar se nevkládá —
    # působila rušivě (Honza 4.12.2026); funkce zůstává pro případ návratu.
    if key in JOURNEY:
        i = html.rfind("</main>")
        html = html[:i] + journey_nav(lang, key) + html[i:]
    d = os.path.join(PUBLIC, lang, key); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(html)
