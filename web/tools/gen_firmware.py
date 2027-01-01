"""Stránka Firmware focuseru / Focuser firmware (public/{en,cs}/firmware/). Texty CS/EN jsou tady, HTML se generuje:
    python3 web/tools/gen_firmware.py
Nahrání firmwaru do ESP32-C3 přímo z prohlížeče (Web Serial) knihovnou ESP Web Tools 10.5.2 (Apache-2.0),
uložená na webu v public/vendor/esp-web-tools/ (nic se nenačítá z cizích serverů).
Firmware: public/firmware/esp-focus/<verze>/ — manifest.json + části podle flash_args z Arduino IDE
(zavaděč 0x0, oddíly 0x8000, boot_app0 0xE000, program 0x10000). merged.bin se NEPOUŽÍVÁ: přepsal by
oblast NVS (0x9000) a uživatel by přišel o uloženou pozici a nastavení.
new_install_prompt_erase MUSÍ být true: knihovna pak ukáže okno „Erase device“ s nezaškrtnutým políčkem (Next = bez mazání).
S false knihovna paměť smaže VŽDY, bez ptaní (ověřeno 9.12.2026 — pozice 1234 → 0).
Manifest má jen chipFamily ESP32-C3 → jiné čipy nástroj odmítne (desku ale nepozná, proto poznámka o Super Mini).
Licence: „součástí Alidade, pro osobní použití zdarma“ + komerční využití na info@ (Honza 16.12.2026), zdrojový kód se nezveřejňuje, ASCOM nezmiňovat (Honza 9.12.2026).
Stav: beta (Honza 9.12.2026), STEP/DIR — rychlosti se ladí. Schémata zapojení: fw_schema.py (přepínač NEMA17 / ULN2003, public/firmware.js)."""
import os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import head, header, foot, nbsp, write, PUBLIC
from fw_schema import schema

FW_VER = "0.4"
MANIFEST = f"/firmware/esp-focus/{FW_VER}/manifest.json"

I = {
 "down": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
 "chip": '<rect x="6" y="6" width="12" height="12" rx="1.5"/><path d="M9 3v3M12 3v3M15 3v3M9 18v3M12 18v3M15 18v3M3 9h3M3 12h3M3 15h3M18 9h3M18 12h3M18 15h3"/>',
 "proto": '<path d="M4 7h16M4 12h10M4 17h13"/>',
 "motor": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="2.5"/><path d="M12 4v3M12 17v3M4 12h3M17 12h3"/>',
 "drop": '<path d="M12 3c3.5 4.5 6 7.6 6 10.5a6 6 0 0 1-12 0C6 10.6 8.5 7.5 12 3z"/>',
 "mem": '<path d="M5 4h14v16H5z"/><path d="M9 8h6M9 12h6M9 16h4"/>',
 "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
 "wire": '<path d="M4 6h5a3 3 0 0 1 3 3v6a3 3 0 0 0 3 3h5"/><circle cx="4" cy="6" r="1.5"/><circle cx="20" cy="18" r="1.5"/>',
}
def svg(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'

S = {
"cs": dict(
 title="Firmware focuseru – Alidade",
 desc="Firmware ESP-Focus pro motorové ostření nahrajete do desky ESP32-C3 Super Mini přímo z prohlížeče, bez Arduino IDE.",
 label="Firmware focuseru", h1="Firmware focuseru", beta="Beta",
 lead="Firmware ESP-Focus pro motorové ostření nahrajete do desky ESP32-C3 Super Mini přímo z této stránky, bez Arduino IDE.",
 n="03",
 s1=("what", "01", "Co firmware umí", None),
 shot_alt="Okno programu Focuser v Alidade",
 what=[("proto", "Protokol Moonlite", "Ovládá ho okno ostření v Alidade (Focuser – ovládání) i další programy, které Moonlite znají, například INDI."),
       ("motor", "Motor", "Dvě varianty: motor 28BYJ-48 s driverem ULN2003, nebo krokový motor NEMA17 přes driver STEP/DIR (DRV8825). S deskou ESP32-C3 obě ještě ladíme."),
       ("drop", "Teplota a rosný bod", "S volitelným čidlem SHT40 posílá teplotu a vlhkost. Okno ostření z nich počítá rosný bod a varuje před rosením optiky."),
       ("mem", "Pamatuje si pozici", "Pozice a nastavení zůstanou uložené v desce i po vypnutí.")],
 s2=("flash", "02", "Nahrání firmwaru", "Stačí počítač s prohlížečem a USB kabel."),
 btn="Nahrát firmware", ver="ESP-Focus " + FW_VER,
 unsupported="Tento prohlížeč nahrávání nepodporuje. Otevřete stránku v Google Chrome nebo Microsoft Edge na počítači.",
 not_allowed="Nahrávání funguje jen přes zabezpečené připojení (https).",
 steps=["Desku ESP32-C3 Super Mini připojte k počítači datovým USB kabelem.",
        "Klikněte na Nahrát firmware a vyberte port desky (USB JTAG/serial debug unit).",
        "Při první instalaci firmwaru políčko Erase device zapněte, při aktualizaci ho nechte vypnuté. Pak klikněte na Next.",
        "Potvrďte instalaci (Install) a počkejte, až se nahrávání dokončí. Pak desku odpojte a znovu připojte."],
 req_h="Co je potřeba vědět",
 req=["Prohlížeč Google Chrome nebo Microsoft Edge na počítači. Z iPhonu ani iPadu to nejde.",
      "Firmware je určený pro desku ESP32-C3 Super Mini. Jiné čipy než ESP32-C3 nahrávání odmítne.",
      "Při aktualizaci bez Erase device zůstane v desce uložená pozice i nastavení. Se zaškrtnutým Erase device se smažou a focuser je potřeba znovu srovnat.",
      "Okno pro nahrávání je jen v angličtině.",
      "Firmware je součástí Alidade a pro osobní použití je zdarma. Pokud máte zájem o komerční využití, kontaktujte nás na {mail}."],
 s3=("wiring", "03", "Zapojení", "Vyberte motor. Firmware pozná variantu při startu podle propojky SEL."),
 tabs=[("stepdir", "NEMA17 + DRV8825"), ("uln", "28BYJ-48 + ULN2003")],
 tab_lbl="Varianta zapojení", hint="Schéma posunete prstem do strany.",
 notes=dict(
   stepdir=["Napětí VCC zvolte podle motoru. Driver DRV8825 potřebuje aspoň 8,2 V.",
            "Pin 5V na shieldu musí být zapojený, jinak driver nepracuje.",
            "Proud driveru nastavte trimrem (Vref). U motoru, který používáme, je to asi 0,35 V.",
            "Rychlosti firmwaru jsou nastavené pro mikrokrok 1/16."],
   uln=["Napětí VCC zvolte podle motoru 28BYJ-48 (5 V nebo 12 V).",
        "Zem zdroje motoru a zem ESP32-C3 musí být společná."]),
 notes_all=["Čidlo SHT40 napájejte z 3V3, ne z 5 V.",
            "Pull-upy 4,7 kΩ zapojte z linek SDA a SCL na 3V3."],
 wiring_after="Okno ostření ukazuje stránka {feat}.",
 links=dict(feat=("features", "Funkce")),
),
"en": dict(
 title="Focuser firmware – Alidade",
 desc="Install the ESP-Focus firmware for a motorised focuser onto an ESP32-C3 Super Mini board right from your browser, without the Arduino IDE.",
 label="Focuser firmware", h1="Focuser firmware", beta="Beta",
 lead="Install the ESP-Focus firmware for a motorised focuser onto an ESP32-C3 Super Mini board right from this page, without the Arduino IDE.",
 n="03",
 s1=("what", "01", "What the firmware does", None),
 shot_alt="The Focuser window in Alidade",
 what=[("proto", "Moonlite protocol", "It is controlled by the focuser window in Alidade (Focuser – ovládání) and by other programs that speak Moonlite, such as INDI."),
       ("motor", "Motor", "Two variants: a 28BYJ-48 motor with a ULN2003 driver, or a NEMA17 stepper through a STEP/DIR driver (DRV8825). We are still fine-tuning both with the ESP32-C3 board."),
       ("drop", "Temperature and dew point", "With the optional SHT40 sensor it reports temperature and humidity. The focuser window calculates the dew point and warns you before the optics dew up."),
       ("mem", "Remembers its position", "The position and settings stay stored in the board even when it is switched off.")],
 s2=("flash", "02", "Installing the firmware", "All you need is a computer with a browser and a USB cable."),
 btn="Install firmware", ver="ESP-Focus " + FW_VER,
 unsupported="This browser cannot install firmware. Please open the page in Google Chrome or Microsoft Edge on a computer.",
 not_allowed="Installing only works over a secure connection (https).",
 steps=["Connect the ESP32-C3 Super Mini board to your computer with a data USB cable.",
        "Click Install firmware and choose the board's port (USB JTAG/serial debug unit).",
        "For the first installation of the firmware, tick Erase device; for an update, leave it unticked. Then click Next.",
        "Confirm the installation (Install) and wait until it finishes. Then unplug the board and plug it in again."],
 req_h="Good to know",
 req=["Google Chrome or Microsoft Edge on a computer. It does not work from an iPhone or iPad.",
      "The firmware is made for the ESP32-C3 Super Mini board. The installer refuses chips other than the ESP32-C3.",
      "When you update without Erase device, the position and settings stored in the board are kept. With Erase device ticked they are deleted and the focuser has to be set up again.",
      "The installation window is in English only.",
      "The firmware is part of Alidade and is free for personal use. If you are interested in commercial use, please contact us at {mail}."],
 s3=("wiring", "03", "Wiring", "Choose your motor. The firmware detects the variant at start-up from the SEL jumper."),
 tabs=[("stepdir", "NEMA17 + DRV8825"), ("uln", "28BYJ-48 + ULN2003")],
 tab_lbl="Wiring variant", hint="Swipe the diagram sideways.",
 notes=dict(
   stepdir=["Choose the VCC voltage to match the motor. The DRV8825 driver needs at least 8.2 V.",
            "The 5V pin on the shield must be connected, otherwise the driver does not work.",
            "Set the driver current with the trimmer (Vref). For the motor we use it is about 0.35 V.",
            "The firmware speeds are set for 1/16 microstepping."],
   uln=["Choose the VCC voltage to match the 28BYJ-48 motor (5 V or 12 V).",
        "The motor supply ground and the ESP32-C3 ground must be common."]),
 notes_all=["Power the SHT40 sensor from 3V3, not from 5 V.",
            "Connect the 4.7 kΩ pull-ups from the SDA and SCL lines to 3V3."],
 wiring_after="The {feat} page shows the focuser window.",
 links=dict(feat=("features", "Features")),
),
}

def top(sec, t):
    key, num, h, intro = sec
    p = f'<p class="muted">{intro}</p>' if intro else ''
    return f'<div class="feat-top"><div><p class="label">{num} / {t["n"]}</p><h2 id="h-{key}">{h}</h2>{p}</div></div>'

def section(sec, t, body):
    return f'''  <section class="feat" id="{sec[0]}" aria-labelledby="h-{sec[0]}">
    {top(sec, t)}
    {body}
  </section>
'''

def card(ic, h, p, cls="card"):
    return f'<div class="{cls}"><span class="ico">{svg(ic)}</span><div><h3>{h}</h3><p>{p}</p></div></div>'

def page(lang, t):
    okno = "focuser-okno-en.png" if lang == "en" else "focuser-okno.png"
    img = os.path.join(PUBLIC, "img", "firmware", okno)   # stejný snímek jako img/features/[en/]focuser.png
    v = hashlib.md5(open(img, "rb").read()).hexdigest()[:8]
    shot = f'<figure class="fw-shot"><img src="/img/firmware/{okno}?v={v}" alt="{t["shot_alt"]}" width="312" height="{835 if lang == "en" else 818}" loading="lazy"></figure>'
    s1 = (f'<div class="fw-what">{shot}<div class="fw-cards">'
          + "".join(card(*c) for c in t["what"]) + '</div></div>')
    steps = '<ol class="dl-list">' + "".join(f"<li>{x}</li>" for x in t["steps"]) + '</ol>'
    req = '<ul class="in-list">' + "".join(f"<li>{x}</li>" for x in t["req"]) + '</ul>'
    req = req.replace("{mail}", '<a href="mailto:info@alidade.info">info@alidade.info</a>')   # až po nbsp(), jinak se rozbije <a href
    btn = (f'<esp-web-install-button manifest="{MANIFEST}">'
           f'<button slot="activate" class="btn-primary">{svg("down")}{t["btn"]}</button>'
           f'<p slot="unsupported" class="fw-warn">{t["unsupported"]}</p>'
           f'<p slot="not-allowed" class="fw-warn">{t["not_allowed"]}</p>'
           f'</esp-web-install-button>')
    s2 = (f'<div class="dl-grid fw-flash"><div class="card card-accent col"><span class="avail fw-ver">{t["ver"]}</span>'
          f'{steps}<div class="fw-btn">{btn}</div></div>'
          f'<div class="card col"><h3>{t["req_h"]}</h3>{req}</div></div>')
    tabs = "".join(f'<button type="button" role="tab" id="tab-{k}" aria-controls="pan-{k}" aria-selected="{"true" if i == 0 else "false"}">{n}</button>'
                   for i, (k, n) in enumerate(t["tabs"]))
    pans = ""
    for k, n in t["tabs"]:
        li = "".join(f"<li>{x}</li>" for x in t["notes"][k] + t["notes_all"])
        pans += (f'<div class="fw-pan" role="tabpanel" id="pan-{k}" aria-labelledby="tab-{k}">'
                 f'<figure class="figure fw-fig">{schema(lang, k)}</figure><p class="fw-hint">{t["hint"]}</p>'
                 f'<ul class="in-list fw-notes">{li}</ul></div>')
    s3 = (f'<div class="fw-tabs" role="tablist" aria-label="{t["tab_lbl"]}">{tabs}</div>{pans}'
          f'<p class="after">{t["wiring_after"]}</p>')
    return head(lang, "firmware", t["title"], t["desc"]) + header(lang, "firmware") + f'''<main class="page dl fw">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <span class="dev">{t["beta"]}</span>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
  </section>
{section(t["s1"], t, s1)}{section(t["s2"], t, s2)}{section(t["s3"], t, s3)}</main>
''' + foot('<script type="module" src="/vendor/esp-web-tools/install-button.js"></script>\n<script src="/firmware.js"></script>\n')

def links(x, lang, L):
    if isinstance(x, str):
        for k, (p, name) in L.items():
            x = x.replace("{" + k + "}", f'<a href="/{lang}/{p}/">{name}</a>')
        return x
    if isinstance(x, (list, tuple)): return type(x)(links(i, lang, L) for i in x)
    if isinstance(x, dict): return {k: links(v, lang, L) for k, v in x.items()}
    return x

if __name__ == "__main__":
    for lang, t in S.items():
        L = t.pop("links")
        if lang == "cs": t = nbsp(t)
        t = links(t, lang, L)
        write(lang, "firmware", page(lang, t))
    print("ok")
