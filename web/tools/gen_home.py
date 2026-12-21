#!/usr/bin/env python3
"""Úvodní stránka public/{cs,en}/index.html.
Hlavička jen s přepínačem EN/CZ (bez menu a bez malého loga), úvodní blok s logem,
poznámka „web teprve budujeme“, tři tlačítka (Začít tady / Funkce / Stav vývoje),
patička s kontaktem. Karty „Co Alidade umí“ a „Na čem běží“ odebrány 10. 12. 2026
(Honza: duplikovaly Funkce a Hardware; později sem přijde jen krátký popis).
Texty odsouhlasené Honzou 10. 12. 2026 (varianta C + A). Fakta jen ověřená (15-TEST)."""
import os
from common import nbsp, social, SITE
from gen_news import NEWS, fdate
import re

def latest(lang):
    """Nejnovější novinka pro pruh na úvodu (Honza 20.12.2026): datum + první věta prvního textu, bez odkazů."""
    iso, cs, en = NEWS[0]
    txt = re.sub(r"\s*\{\w+\}", "", (cs if lang == "cs" else en)[0]).strip()
    txt = re.split(r"(?<=[a-zá-ž)])\. ", txt, maxsplit=1)[0].rstrip(".") + "."   # jen první věta
    return fdate(iso, lang), (nbsp(txt) if lang == "cs" else txt)

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")


S = {
"cs": dict(
 title="Alidade – software pro astrofotografii na Rock Pi a Raspberry Pi",
 desc="Alidade – software pro kompletní řízení astrofotografické sestavy na Rock Pi 4A a Raspberry Pi 5. Montáž, fotoaparát, pointaci i ostření ovládáte z tabletu.",
 claim="Od astrofotografa pro astrofotografy", sub="Kompletní řízení vaší astrofotografické sestavy",
 intro="Alidade je sada programů pro malý počítač přímo na sestavě. Montáž, fotoaparát, pointaci i ostření ovládáte z tabletu, celou noc a bez notebooku.",
 intro2="Klademe důraz na jednoduchost: do Alidade dáváme jen funkce, které při focení opravdu použijete. Žádné zbytečnosti, vše důkladně testujeme.",
 badge="Ve vývoji • Připravujeme první verzi", news="Novinka",
 note="Web teprve budujeme, další stránky postupně přibývají.",
 b_start="Začít tady", b_feat="Funkce", b_status="Stav vývoje",
 foot="Kontakt", sup="Podpora",
 kw="astrofotografie, astrofotografická sestava, řízení montáže, INDI, PHD2, plate solving, Rock Pi, Raspberry Pi, Canon EOS", priv="Zpracování údajů", lic="Licence",
),
"en": dict(
 title="Alidade – astrophotography software for Rock Pi and Raspberry Pi",
 desc="Alidade – software for complete control of your astrophotography rig on Rock Pi 4A and Raspberry Pi 5. Control the mount, camera, guiding and focusing from a tablet.",
 claim="By an astrophotographer, for astrophotographers", sub="Complete control of your astrophotography rig",
 intro="Alidade is a suite of programs for a small computer right on your rig. Control the mount, camera, guiding and focusing from a tablet – all night, without a laptop.",
 intro2="We focus on simplicity: Alidade includes only the features you will actually use when imaging. No clutter, and we test everything thoroughly.",
 badge="In development • First release in preparation", news="News",
 note="This website is still being built; more pages are on the way.",
 b_start="Start here", b_feat="Features", b_status="Development status",
 foot="Contact", sup="Support",
 kw="astrophotography, astrophotography rig, mount control, INDI, PHD2, plate solving, Rock Pi, Raspberry Pi, Canon EOS", priv="Data processing", lic="Licence",
)}
S["cs"] = nbsp(S["cs"])

def ld(lang, t):
    """Strukturovaná data (JSON-LD) pro vyhledávače: web + program Alidade (11.12.2026). Na stránce nejsou vidět."""
    import json
    data = [
        {"@context": "https://schema.org", "@type": "WebSite", "name": "Alidade",
         "alternateName": ["Alidade astrophotography", "alidade.info"],
         "url": "https://alidade.info/", "inLanguage": ["en", "cs"]},
        {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Alidade",
         "description": t["desc"], "url": f"https://alidade.info/{lang}/",
         "applicationCategory": "UtilitiesApplication", "applicationSubCategory": "Astrophotography",
         "operatingSystem": "Linux (Armbian, Raspberry Pi OS)",
         "keywords": t["kw"], "inLanguage": ["cs", "en"],
         "image": "https://alidade.info/img/og.jpg",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CZK"}},
    ]
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'

ARR = '<span class="arr" aria-hidden="true">→</span>'

def page(lang):
    t = S[lang]; o = "en" if lang == "cs" else "cs"
    nd, nt = latest(lang)
    lang_nav = (f'<a href="/en/"{" aria-current=\"page\"" if lang=="en" else ""}>EN</a>'
                f'<a href="/cs/"{" aria-current=\"page\"" if lang=="cs" else ""}>CZ</a>')
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
{social(lang, "", t["title"], t["desc"])}
{ld(lang, t)}
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" hreflang="en" href="{SITE}/en/"><link rel="alternate" hreflang="cs" href="{SITE}/cs/"><link rel="alternate" hreflang="x-default" href="{SITE}/">
<link rel="preload" href="/fonts/montserrat-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<link rel="stylesheet" href="/page.css">
</head>
<body>
<div class="sky" id="sky" aria-hidden="true"></div>
<header class="site-head home-head">
  <nav class="lang" aria-label="Language">{lang_nav}</nav>
</header>
<main>
<div class="hero">
<a class="home-news" href="/{lang}/news/"><span class="hn-tag">{t["news"]}</span><span class="hn-date">{nd}</span><span class="hn-txt">{nt}</span>{ARR}</a>
<img class="mark" src="/logo.svg" alt="" width="160" height="160">
<h1 class="word">ALIDADE</h1>
<p class="claim">{t["claim"]}</p>
<p class="sub">{t["sub"]}</p>
<p class="home-intro">{t["intro"]}</p>
<p class="home-intro home-intro2">{t["intro2"]}</p>
<span class="badge">{t["badge"]}</span>
<p class="home-note">{t["note"]}</p>
<div class="home-ctas">
<a class="btn-primary" href="/{lang}/why/">{t["b_start"]}{ARR}</a>
<a class="btn-ghost" href="/{lang}/features/">{t["b_feat"]}</a>
<a class="btn-ghost" href="/{lang}/status/">{t["b_status"]}</a>
</div>
</div>
</main>
<footer class="home-foot" aria-label="{t["foot"]}">{t["foot"]}: <a href="mailto:info@alidade.info">info@alidade.info</a> · <a href="/{lang}/support/">{t["sup"]}</a> · <a href="/{lang}/privacy/">{t["priv"]}</a> · <a href="/{lang}/licence/">{t["lic"]}</a></footer>
<script src="/stars.js"></script>
</body>
</html>
'''

if __name__ == "__main__":
    for lang in ("cs", "en"):
        with open(os.path.join(ROOT, lang, "index.html"), "w", encoding="utf-8") as f:
            f.write(page(lang))
    print("ok")
