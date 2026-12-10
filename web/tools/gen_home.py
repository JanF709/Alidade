#!/usr/bin/env python3
"""Úvodní stránka public/{cs,en}/index.html.
Hlavička jen s přepínačem EN/CZ (bez menu a bez malého loga), úvodní blok s logem,
poznámka „web teprve budujeme“, tři tlačítka (Začít tady / Funkce / Stav vývoje),
pod tím karty „Co Alidade umí“ a „Na čem běží“, patička s kontaktem.
Texty odsouhlasené Honzou 10. 12. 2026 (varianta C + A). Fakta jen ověřená (15-TEST)."""
import os
from common import nbsp

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")

ICO = {  # stejné ikony jako na stránce Funkce
 "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 "mount": '<path d="M7 21l5-8 5 8M12 13V9"/><rect x="6" y="3" width="13" height="4" rx="2" transform="rotate(-20 12 5)"/>',
 "guide": '<circle cx="12" cy="12" r="7"/><path d="M12 2v6M12 16v6M2 12h6M16 12h6"/><circle cx="12" cy="12" r="1"/>',
 "focus": '<path d="M4 8V4h4M20 8V4h-4M4 16v4h4M20 16v4h-4"/><circle cx="12" cy="12" r="3"/>',
}
def svg(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICO[n]}</svg>'

S = {
"cs": dict(
 title="Alidade – software pro astrofotografii",
 desc="Alidade – software pro kompletní řízení astrofotografické sestavy.",
 claim="Od astrofotografa pro astrofotografy", sub="Kompletní řízení vaší astrofotografické sestavy",
 badge="Ve vývoji • Připravujeme první verzi",
 note="Web teprve budujeme, další stránky postupně přibývají.",
 b_start="Začít tady", b_feat="Funkce", b_status="Stav vývoje",
 what_h="Co Alidade umí",
 what_lead="Jeden počítač u dalekohledu. Ovládání z tabletu. Celá noc snímání bez notebooku.",
 what_p="Alidade řídí montáž, fotoaparát, pointaci a ostření z malého počítače přímo na sestavě. Stojí na ověřených programech INDI, PHD2 a Watney a spojuje je do jednoho celku.",
 cards=[
  ("camera", "h-capture", "Snímání", "Série snímků z fotoaparátu Canon EOS, s ditheringem (drobným posunem mezi snímky) a nepřetržitým snímáním celou noc."),
  ("mount", "h-mount", "Montáž a cíl", "Ovládání montáže Sky-Watcher z tabletu i gamepadem a určení, kam dalekohled míří, ze snímku (plate solving)."),
  ("guide", "h-guide", "Pointace", "Pointace v PHD2 s alarmem na stavovém displeji, když se ztratí pointační hvězda."),
  ("focus", "h-focus", "Ostření", "Motorové ostření s protokolem Moonlite a asistent pro Bahtinovovu masku."),
 ],
 all_feat="Všechny funkce",
 hw_h="Na čem běží",
 hw_p="Alidade běží na desce Rock Pi 4A nebo Raspberry Pi 5 se systémem Armbian nebo Raspberry Pi OS. Celou sestavu ovládáte přes WiFi z tabletu nebo telefonu.",
 hw_link="Hardware",
 foot="Kontakt", priv="Zpracování údajů",
),
"en": dict(
 title="Alidade – Astrophotography Software",
 desc="Alidade – software for complete control of your astrophotography rig.",
 claim="By an astrophotographer, for astrophotographers", sub="Complete control of your astrophotography rig",
 badge="In development • First release in preparation",
 note="This website is still being built; more pages are on the way.",
 b_start="Start here", b_feat="Features", b_status="Development status",
 what_h="What Alidade does",
 what_lead="One computer at the telescope. Control from a tablet. A whole night of imaging without a laptop.",
 what_p="Alidade controls the mount, camera, guiding and focusing from a small computer right on the rig. It is built on proven programs – INDI, PHD2 and Watney – and brings them together into one whole.",
 cards=[
  ("camera", "h-capture", "Capture", "Image series from a Canon EOS camera, with dithering (small shifts between frames) and continuous capture all night."),
  ("mount", "h-mount", "Mount and target", "Control a Sky-Watcher mount from a tablet or with a gamepad, and find out where the telescope points from a frame (plate solving)."),
  ("guide", "h-guide", "Guiding", "Guiding in PHD2, with an alarm on the status display when the guide star is lost."),
  ("focus", "h-focus", "Focusing", "Motorised focusing using the Moonlite protocol, and an assistant for the Bahtinov mask."),
 ],
 all_feat="All features",
 hw_h="What it runs on",
 hw_p="Alidade runs on a Rock Pi 4A or Raspberry Pi 5 board with Armbian or Raspberry Pi OS. You control the whole rig over Wi-Fi from a tablet or phone.",
 hw_link="Hardware",
 foot="Contact", priv="Data processing",
)}
S["cs"] = nbsp(S["cs"])

ARR = '<span class="arr" aria-hidden="true">→</span>'

def page(lang):
    t = S[lang]; o = "en" if lang == "cs" else "cs"
    cards = "".join(
        f'<a class="card hm-card" href="/{lang}/features/#{a}"><span class="ico">{svg(i)}</span>'
        f'<div><h3>{h}</h3><p>{p}</p></div></a>' for i, a, h, p in t["cards"])
    lang_nav = (f'<a href="/en/"{" aria-current=\"page\"" if lang=="en" else ""}>EN</a>'
                f'<a href="/cs/"{" aria-current=\"page\"" if lang=="cs" else ""}>CZ</a>')
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" hreflang="en" href="/en/"><link rel="alternate" hreflang="cs" href="/cs/"><link rel="alternate" hreflang="x-default" href="/en/">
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
<img class="mark" src="/logo.svg" alt="" width="160" height="160">
<h1 class="word">ALIDADE</h1>
<p class="claim">{t["claim"]}</p>
<p class="sub">{t["sub"]}</p>
<span class="badge">{t["badge"]}</span>
<p class="home-note">{t["note"]}</p>
<div class="home-ctas">
<a class="btn-primary" href="/{lang}/why/">{t["b_start"]}{ARR}</a>
<a class="btn-ghost" href="/{lang}/features/">{t["b_feat"]}</a>
<a class="btn-ghost" href="/{lang}/status/">{t["b_status"]}</a>
</div>
</div>
<div class="page home">
  <section class="section">
    <h2>{t["what_h"]}</h2>
    <p class="lead">{t["what_lead"]}</p>
    <p class="hm-p">{t["what_p"]}</p>
    <div class="hw-grid cols-2 hm-grid">{cards}</div>
    <a class="btn-ghost" href="/{lang}/features/">{t["all_feat"]}{ARR}</a>
  </section>
  <section class="section">
    <h2>{t["hw_h"]}</h2>
    <p class="hm-p">{t["hw_p"]}</p>
    <a class="btn-ghost" href="/{lang}/hardware/">{t["hw_link"]}{ARR}</a>
  </section>
</div>
</main>
<footer class="home-foot" aria-label="{t["foot"]}">{t["foot"]}: <a href="mailto:info@alidade.info">info@alidade.info</a> · <a href="/{lang}/privacy/">{t["priv"]}</a></footer>
<script src="/stars.js"></script>
</body>
</html>
'''

if __name__ == "__main__":
    for lang in ("cs", "en"):
        with open(os.path.join(ROOT, lang, "index.html"), "w", encoding="utf-8") as f:
            f.write(page(lang))
    print("ok")
