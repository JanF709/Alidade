"""Stránka Stav vývoje / Development status (public/{en,cs}/status/). Texty CS/EN jsou tady, HTML se generuje:
    python3 web/tools/gen_status.py
Fakta podle projektové dokumentace (99-DALSI-KROKY, 15-TEST §1–2, 16-NAP §1, 07-MON, 08-FOTO §5–5a, 10-OST)
a ve shodě se stránkami Funkce, Hardware, Ke stažení a Instalace.
Na web nepatří: interní kusy, verze programů a System Setupu, otisky, testeři, KDE, incidenty, licence SDK,
termíny a čísla přesnosti (RMS pointace apod. — záleží na montáži, Honza 3.12.2026).
Při aktualizaci obsahu změnit i datum UPDATED.
Odkazy v textech jsou zástupné značky {feat} {hw} {dl} {inst} (doplní se až po nbsp())."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_download import SETUP
from common import head, header, foot, nbsp, write, vote_a
from gen_features import I as I_FEAT
from gen_hardware import I as I_HW

I = {**I_HW, **I_FEAT,  # 24px ikony, tah currentColor (sdílené z Funkcí a Hardwaru + vlastní)
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "vnc": '<rect x="2.5" y="4" width="13" height="9" rx="1"/><rect x="11" y="11" width="10.5" height="8" rx="1"/><path d="M6 16v3h3"/>',
 "box": '<path d="M3 7.5L12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5L12 12l9-4.5M12 12v9"/>',
 "key": '<circle cx="8" cy="12" r="4"/><path d="M12 12h9M18 12v3M15 12v2"/>',
 "lang": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 "coords": '<circle cx="12" cy="12" r="8"/><path d="M12 4v16M4 12h16"/><path d="M12 8l2 4-2 4-2-4z"/>',
 "indi": '<rect x="3" y="4" width="18" height="6" rx="1.5"/><rect x="3" y="14" width="18" height="6" rx="1.5"/><path d="M7 7h.01M7 17h.01M11 7h6M11 17h6"/>',
"axis": '<path d="M6.3 8.7A6.6 6.6 0 0 1 8.7 6.3M15.3 6.3a6.6 6.6 0 0 1 2.4 2.4M17.7 15.3a6.6 6.6 0 0 1-2.4 2.4M8.7 17.7a6.6 6.6 0 0 1-2.4-2.4"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3"/><path d="M12 8.5l1 2.5 2.5 1-2.5 1-1 2.5-1-2.5-2.5-1 2.5-1z"/>',
}
def svg(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'

UPDATED = {"cs": "1. 1. 2027", "en": "1 January 2027"}
UPDATED_ISO = "2027-01-01"

# Oddíl: (klíč, číslo, nadpis, úvod, [(podnadpis nebo None, [(ikona, nadpis, text)])])
S = {
"cs": dict(
 title="Stav vývoje – Alidade",
 desc="Co v Alidade už funguje, co ladíme a co chystáme. Poctivý přehled bez termínů a slibů.",
 label="Stav vývoje", h1="Stav vývoje",
 lead="Alidade je ve vývoji. Tady na jednom místě uvidíte, co už funguje, co ještě ladíme a co chystáme. Uvádíme jen to, co jsme sami vyzkoušeli, bez termínů a slibů.",
 upd="Naposledy aktualizováno",
 n="03", tag={"ok": "Ověřeno", "dev": "Ve vývoji", "plan": "Připravujeme"},
 secs=[
  ("works", "01", "Funguje", "Vyzkoušeno na vlastní sestavě s deskou Rock Pi 4A a systémem Armbian Xfce. Podrobnosti najdete na stránkách {feat} a {hw}.", "ok", [
   (None, [
    ("board", "Rock Pi 4A s Armbianem Xfce", "Celou noc řídí sestavu s velkou rezervou výkonu: montáž, pointaci, snímání i vzdálenou plochu."),
    ("mount", "Montáž Sky-Watcher přes EQMod", "Ověřeno na AZ-EQ5 GT připojené USB kabelem do hlavy montáže. Ověřeno i na EQ6 s kabelem EQDIR."),
    ("guide", "Pointace v PHD2", "Korekce jdou do montáže přes INDI, kabel ST4 není potřeba. Pointační kamera QHY5-II-M."),
    ("dither", "Dithering", "Snímač po nastaveném počtu snímků posune pole o pár pixelů a počká, až se pointace ustálí."),
    ("alarm", "Alarmy pointace", "Ztrátu hvězdy ukáže stavový displej na sestavě."),
    ("seq", "Fotoaparáty Canon EOS (CR2)", "Ověřeno na 600D a 1000D. Další těla se soubory CR2 by měla fungovat, zda to tak je, zjistí Průvodce fotoaparátem při vytváření profilu. Expozice v režimu BULB, darky a nepřetržité snímání do STOP."),
    ("mask", "Bahtinov asistent", "Vyhodnotí snímek hvězdy přes Bahtinovovu masku a ukáže odchylku od ohniska."),
    ("star", "Watney", "Plate solving (určení polohy na obloze podle hvězd ve snímku) přímo na desce, bez internetu."),
    ("focus", "Motorové ostření s Ardufocusem", "Ovládání z okna ostření s protokolem Moonlite."),
    ("polar", "PoleMaster", "Polární ustavení kamerou PoleMaster od firmy QHYCCD."),
    ("motor", "Naše jednotka ostření, první verze", "Deska ESP32 (30 pinů), krokový motor 28BYJ-48 s driverem ULN2003 a čidlo teploty a vlhkosti SHT40, které hlídá rosný bod."),
    ("mount", "Ovládání montáže", "Program montáž sám připojí, zjistí rychlost komunikace a nastaví polohu a čas."),
    ("vnc", "Ovládání z tabletu", "Vzdálená plocha přes VNC a hotspot tabletu vydržela celou noc bez výpadku."),
    ("gamepad", "Gamepad 8BitDo Zero 2", "Montáž i ostření ovládané přes Bluetooth."),
    ("flash", "Záloha snímků na USB", "Snímky z noci zkopíruje na flashku, aby šly pohodlně přenést do počítače."),
    ("key", "Registrace desky", "Registrace přes tento web je zdarma, licenci pro desku posíláme e-mailem."),
    ("layers", "Kombinace profilů", "Prokládání snímků z více profilů snímání po kolech, třeba různé časy a ISO pro HDR Měsíce."),
    ("indi", "Novější INDI vedle systémového", "Sada INDI 2.2.3 od Alidade, systémové INDI zůstává jako záložní. Ověřeno na Rock Pi 4 s montáží a pointační kamerou, sadu pro Raspberry Pi 5 ještě testujeme."),
    ("lang", "Anglická verze programů", "Programy Alidade jsou v češtině i angličtině. Pokud v překladu najdete chybu, klidně nám napište na {mail}."),
   ]),
  ]),
  ("tuning", "02", "Ladíme", "Funguje, ale než to označíme za hotové, ještě to ověřujeme.", "dev", [
   (None, [
    ("board", "Raspberry Pi 5 s Raspberry Pi OS", "Instalace i programy Alidade fungují. Ověřujeme zapojení v krabičce, displej, napájení a připojená zařízení."),
    ("box", "Alidade System Setup a balík programů", ("Opakovaně ověřené čistými instalacemi. System Setup je ke stažení na stránce {dl}, balík programů připravujeme. Postup popisuje stránka {inst}." if SETUP["public"] else "Opakovaně ověřené čistými instalacemi. Veřejné vydání připravujeme, pak je najdete na stránce {dl}. Postup popisuje stránka {inst}.")),
    ("target", "Najetí a vycentrování", "Montáž najede na cíl, vyfotí snímek, plate solvingem zjistí, kam skutečně míří, a odchylku opraví. Vyzkoušeno naprázdno, na skutečném cíli pod oblohou zatím ne."),
    ("coords", "Souřadnice v ovládání montáže", "Cíl zadáte v dotykovém ovládání montáže souřadnicemi nebo číslem objektu (M, NGC, IC) a montáž na něj najede. Vyzkoušeno na desce, pod oblohou zatím ne."),
    ("axis", "Polární zarovnání pointační kamerou", "Pól zaměří kamera v pointačním hledáčku, žádná další není potřeba. Program sám pozná hvězdy, najde osu montáže a šipkami ukáže, kterým šroubem a kam otočit. Vyzkoušeno na vypočtené obloze, pod skutečnou zatím ne."),
    ("auto", "Autofokus", "Zaostří podle Bahtinovovy masky nebo podle velikosti hvězd. Vyzkoušený se simulátorem a s motorovým ostřením na stole, pod oblohou zatím ne."),
    ("motor", "Jednotka ostření s ESP32-C3", "Nová verze naší jednotky s firmwarem, který nahrajete ze stránky Firmware focuseru. Pro motor 28BYJ-48 (ULN2003) i silnější NEMA17 (DRV8825), obě varianty ještě ladíme."),
    ("camera", "Novější fotoaparáty Canon (CR3)", "Soubory CR3 novějších těl včetně řady R programy umí. Vyzkoušeli jsme je na vzorových snímcích, se skutečným tělem zatím ne."),
    ("cmos", "Snímač pro astrokamery CMOS", "Snímání chlazenými astrokamerami přes INDI včetně postupného chlazení a zahřátí čipu. Vyzkoušený se simulátorem kamery, se skutečnou kamerou zatím ne."),
   ]),
  ]),
  ("planned", "03", "Chystáme", "Máme jasný záměr, termín zatím neuvádíme.", "plan", [
   (None, [
    ("mount", "Další montáže a ostření", "Přes INDI, podle zájmu. {vote}."),
   ]),
  ]),
 ],
 ask_h="Chybí vám tu něco?",
 ask_p="Pokud potřebujete funkci nebo informaci, kterou na webu nenajdete, napište nám na {mail}.",
 links=dict(feat=("features", "Funkce"), hw=("hardware", "Hardware"), dl=("download", "Ke stažení"), inst=("install", "Instalace")),
),
"en": dict(
 title="Development status – Alidade",
 desc="What already works in Alidade, what we are fine-tuning and what is planned. An honest overview without dates or promises.",
 label="Development status", h1="Development status",
 lead="Alidade is in development. This page shows in one place what already works, what we are still fine-tuning and what is planned. We list only what we have tried ourselves, without dates or promises.",
 upd="Last updated",
 n="03", tag={"ok": "Tested", "dev": "In development", "plan": "Planned"},
 secs=[
  ("works", "01", "Works", "Tested on our own rig with a Rock Pi 4A board and Armbian Xfce. See the {feat} and {hw} pages for details.", "ok", [
   (None, [
    ("board", "Rock Pi 4A with Armbian Xfce", "Runs the rig all night with plenty of performance to spare: mount, guiding, capture and remote desktop."),
    ("mount", "Sky-Watcher mount via EQMod", "Tested on an AZ-EQ5 GT connected by USB cable to the mount head. Also tested on an EQ6 with an EQDIR cable."),
    ("guide", "Guiding in PHD2", "Corrections go to the mount over INDI; no ST4 cable needed. Guide camera QHY5-II-M."),
    ("dither", "Dithering", "After a set number of frames the capture program shifts the field by a few pixels and waits for guiding to settle."),
    ("alarm", "Guiding alarms", "A lost star is shown on the status display on the rig."),
    ("seq", "Canon EOS cameras (CR2)", "Tested on the 600D and 1000D. Other bodies with CR2 files should work; the camera wizard checks this when it creates the profile. BULB exposures, darks and continuous capture until STOP."),
    ("mask", "Bahtinov assistant", "Analyses a star frame taken through a Bahtinov mask and shows how far it is from focus."),
    ("star", "Watney", "Plate solving (working out where the telescope points from the stars in a frame) right on the board, without internet."),
    ("focus", "Motor focuser with Ardufocus", "Controlled from the focuser window using the Moonlite protocol."),
    ("polar", "PoleMaster", "Polar alignment with the PoleMaster camera from QHYCCD."),
    ("motor", "Our focuser unit, first version", "An ESP32 board (30 pins), a 28BYJ-48 stepper motor with a ULN2003 driver and an SHT40 temperature and humidity sensor that watches the dew point."),
    ("mount", "Mount control", "The program connects the mount itself, detects the baud rate and sets location and time."),
    ("vnc", "Control from a tablet", "Remote desktop over VNC and the tablet's hotspot ran all night without dropping out."),
    ("gamepad", "8BitDo Zero 2 gamepad", "Mount and focuser controlled over Bluetooth."),
    ("flash", "Frame backup to USB", "Copies the night\'s frames to a USB stick so you can easily move them to a computer."),
    ("key", "Board registration", "Registration through this website is free; we email the licence for your board."),
    ("layers", "Profile combinations", "Interleaving frames from several capture profiles in rounds, for example different exposures and ISO for a lunar HDR."),
    ("indi", "Newer INDI alongside the system one", "Alidade's INDI 2.2.3 set, with the system INDI kept as a fallback. Tested on the Rock Pi 4 with the mount and the guide camera; the set for Raspberry Pi 5 is still being tested."),
    ("lang", "English version of the programs", "The Alidade programs are available in Czech and English. If you find a translation error, feel free to write to us at {mail}."),
   ]),
  ]),
  ("tuning", "02", "Fine-tuning", "It works, but we are still testing it before we call it done.", "dev", [
   (None, [
    ("board", "Raspberry Pi 5 with Raspberry Pi OS", "Installation and the Alidade programs work. We are testing wiring in the enclosure, the display, power and connected devices."),
    ("box", "Alidade System Setup and program package", ("Repeatedly tested with clean installations. System Setup is available on the {dl} page; the program package is in preparation. The {inst} page describes the steps." if SETUP["public"] else "Repeatedly tested with clean installations. We are preparing the public release; it will then be on the {dl} page. The {inst} page describes the steps.")),
    ("target", "Slew and centre", "The mount slews to the target, takes a frame, uses plate solving to find where it really points and corrects the offset. Tested without a sky; not yet on a real target under the sky."),
    ("coords", "Coordinates in mount control", "Enter the target in the touch mount control by coordinates or by object number (M, NGC, IC) and the mount slews to it. Tested on the board; not yet under the sky."),
    ("axis", "Polar alignment with the guide camera", "The camera on your guide scope finds the pole; no extra camera is needed. The program recognises the stars, finds the mount axis and shows with arrows which bolt to turn and which way. Tested on a simulated sky; not yet under the real one."),
    ("auto", "Autofocus", "Focuses using a Bahtinov mask or star size. Tested with a simulator and with the motor focuser on the bench; not yet under the sky."),
    ("motor", "Focuser unit with ESP32-C3", "A new version of our unit, with firmware you can install from the Focuser firmware page. For the 28BYJ-48 motor (ULN2003) and the stronger NEMA17 (DRV8825); we are still fine-tuning both."),
    ("camera", "Newer Canon cameras (CR3)", "The programs handle CR3 files from newer bodies, including the R series. Tested on sample frames; not yet with a real body."),
    ("cmos", "Capture program for CMOS astro cameras", "Capture with cooled astro cameras over INDI, including gradual cooling and warming of the sensor. Tested with a camera simulator; not yet with a real camera."),
   ]),
  ]),
  ("planned", "03", "Planned", "We have a clear intention, but no date yet.", "plan", [
   (None, [
    ("mount", "More mounts and focusers", "Through INDI, depending on interest. {vote}."),
   ]),
  ]),
 ],
 ask_h="Missing something?",
 ask_p="If you need a feature or information you cannot find on the website, write to us at {mail}.",
 links=dict(feat=("features", "Features"), hw=("hardware", "Hardware"), dl=("download", "Download"), inst=("install", "Installation")),
),
}

BADGE = {"ok": "avail", "dev": "dev", "plan": "dev"}

def card(ic, h, p, st, t):
    cls = "card card-accent" if st == "ok" else "card"
    return (f'<div class="{cls}"><span class="ico">{svg(ic)}</span><div>'
            f'<span class="{BADGE[st]}">{t["tag"][st]}</span><h3>{h}</h3><p>{p}</p></div></div>')

def section(sec, t):
    key, num, h, intro, st, groups = sec
    body = ""
    for sub, cards in groups:
        if sub: body += f'<h3 class="sub-h">{sub}</h3>'
        body += '<div class="hw-grid">' + "".join(card(ic, hh, p, st, t) for ic, hh, p in cards) + '</div>'
    return f'''  <section class="feat dv-sec" id="{key}" aria-labelledby="h-{key}">
    <div class="feat-top"><div><p class="label">{num} / {t["n"]}</p><h2 id="h-{key}">{h}</h2><p class="muted">{intro}</p></div></div>
    {body}
  </section>
'''

def page(lang, t):
    html = head(lang, "status", t["title"], t["desc"]) + header(lang, "status") + f'''<main class="page dv">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <p class="dv-upd"><span class="ico">{svg("clock")}</span><span>{t["upd"]}: <time datetime="{UPDATED_ISO}">{UPDATED[lang]}</time></span></p>
  </section>
{"".join(section(s, t) for s in t["secs"])}  <section class="section dv-ask">
    <div class="card card-accent"><span class="ico">{svg("mail")}</span><div><h3>{t["ask_h"]}</h3><p>{t["ask_p"].replace("{mail}", '<a href="mailto:info@alidade.info">info@alidade.info</a>')}</p></div></div>
  </section>
</main>
''' + foot()
    for k, (p, n) in t["links"].items():
        html = html.replace("{" + k + "}", f'<a href="/{lang}/{p}/">{n}</a>')
    html = html.replace("{mail}", '<a href="mailto:info@alidade.info">info@alidade.info</a>')
    html = html.replace("{vote}", vote_a(lang))
    return html

def keep(x):
    """Názvy desek a zařízení nelámat."""
    if isinstance(x, str):
        for a in ("Pi 5", "Pi 4A", "EOS 600D", "EOS 1000D", "Zero 2", "AZ-EQ5 GT", "QHY5-II-M"):
            x = x.replace(a, a.replace(" ", " "))
        return x.replace("Sky-Watcher", '<span class="nw">Sky-Watcher</span>')
    if isinstance(x, (list, tuple)): return type(x)(keep(i) for i in x)
    if isinstance(x, dict): return {k: keep(v) for k, v in x.items()}
    return x

if __name__ == "__main__":
    S["cs"] = nbsp(S["cs"])
    S = {k: keep(v) for k, v in S.items()}
    for lang, t in S.items():
        write(lang, "status", page(lang, t))
    print("ok")
