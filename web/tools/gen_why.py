import os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")

I = {  # 24px stroke icons, currentColor
 "sliders": '<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>',
 "tap": '<rect x="3" y="3" width="6" height="6" rx="1"/><rect x="11" y="3" width="4" height="4" rx="1"/><rect x="17" y="3" width="4" height="4" rx="1"/><path d="M13 21l-2-6 6 2-2 1 3 3-1 1-3-3z"/>',
 "plug": '<path d="M9 2v6M15 2v6M6 8h12v4a6 6 0 0 1-12 0zM12 18v4"/>',
 "receipt": '<path d="M5 2h14v20l-3-2-2 2-2-2-2 2-2-2-3 2z"/><path d="M9 8h6M9 12h6M9 16h3"/>',
 "laptop": '<rect x="4" y="4" width="16" height="11" rx="1.5"/><path d="M2 19h20"/><path d="M12 7l-2 4h4l-2 4"/>',
 "spark": '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.5 2.5L16 9.5"/>',
 "tablet": '<rect x="3" y="4" width="18" height="16" rx="2"/><rect x="7" y="8" width="10" height="8" rx="1.5"/>',
 "wand": '<path d="M4 20L15 9M15 9l2-2M13 5V3M19 11h2M17.5 5.5l1.5-1.5M13 9l2 2"/>',
 "unlock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 7.5-2"/><path d="M12 15v2"/>',
 "chip": '<rect x="6" y="6" width="12" height="12" rx="1.5"/><rect x="9.5" y="9.5" width="5" height="5" rx=".5"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 "drop": '<path d="M12 3c3.5 4.5 6 7.6 6 11a6 6 0 0 1-12 0c0-3.4 2.5-6.5 6-11z"/><path d="M9.5 15a2.5 2.5 0 0 0 2.5 2.5"/>',
 "box": '<path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}
def icon(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'

T = {
"en": dict(
  title="Why Alidade – Alidade", desc="Why we started building Alidade: what made existing astrophotography control setups hard to use, and what Alidade does differently.",
  label="Why Alidade", h1="Why build another astrophotography program?",
  lead="Alidade was born in the field, not at a desk. After many nights spent fighting cables, drivers and tiny buttons instead of taking pictures, one thing was clear: the rig itself had become the hardest part of astrophotography.",
  h2a="What kept getting in the way", pa="Common control setups can do a lot. But many beginners pay for it with needless complexity.",
  head_p="The usual setup", head_a="The Alidade way",
  rows=[
   ("sliders","Complicated to set up","Before the first frame, several programs, profiles and drivers have to fit together. One wrong setting and the evening is gone.",
    "spark","Simple by default","One system with sensible defaults. Set up the rig once; the next night, just connect and start shooting."),
   ("tap","Confusing controls","Dense windows and small buttons are hard to use in the dark, in the cold or on a tablet next to the telescope.",
    "tablet","Made for the field","Large touch-friendly controls and a look that protects your night vision. Control it from a tablet or phone over <span class=\"nw\">Wi-Fi</span>."),
   ("plug","Adding devices is a puzzle","A new camera, focuser or mount often means hunting for the right driver, port and profile.",
    "wand","Guided device setup","Wizards find connected devices and remember them. A new camera or focuser connects in a few clicks."),
   ("receipt","Windows licence adds cost","A Windows PC and its licence make the rig noticeably more expensive, before any software is bought.",
    "unlock","Free system","Alidade runs on Linux (Armbian) with INDI drivers. No operating system licence to pay for."),
   ("laptop","Heavy on hardware","A laptop or mini PC needs space, cooling and a lot of power, which is a problem on battery in the field.",
    "chip","Runs on a small board","A single-board computer such as Rock Pi 4 or Raspberry Pi 5, mounted right on the telescope."),
   ("drop","Laptops suffer outdoors","An ordinary laptop copes badly with damp and frost: on a cold, humid night the keyboard can fail. Rugged laptops built to the MIL-STD-810 military standard are expensive and heavy.",
    "box","Cheap and easy to protect","A small board fits into a closed case. And if it does fail, replacing it costs a fraction of a laptop."),
  ],
  h2b="A smaller, simpler rig", pb="The goal: a compact control computer with low power draw and no needlessly long cables.",
  dia=dict(l="Typical setup", r="With Alidade", pc="Laptop / mini PC", lic="+ Windows licence", cam="Camera", mount="Mount", foc="Focuser", guide="Guide camera",
           pwr="Power hungry", board="Rock Pi / Raspberry Pi", w12=["Low power","Free operating system","Right on the telescope"], tab="Tablet / phone", wifi="Wi-Fi"),
  cap="Left: a laptop with long cables to every device. Right: a small board on the telescope, controlled wirelessly.",
  ch="Alidade is in development", cp="We prepare and test every version under real skies.", badge="In development",
  home="/en/", other="/cs/why/"),
"cs": dict(
  title="Proč Alidade – Alidade", desc="Proč vznikla Alidade: co komplikuje běžné astrofotografické sestavy a co Alidade dělá jinak.",
  label="Proč Alidade", h1="Proč vlastně další astrofotografický program?",
  lead="Alidade nevznikla u stolu, ale pod oblohou. Po mnoha nocích, kdy jsme místo focení bojovali s kabely, ovladači a drobnými tlačítky, bylo jasné: nejtěžší částí astrofotografie se stala samotná sestava.",
  h2a="Co nás pořád brzdilo", pa="Běžné řídicí sestavy toho umí hodně. Mnoho začátečníků na to ale doplácí zbytečnou složitostí.",
  head_p="Běžná sestava", head_a="Jak to řeší Alidade",
  rows=[
   ("sliders","Složité nastavení","Před prvním snímkem musí do sebe zapadnout několik programů, profilů a ovladačů. Stačí jedno špatné nastavení a večer je pryč.",
    "spark","Jednoduchost jako výchozí stav","Jeden systém s rozumným výchozím nastavením. Sestavu nastavíte jednou, příští noc se jen připojíte a fotíte."),
   ("tap","Zmatečné ovládání","Přeplněná okna a malá tlačítka se ve tmě, v zimě nebo na tabletu u dalekohledu ovládají špatně.",
    "tablet","Stavěné do terénu","Velká tlačítka pro dotykové ovládání a vzhled šetrný k nočnímu vidění. Ovládání z tabletu nebo telefonu přes <span class=\"nw\">Wi-Fi</span>."),
   ("plug","Přidat zařízení je hlavolam","Nový fotoaparát, motorové ostření nebo montáž obvykle znamená hledat správný ovladač, port a profil.",
    "wand","Průvodce připojením","Průvodci najdou připojená zařízení a zapamatují si je. Nový fotoaparát nebo ostření připojíte na pár kliknutí."),
   ("receipt","Licence Windows zdražuje sestavu","Počítač s Windows a licencí sestavu výrazně prodraží, ještě než koupíte jakýkoli software.",
    "unlock","Svobodný systém","Alidade běží na Linuxu (Armbian) s ovladači INDI. Za operační systém neplatíte."),
   ("laptop","Náročnost na hardware","Notebook nebo mini PC zabere místo, potřebuje chlazení a hodně energie. V terénu na baterii je to problém.",
    "chip","Stačí malá deska","Jednodeskový počítač, třeba Rock Pi 4 nebo Raspberry Pi 5, umístěný přímo na dalekohledu."),
   ("drop","Notebook venku trpí","Běžný notebook špatně snáší vlhkost a mráz: za studené vlhké noci může klávesnice odejít. Odolné notebooky podle vojenské normy MIL-STD-810 jsou drahé a těžké.",
    "box","Levná a snadno chráněná","Malou desku lze uložit do uzavřené krabičky. A kdyby přece jen odešla, náhrada stojí zlomek ceny notebooku."),
  ],
  h2b="Menší a jednodušší sestava", pb="Cíl: kompaktní řídicí počítač s nízkou spotřebou a bez zbytečně dlouhých kabelů.",
  dia=dict(l="Běžná sestava", r="S Alidade", pc="Notebook / mini PC", lic="+ licence Windows", cam="Fotoaparát", mount="Montáž", foc="Ostření", guide="Pointační kamera",
           pwr="Vysoká spotřeba", board="Rock Pi / Raspberry Pi", w12=["Malá spotřeba","Systém zdarma","Přímo u dalekohledu"], tab="Tablet / telefon", wifi="Wi-Fi"),
  cap="Vlevo: notebook s dlouhými kabely ke každému zařízení. Vpravo: malá deska na dalekohledu ovládaná bezdrátově.",
  ch="Alidade je ve vývoji", cp="Každou verzi připravujeme a testujeme pod skutečnou oblohou.", badge="Ve vývoji",
  home="/cs/", other="/en/why/"),
}

def diagram(d):
    # 960 x 360; left half typical, right half Alidade
    devs = [(d["cam"],70),(d["guide"],140),(d["foc"],210),(d["mount"],280)]
    left = [f'<text class="t t-before" x="24" y="32">{d["l"]}</text>',
            '<rect class="box" x="24" y="110" width="170" height="110" rx="10"/>',
            '<path class="ln" d="M44 130h130v62H44zM34 206h150"/>',
            f'<text x="109" y="246" text-anchor="middle">{d["pc"]}</text>',
            f'<text x="109" y="266" text-anchor="middle" class="bad">{d["lic"]}</text>',
            '<path class="ln" d="M109 276v14"/>',
            '<rect class="box" x="29" y="290" width="160" height="32" rx="8"/>',
            '<path class="warn" d="M48 298l-6 11h5l-2 7 9-11h-5l2-7z"/>',
            f'<text x="116" y="311" text-anchor="middle" style="font-size:13px">{d["pwr"]}</text>']
    for name, y in devs:
        left.append(f'<path class="ln" d="M194 165 C 260 165, 260 {y}, 330 {y}"/>')
        left.append(f'<rect class="box" x="330" y="{y-17}" width="126" height="34" rx="8"/>')
        left.append(f'<text x="393" y="{y+5}" text-anchor="middle">{name}</text>')
    right = [f'<text class="t t-after" x="520" y="32">{d["r"]}</text>',
             '<rect class="box-a" x="672" y="128" width="112" height="70" rx="8"/>',
             '<rect class="hl" x="714" y="149" width="28" height="28" rx="4" opacity=".35"/>',
             '<path class="ln-a" d="M684 128v-6M700 128v-6M756 128v-6M772 128v-6M684 198v6M700 198v6M756 198v6M772 198v6"/>',
             f'<text x="728" y="232" text-anchor="middle">{d["board"]}</text>',
             f'<text x="728" y="252" text-anchor="middle" class="good">{d["w12"][1]}</text>',
             f'<text x="728" y="272" text-anchor="middle" class="good">{d["w12"][2]}</text>',
             '<path class="ln-a" d="M728 282v10"/>',
             '<rect class="box" x="648" y="292" width="160" height="32" rx="8"/>',
             '<path class="hl" transform="translate(619 2)" d="M48 298l-6 11h5l-2 7 9-11h-5l2-7z"/>',
             f'<text x="735" y="313" text-anchor="middle" style="font-size:13px">{d["w12"][0]}</text>']
    for i,(name,_) in enumerate(devs):
        y = 84 + i*52
        right.append(f'<rect class="box" x="512" y="{y-16}" width="124" height="32" rx="8"/>')
        right.append(f'<text x="574" y="{y+5}" text-anchor="middle" style="font-size:13px">{name}</text>')
        right.append(f'<path class="ln-a" d="M636 {y} C 654 {y}, 654 {142+i*14}, 672 {142+i*14}"/>')
    right += ['<path class="ln-a" d="M792 152c7 7 7 19 0 26M806 142c13 13 13 33 0 46M820 132c19 19 19 47 0 66"/>',
              f'<text x="812" y="116" text-anchor="middle" class="good">{d["wifi"]}</text>',
              '<rect class="box-a" x="852" y="90" width="96" height="146" rx="12"/>',
              '<rect class="hl" x="866" y="110" width="68" height="32" rx="6" opacity=".9"/>',
              '<rect class="hl" x="866" y="152" width="68" height="32" rx="6" opacity=".45"/>',
              '<rect class="hl" x="866" y="194" width="68" height="24" rx="6" opacity=".25"/>',
              f'<text x="900" y="262" text-anchor="middle">{d["tab"]}</text>',
              '<path d="M490 40v290" stroke="var(--line)" stroke-width="1"/>']
    return ('<svg class="dia" viewBox="0 0 960 345" role="img" aria-label="' + d["l"] + ' / ' + d["r"] + '">' + "".join(left+right) + '</svg>')

def page(lang, t):
    rows = []
    for (pi, ph, pt, ai, ah, at) in t["rows"]:
        rows.append(f'''      <div class="compare-row">
        <div class="cell prob"><span class="ico">{icon(pi)}</span><div><h3>{ph}</h3><p>{pt}</p></div></div>
        <div class="arrow">{icon("arrow")}</div>
        <div class="cell ans"><span class="ico">{icon(ai)}</span><div><h3>{ah}</h3><p>{at}</p></div></div>
      </div>''')
    cur_en = ' aria-current="page"' if lang=="en" else ''
    cur_cs = ' aria-current="page"' if lang=="cs" else ''
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<link rel="icon" href="/logo-small.svg" type="image/svg+xml">
<link rel="alternate" hreflang="en" href="/en/why/"><link rel="alternate" hreflang="cs" href="/cs/why/"><link rel="alternate" hreflang="x-default" href="/en/why/">
<link rel="preload" href="/fonts/montserrat-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<link rel="stylesheet" href="/page.css">
</head>
<body>
<div class="sky" id="sky" aria-hidden="true"></div>
<header class="site-head">
  <a class="brand" href="{t["home"]}"><img src="/logo-small.svg" alt="" width="36" height="36"><span>ALIDADE</span></a>
  <nav class="lang" aria-label="Language"><a href="/en/why/"{cur_en}>EN</a><a href="/cs/why/"{cur_cs}>CZ</a></nav>
</header>
<main class="page">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
  </section>
  <section class="section">
    <h2>{t["h2a"]}</h2>
    <p class="muted">{t["pa"]}</p>
    <div class="col-heads" aria-hidden="true"><p class="label before">{t["head_p"]}</p><span></span><p class="label after">{t["head_a"]}</p></div>
    <div class="compare" style="margin-top:16px">
{chr(10).join(rows)}
    </div>
  </section>
  <section class="section">
    <h2>{t["h2b"]}</h2>
    <p class="muted">{t["pb"]}</p>
    <figure class="figure">
      {diagram(t["dia"])}
      <figcaption>{t["cap"]}</figcaption>
    </figure>
  </section>
  <section class="closing">
    <div><h2>{t["ch"]}</h2><p>{t["cp"]}</p></div>
    <span class="badge">{t["badge"]}</span>
  </section>
</main>
<script src="/stars.js"></script>
</body>
</html>
'''

import re
def nbsp(x):
    # české typografické pravidlo: jednopísmenné předložky a spojky nenechávat na konci řádku
    if isinstance(x, str): return re.sub(r'(?<![\w])([vskzouaiVSKZOUAI]) ', '\\1\u00a0', x)
    if isinstance(x, (list, tuple)): return type(x)(nbsp(i) for i in x)
    if isinstance(x, dict): return {k: nbsp(v) for k, v in x.items()}
    return x
T["cs"] = nbsp(T["cs"])

for lang, t in T.items():
    d = os.path.join(ROOT, lang, "why"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(page(lang, t))
print("ok")
