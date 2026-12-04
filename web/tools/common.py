"""Společné části vnitřních stránek webu Alidade: hlava dokumentu, hlavička s menu, patička skriptů.
Používají generátory gen_*.py. Nová stránka = přidat do PAGES (pořadí = pořadí v menu)."""
import os, re

PUBLIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")

# (klíč = složka stránky, název CS, název EN) — jen hotové stránky
PAGES = [
    ("why", "Proč Alidade", "Why Alidade"),
    ("features", "Funkce", "Features"),
    ("hardware", "Hardware", "Hardware"),
    ("download", "Ke stažení", "Download"),
    ("install", "Instalace", "Installation"),
    ("status", "Stav vývoje", "Development status"),
]

def nbsp(x):
    """Čeština: jednopísmenné předložky a spojky nenechávat na konci řádku."""
    if isinstance(x, str): return re.sub(r'(?<![\w])([vskzouaiVSKZOUAI]) ', '\\1\u00a0', x)
    if isinstance(x, (list, tuple)): return type(x)(nbsp(i) for i in x)
    if isinstance(x, dict): return {k: nbsp(v) for k, v in x.items()}
    return x

def head(lang, key, title, desc):
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" hreflang="en" href="/en/{key}/"><link rel="alternate" hreflang="cs" href="/cs/{key}/"><link rel="alternate" hreflang="x-default" href="/en/{key}/">
<link rel="preload" href="/fonts/montserrat-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<link rel="stylesheet" href="/page.css">
</head>
<body>
<div class="sky" id="sky" aria-hidden="true"></div>
'''

def header(lang, key):
    cur = ' aria-current="page"'
    items = "".join(
        f'<a href="/{lang}/{k}/"{cur if k == key else ""}>{cs if lang == "cs" else en}</a>'
        for k, cs, en in PAGES)
    cur_en = ' aria-current="page"' if lang == "en" else ''
    cur_cs = ' aria-current="page"' if lang == "cs" else ''
    lbl = "Hlavní menu" if lang == "cs" else "Main menu"
    reg = "Registrace desky" if lang == "cs" else "Register board"
    rcur = cur if key == "register" else ""
    # Registrace desky: výrazné tlačítko vpravo v hlavičce; pod 1100 px první položka menu (Honza 4.12.2026)
    items = f'<a class="nav-reg" href="/{lang}/register/"{rcur}>{reg}</a>' + items
    return f'''<header class="site-head">
  <a class="brand" href="/{lang}/"><img src="/logo-small.svg" alt="" width="36" height="36"><span>ALIDADE</span></a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mainnav"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>Menu</button>
  <nav class="mainnav" id="mainnav" aria-label="{lbl}">{items}</nav>
  <a class="reg-btn" href="/{lang}/register/"{rcur}>{reg}</a>
  <nav class="lang" aria-label="Language"><a href="/en/{key}/"{cur_en}>EN</a><a href="/cs/{key}/"{cur_cs}>CZ</a></nav>
</header>
'''

def foot(extra_js=""):
    return f'''<script src="/stars.js"></script>
<script src="/menu.js"></script>
{extra_js}</body>
</html>
'''

def write(lang, key, html):
    d = os.path.join(PUBLIC, lang, key); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(html)
