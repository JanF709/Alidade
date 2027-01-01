"""Stránka Hardware (public/{en,cs}/hardware/). Texty CS/EN jsou tady, HTML se generuje:
    python3 web/tools/gen_hardware.py
Obrázky v kartách jsou schematické ilustrace z hw_illus.py (desky i zařízení, jednotný vzhled).
Vlastní fotka public/img/hardware/<klíč>.jpg|png by se použila jen u karty bez ilustrace.
Na fotkách nezveřejňovat lidi ani osobní údaje."""
import os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import head, header, foot, nbsp, write, PUBLIC, vote_a
from hw_illus import ILL   # ilustrace zařízení (mají přednost před fotkou)

IMG = os.path.join(PUBLIC, "img", "hardware")

I = {  # 24px ikony, tah currentColor
 "board": '<rect x="4" y="5" width="16" height="14" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M7 2v3M12 2v3M17 2v3M7 19v3M12 19v3M17 19v3"/>',
 "rig": '<path d="M7 21l5-8 5 8M12 13V9"/><rect x="6" y="3" width="13" height="4" rx="2" transform="rotate(-20 12 5)"/><rect x="15" y="12" width="6" height="5" rx="1"/>',
 "disk": '<rect x="3" y="7" width="18" height="10" rx="2"/><path d="M7 12h6M17 12h.01"/>',
 "ram": '<rect x="3" y="7" width="18" height="9" rx="1.5"/><path d="M7 16v3M11 16v3M15 16v3M7 10.5h2M11 10.5h2M15 10.5h2"/>',
 "power": '<rect x="3" y="8" width="18" height="11" rx="2"/><path d="M7 8V6M17 8V6M7 13.5h3M15 12v3M13.5 13.5h3"/>',
 "clock": '<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>',
 "mount": '<path d="M7 21l5-8 5 8M12 13V9"/><rect x="6" y="3" width="13" height="4" rx="2" transform="rotate(-20 12 5)"/>',
 "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 "raw": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h4"/>',
 "guide": '<circle cx="12" cy="12" r="7"/><path d="M12 2v6M12 16v6M2 12h6M16 12h6"/><circle cx="12" cy="12" r="1"/>',
 "focus": '<path d="M4 8V4h4M20 8V4h-4M4 16v4h4M20 16v4h-4"/><circle cx="12" cy="12" r="3"/>',
 "drop": '<path d="M12 3c3.5 4.5 6 7.6 6 11a6 6 0 0 1-12 0c0-3.4 2.5-6.5 6-11z"/>',
 "motor": '<circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="2"/><path d="M12 5v2M12 17v2M5 12h2M17 12h2"/>',
 "polar": '<circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16"/><circle cx="12" cy="9" r="1.3"/>',
 "gamepad": '<path d="M7 8h10a4 4 0 0 1 4 4v1a3 3 0 0 1-5.4 1.8L14 13h-4l-1.6 1.8A3 3 0 0 1 3 13v-1a4 4 0 0 1 4-4z"/><path d="M7 10.5v3M5.5 12h3"/><circle cx="16" cy="11" r=".6"/><circle cx="18" cy="13" r=".6"/>',
 "oled": '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M6 10h3M10 10h3M14 10h3M6 14h8"/>',
 "wifi": '<path d="M2.5 9a14 14 0 0 1 19 0M5.5 12.5a9.5 9.5 0 0 1 13 0M8.5 16a5 5 0 0 1 7 0"/><circle cx="12" cy="19" r="1"/>',
 "cmos": '<rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3"/>',
 "usb3": '<path d="M12 21V5M12 5l-3 3M12 5l3 3M12 16l-5-3V10M12 14l5-3V8"/><circle cx="12" cy="21" r="1"/>',
 "hub": '<rect x="3" y="9" width="18" height="7" rx="2"/><path d="M7 9V6M12 9V6M17 9V6M12 16v4"/>',
 "nowifi": '<path d="M5.5 12.5a9.5 9.5 0 0 1 13 0M8.5 16a5 5 0 0 1 7 0"/><circle cx="12" cy="19" r="1"/><path d="M3 3l18 18"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.2"/>',
 "no": '<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>',
 "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
 "prev": '<path d="M15 5l-7 7 7 7"/>', "next": '<path d="M9 5l7 7-7 7"/>',
}
def svg(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'

# Karta galerie: (klíč fotky, ikona, nadpis, text, ve_vyvoji)
# Malá karta: (ikona, nadpis, text, zvýrazněná)
S = {
"cs": dict(
 title="Hardware – Alidade",
 desc="Co Alidade potřebuje: malý řídicí počítač přímo na dalekohledu, podporovaná zařízení a jejich zapojení.",
 label="Hardware", h1="Co Alidade potřebuje",
 lead="Místo notebooku na stolku stačí malý počítač připevněný přímo na dalekohledu. Zařízení k němu vedou krátké kabely a celou sestavu ovládáte z tabletu nebo telefonu.",
 note="Vše na této stránce jsme ověřili na vlastní sestavě. Co teprve zkoušíme, má štítek Ve vývoji. Stránku průběžně doplňujeme.",
 dev="Ve vývoji", prev="Předchozí", next="Další", n="05",
 s1=("pc", "01", "Řídicí počítač", "Jednodeskový počítač s Linuxem, uložený v krabičce na montáži.", [
   ("rockpi", "board", "Rock Pi 4A", "Doporučená a ověřená deska. Systém Armbian Xfce běží z modulu eMMC, snímky se ukládají na disk NVMe.\n\nRock Pi 4A nemá vestavěnou WiFi ani Bluetooth, obojí řeší malé USB moduly.", False),
   ("rpi5", "board", "Raspberry Pi 5", "Systém Raspberry Pi OS (64bit). Instalace i programy Alidade už fungují, zapojení v krabičce, displej a napájení teprve ověřujeme.\n\nVestavěná WiFi může být v kovové krabičce stíněná, pak pomůže USB modul.", True),
 ]),
 small=[
   ("disk", "Systémový disk a paměť", "Rock Pi 4A: modul eMMC, Raspberry Pi 5: SD karta nebo SSD. Nejméně 32\u00a0GB, raději značková karta. Paměť 4\u00a0GB stačí s rezervou.", False),
   ("disk", "Disk na snímky", "Doporučujeme disk NVMe. Rock Pi 4A má slot M.2 přímo na desce, Raspberry Pi 5 potřebuje rozšiřující desku (HAT).\n\nS Rock Pi 4A je ověřený Patriot P320. Patriot P310 není podporován: způsobuje zamrznutí systému, které vede k nucenému restartu desky. Jiný disk před použitím vyzkoušejte.", False),
   ("power", "Napájení", "Rock Pi napájíme z autobaterie přes měnič na 9 V do USB-C. Raspberry Pi 5 potřebuje 5 V s velkým odběrem, tedy jiný měnič, třeba ve formě rozšiřující desky (HAT).", False),
   ("clock", "Hodiny s baterií (RTC)", "Bez internetu zajišťuje správný čas jen baterie hodin. Se špatným časem montáž najede mimo cíl. Rock Pi 4A: článek CR2032. Raspberry Pi 5: s nabíjecím článkem jde zapnout nabíjení, s běžným ho nechte vypnuté (program RTC kontrola).", False),
 ],
 sbox=("box", "02", "Krabička", "Jak může hotový počítač na montáži vypadat.",
   "Návrh", "Rock Pi 4A s diskem NVMe v hliníkové krabičce Hammond 1455N1602. Čela navrhujeme pro 3D tisk.\n\nRozměry: zhruba 106 × 56 × 166 mm (šířka × výška × délka) i s čely. S vyčnívajícími konektory je délka asi 180 mm.\n\nVpředu je displej OLED, síť, USB, vypínač a vstup napájení. Vzadu konektory GX12, ze kterých napájíte zařízení na montáži. Uvnitř je i měnič napětí pro Rock Pi a ventilátor. Krabičku teprve stavíme, návrh se ještě může změnit.",
   ("Krabička zepředu", "Krabička zezadu s konektory GX12", "Uvnitř: Rock Pi 4A s chladičem, měnič napětí a ventilátor")),
 s2=("devices", "03", "Podporovaná zařízení", "Co jsme vyzkoušeli pod oblohou a co připravujeme.", [
   ("montaz", "mount", "Montáže Sky-Watcher", "Ovladač EQMod, připojení USB kabelem do hlavy montáže nebo kabelem EQMOD (EQDIR, TTL 5 V, ne RS-232), bez ručního ovladače. Rychlost komunikace program zjistí sám.\n\nOvěřeno na AZ-EQ5 GT (USB v hlavě montáže) a EQ6 (kabel EQDIR).", False),
   ("canon", "camera", "Fotoaparáty Canon EOS", "Snímač Alidade ovládá fotoaparát přímo, bez INDI. Pro každé tělo vytvoří profil Průvodce fotoaparátem.\n\nPodporu souborů CR3 novějších těl včetně řady R připravujeme, zatím je vyzkoušená na vzorových snímcích. Pokud jste majitelem těla s CR3, dejte nám vědět.", False),
   ("pointace", "guide", "Pointační kamera a PHD2", "Pointace běží v PHD2 s kamerami, které podporuje INDI. Ověřili jsme ji s kamerou QHY5-II-M.\n\nKorekce jdou do montáže přes INDI, kabel ST4 není potřeba.", False),
   ("focuser", "focus", "Motorové ostření", "Ostření s protokolem Moonlite, ovládané z okna ostření nebo gamepadem. Ověřeno s Ardufocusem (Arduino Nano) a s první verzí naší jednotky: deska ESP32 (30 pinů), krokový motor 28BYJ-48 a čidlo teploty a vlhkosti SHT40. Pozici si pamatuje i po vypnutí a hlídá rosný bod.\n\nNovou verzi s deskou ESP32-C3, i pro silnější motor NEMA17, ladíme. Firmware pro ni je na stránce Firmware focuseru.", False),
   ("polemaster", "polar", "PoleMaster", "Kamera pro polární ustavení od firmy QHYCCD. Program pro ni nainstaluje System Setup jako volitelnou součást.", False),
   ("gamepad", "gamepad", "Gamepad 8BitDo Zero 2", "Malý ovladač pro montáž i ostření, připojený přes Bluetooth. K Rock Pi 4A přes USB Bluetooth adaptér zapojený v hubu.", False),
   ("oled", "oled", "Stavový displej OLED", "Displej SSD1306 s rozlišením 128\u00a0×\u00a064\u00a0bodů na sběrnici I2C, připojený na konektor desky. Ukazuje stav sestavy, i když se nikdo nedívá na tablet.", False),
   ("wifi", "wifi", "USB WiFi modul", "Ověřený je TP-Link Archer T3U: umí pásmo 5\u00a0GHz i vlastní síť desky. Modul musí mít ovladač přímo v systému, nic se neinstaluje.", False),
   ("cmos", "cmos", "Astrokamery CMOS", "Chlazené astrokamery přes INDI. Snímač pro ně je ve vývoji, zatím jsme ho zkoušeli jen se simulátorem kamery, ne se skutečnou kamerou.", True),
 ]),
 vote_note="Podporujeme montáže Sky-Watcher přes ovladač EQMod a ostření s protokolem Moonlite. Používáte jiné zařízení? {vote}.",
 s3=("wiring", "04", "Zapojení", "Zde je doporučené zapojení."),
 dia=dict(bat="Autobaterie", board1="Rock Pi 4A", board2="Raspberry Pi 5", cam="Fotoaparát", mount="Montáž", hub="Napájený USB hub",
          guide="Pointační kamera", foc="Ostření", pm="PoleMaster", wifi="WiFi modul", tab="Tablet / telefon", oled="Displej OLED",
          nvme="Disk NVMe", gp="pro gamepad", bt="Bluetooth adaptér", pwr="napájení"),
 cap="Doporučené zapojení: fotoaparát a montáž v USB3, napájený hub a WiFi modul v USB2. Displej je na sběrnici I2C, disk NVMe ve slotu M.2.",
 rules=[
   ("tag", "Port si vybíráte sami", "Průvodce připojením zařízení pozná montáž, ostření i kamery podle sériového čísla nebo výrobce, ne podle portu. Programy je najdou pod stejným jménem, ať je zapojíte kamkoli.", False),
   ("usb3", "Fotoaparát a montáž do USB3", "Fotoaparát v USB3 rychleji přenáší snímky. Montáž doporučujeme zapojit přímo do desky.", False),
   ("hub", "Ostatní do napájeného hubu", "Pointační kamera, ostření, PoleMaster a Bluetooth adaptér pro gamepad. Hub bez vlastního napájení nestačí: napětí na USB klesne a zařízení vypadávají.", False),
   ("nowifi", "Výjimka: WiFi modul přímo do USB2", "Tady na portu opravdu záleží. V USB3 ho ruší provoz na sběrnici a spojení slábne v pásmu 2,4 i 5\u00a0GHz. Do hubu ho nedávejte, aby se k desce šlo připojit, i když hub nenaběhne.", "warn"),
 ],
 s4=("not-needed", "05", "Co nepotřebujete", "Sestava s Alidade je menší a levnější, než možná čekáte."),
 nots=[
   ("no", "Notebook ani licenci Windows", "Řídicí počítač je malá deska se svobodným systémem Linux.", False),
   ("no", "Dlouhé kabely", "Deska je přímo na dalekohledu. Ovládáte ji z tabletu nebo telefonu přes WiFi.", False),
   ("no", "Kabel ST4", "Pointační korekce posílá PHD2 do montáže přes INDI.", False),
   ("no", "Ruční ovladač montáže", "Montáž Sky-Watcher se připojí přímo: USB kabelem do hlavy, nebo kabelem EQMOD, kde port USB chybí. Kdyby vám ruční ovladač přesto chyběl, můžete použít gamepad.", False),
   ("no", "Internet v terénu", "Plate solving (určení polohy na obloze podle hvězd ve snímku) i vzdálená plocha fungují v místní síti bez internetu. Když nejste v dosahu žádné známé sítě, deska spustí vlastní WiFi síť a tablet se připojí k ní. Stačí ve WiFi profilech zapnout hlídač WiFi.", False),
   ("no", "Monitor a klávesnici", "Jen při instalaci. Potom desku ovládáte přes vzdálenou plochu (VNC).", False),
 ],
),
"en": dict(
 title="Hardware – Alidade",
 desc="What Alidade needs: a small control computer right on the telescope, supported devices and how to connect them.",
 label="Hardware", h1="What Alidade needs",
 lead="Instead of a laptop on a table, a small computer mounted right on the telescope is all it takes. Short cables run to the devices, and you control the whole rig from a tablet or phone.",
 note="Everything on this page has been tested on our own rig. Anything still being tried carries an In development label. We keep adding to this page.",
 dev="In development", prev="Previous", next="Next", n="05",
 s1=("pc", "01", "Control computer", "A single-board computer running Linux, in a case on the mount.", [
   ("rockpi", "board", "Rock Pi 4A", "The recommended and tested board. Armbian Xfce runs from an eMMC module, and frames are saved to an NVMe drive.\n\nRock Pi 4A has no built-in Wi-Fi or Bluetooth; small USB adapters handle both.", False),
   ("rpi5", "board", "Raspberry Pi 5", "Raspberry Pi OS (64-bit). Installation and the Alidade programs already work; mounting in a case, the display and power are still being tested.\n\nBuilt-in Wi-Fi can be shielded by a metal case; a USB adapter then helps.", True),
 ]),
 small=[
   ("disk", "System drive and memory", "Rock Pi 4A: eMMC module, Raspberry Pi 5: SD card or SSD. At least 32\u00a0GB, preferably a brand-name card. 4\u00a0GB of memory is plenty.", False),
   ("disk", "Drive for frames", "We recommend an NVMe drive. Rock Pi 4A has an M.2 slot on the board; Raspberry Pi 5 needs an expansion board (HAT).\n\nThe Patriot P320 is tested with Rock Pi 4A. The Patriot P310 is not supported: it freezes the system and forces a restart of the board. Test any other drive before relying on it.", False),
   ("power", "Power", "We power the Rock Pi from a car battery through a 9 V converter into USB-C. Raspberry Pi 5 needs 5 V at a high current, so a different converter, for example as an expansion board (HAT).", False),
   ("clock", "Battery-backed clock (RTC)", "Without internet, only the clock battery ensures the correct time. With the wrong time, the mount misses the target. Rock Pi 4A: CR2032 cell. Raspberry Pi 5: with a rechargeable cell you can turn charging on, with an ordinary one keep it off (RTC check program).", False),
 ],
 sbox=("box", "02", "Enclosure", "What the finished computer on the mount can look like.",
   "Design", "Rock Pi 4A with an NVMe drive in a Hammond 1455N1602 aluminium enclosure. We design the end panels for 3D printing.\n\nDimensions: about 106 × 56 × 166 mm (width × height × length) including the end panels. With the protruding connectors, the length is about 180 mm.\n\nThe front has an OLED display, network, USB, a power switch and the power input. The back has GX12 connectors that power the devices on the mount. Inside, there is also a voltage converter for the Rock Pi and a fan. We are still building the enclosure, so the design may change.",
   ("Enclosure from the front", "Enclosure from the back with GX12 connectors", "Inside: Rock Pi 4A with a heatsink, a voltage converter and a fan")),
 s2=("devices", "03", "Supported devices", "What we have tested under the sky and what is in preparation.", [
   ("montaz", "mount", "Sky-Watcher mounts", "The EQMod driver, connected by a USB cable into the mount head or by an EQMOD cable (EQDIR, 5 V TTL, not RS-232), no hand controller. The program detects the baud rate itself.\n\nTested on the AZ-EQ5 GT (USB in the mount head) and the EQ6 (EQDIR cable).", False),
   ("canon", "camera", "Canon EOS cameras", "The Alidade capture program drives the camera directly, without INDI. The camera wizard creates a profile for each body.\n\nSupport for CR3 files from newer bodies, including the R series, is in preparation and so far tested on sample frames. If you own a body that shoots CR3, let us know.", False),
   ("pointace", "guide", "Guide camera and PHD2", "Guiding runs in PHD2 with cameras supported by INDI. We have tested it with a QHY5-II-M.\n\nCorrections go to the mount via INDI, so no ST4 cable is needed.", False),
   ("focuser", "focus", "Motorised focusing", "Focusers using the Moonlite protocol, driven from the focuser window or the gamepad. Tested with Ardufocus (Arduino Nano) and with the first version of our own controller: an ESP32 board (30 pins), a 28BYJ-48 stepper motor and an SHT40 temperature and humidity sensor. It remembers its position after power-off and watches the dew point.\n\nWe are fine-tuning a new version with an ESP32-C3 board, also for the stronger NEMA17 motor. Its firmware is on the Focuser firmware page.", False),
   ("polemaster", "polar", "PoleMaster", "The polar alignment camera from QHYCCD. System Setup installs its program as an optional component.", False),
   ("gamepad", "gamepad", "8BitDo Zero 2 gamepad", "A small controller for the mount and focuser, connected over Bluetooth. On Rock Pi 4A via a USB Bluetooth adapter plugged into the hub.", False),
   ("oled", "oled", "OLED status display", "An SSD1306 display, 128\u00a0×\u00a064\u00a0pixels, on the I2C bus, connected to the board header. It shows the rig status even when nobody is looking at the tablet.", False),
   ("wifi", "wifi", "USB Wi-Fi adapter", "The TP-Link Archer T3U is tested: it supports 5\u00a0GHz and the board's own network. The adapter must have its driver built into the system; nothing gets installed.", False),
   ("cmos", "cmos", "CMOS astro cameras", "Cooled astro cameras via INDI. The capture program for them is in development; so far we have only tested it with a camera simulator, not with a real camera.", True),
 ]),
 vote_note="We support Sky-Watcher mounts through the EQMod driver and focusers using the Moonlite protocol. Using a different device? {vote}.",
 s3=("wiring", "04", "Connections", "Here is the recommended layout."),
 dia=dict(bat="Car battery", board1="Rock Pi 4A", board2="Raspberry Pi 5", cam="Camera", mount="Mount", hub="Powered USB hub",
          guide="Guide camera", foc="Focuser", pm="PoleMaster", wifi="Wi-Fi adapter", tab="Tablet / phone", oled="OLED display",
          nvme="NVMe drive", gp="for the gamepad", bt="Bluetooth adapter", pwr="power"),
 cap="Recommended layout: camera and mount in USB3, powered hub and Wi-Fi adapter in USB2. The display is on the I2C bus, the NVMe drive in the M.2 slot.",
 rules=[
   ("tag", "You choose the port", "The device connection wizard recognises the mount, focuser and cameras by serial number or manufacturer, not by port. Programs find them under the same name wherever you plug them in.", False),
   ("usb3", "Camera and mount into USB3", "In USB3 the camera transfers frames faster. We recommend plugging the mount straight into the board.", False),
   ("hub", "Everything else into a powered hub", "The guide camera, focuser, PoleMaster and the Bluetooth adapter for the gamepad. A hub without its own power supply is not enough: the USB voltage drops and devices disconnect.", False),
   ("nowifi", "Exception: Wi-Fi adapter straight into USB2", "Here the port really matters. In USB3, bus traffic interferes and the link weakens on both 2.4 and 5\u00a0GHz. Keep it out of the hub, so you can still reach the board if the hub fails to start.", "warn"),
 ],
 s4=("not-needed", "05", "What you don't need", "A rig with Alidade is smaller and cheaper than you might expect."),
 nots=[
   ("no", "A laptop or a Windows licence", "The control computer is a small board running free Linux.", False),
   ("no", "Long cables", "The board sits right on the telescope. You control it from a tablet or phone over Wi-Fi.", False),
   ("no", "An ST4 cable", "PHD2 sends guiding corrections to the mount via INDI.", False),
   ("no", "A mount hand controller", "A Sky-Watcher mount connects directly: by USB cable into the head, or by an EQMOD cable where there is no USB port. If you still miss a hand controller, you can use the gamepad.", False),
   ("no", "Internet in the field", "Plate solving (finding the sky position from the stars in a frame) and the remote desktop work on the local network without internet. When no known network is in range, the board starts its own Wi-Fi network and the tablet connects to it. Just turn on the Wi-Fi watchdog in the Wi-Fi profiles.", False),
   ("no", "A monitor and keyboard", "Only for installation. After that you use the board over remote desktop (VNC).", False),
 ],
),
}

def photo(key):
    for ext in ("jpg", "png", "webp"):
        p = os.path.join(IMG, f"{key}.{ext}")
        if os.path.exists(p):
            v = hashlib.md5(open(p, "rb").read()).hexdigest()[:8]   # nová fotka = nová adresa
            return f"/img/hardware/{key}.{ext}?v={v}"
    return None

def fcard(c, t):
    key, ic, h, txt, dev = c
    src = photo(key)
    if key in ILL:
        shot = f'<div class="shot ill"><svg viewBox="0 0 240 150" aria-hidden="true">{ILL[key]}</svg></div>'
    elif src:   # vlastní fotka (zatím žádná), vyplní kartu
        shot = f'<a class="shot zoom photo" href="{src}"><img src="{src}" alt="{h}" loading="lazy"></a>'
    else:
        shot = f'<div class="shot ph">{svg(ic)}</div>'
    badge = f'<span class="dev">{t["dev"]}</span>' if dev else ''
    ps = "".join(f"<p>{x}</p>" for x in txt.split("\n\n"))
    return f'<article class="fcard">{shot}<div class="body">{badge}<h3>{h}</h3>{ps}</div></article>'

def scard(c):
    ic, h, txt, acc = c
    cls = {True: "card card-accent", "warn": "card card-warn"}.get(acc, "card")
    return f'<div class="{cls}"><span class="ico">{svg(ic)}</span><div><h3>{h}</h3><p>{txt}</p></div></div>'

def top(sec, t, nav):
    key, num, h, intro = sec[:4]
    g = (f'<div class="g-nav"><button class="g-prev" type="button" aria-label="{t["prev"]}">{svg("prev")}</button>'
         f'<button class="g-next" type="button" aria-label="{t["next"]}">{svg("next")}</button></div>') if nav else ''
    return f'''<div class="feat-top">
      <div><p class="label">{num} / {t["n"]}</p><h2 id="h-{key}">{h}</h2><p class="muted">{intro}</p></div>
      {g}
    </div>'''

def gallery(sec, t, after=""):
    key, cards = sec[0], sec[4]
    return f'''  <section class="feat gallery" id="{key}" aria-labelledby="h-{key}">
    {top(sec, t, True)}
    <div class="track{' two' if len(cards) == 2 else ''}" tabindex="0" aria-label="{sec[2]}">
      {"".join(fcard(c, t) for c in cards)}
    </div>{after}
  </section>
'''

def boxsec(sec, t):
    key, num, h, intro, badge, txt, alts = sec
    def img(n, a, cls):
        p = os.path.join(IMG, f"krabicka-{n}.webp")
        v = hashlib.md5(open(p, "rb").read()).hexdigest()[:8]
        src = f"/img/hardware/krabicka-{n}.webp?v={v}"
        return f'<a class="zoom bx-shot {cls}" href="{src}"><img src="{src}" alt="{a}" loading="lazy"></a>'
    ps = "".join(f"<p>{x}</p>" for x in txt.split("\n\n"))
    return f'''  <section class="feat" id="{key}" aria-labelledby="h-{key}">
    {top(sec, t, False)}
    <div class="bx-grid">
      {img("predni", alts[0], "bx-main")}{img("zadni", alts[1], "")}{img("vnitrek", alts[2], "")}
    </div>
    <div class="card bx-text"><div><span class="dev">{badge}</span>{ps}</div></div>
  </section>
'''

def grid(cards):
    return f'<div class="hw-grid cols-2">{"".join(scard(c) for c in cards)}</div>'

def diagram(d):
    """Schéma zapojení 960 × 430: deska uprostřed, vlevo USB3, vpravo USB2 (hub, WiFi), dole I2C a M.2."""
    def box(x, y, w, h, txt, cls="box", sub=None):
        s = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/>'
        if sub:
            s += f'<text x="{x+w/2}" y="{y+h/2-3}" text-anchor="middle">{txt}</text><text x="{x+w/2}" y="{y+h/2+15}" text-anchor="middle" class="sub">{sub}</text>'
        else:
            s += f'<text x="{x+w/2}" y="{y+h/2+5}" text-anchor="middle">{txt}</text>'
        return s
    def port(x, y, txt, anchor="middle"):
        return f'<text class="port" x="{x}" y="{y}" text-anchor="{anchor}">{txt}</text>'
    o = []
    # napájení
    o.append(box(400, 20, 160, 40, d["bat"]))
    o.append('<path class="ln" d="M480 60v70"/>')
    o.append('<path class="ln" d="M560 40h155v80"/>')
    o.append(port(488, 100, d["pwr"], "start"))
    # deska
    o.append('<rect class="box-a" x="380" y="130" width="200" height="150" rx="10"/>')
    o.append('<rect class="hl" x="456" y="168" width="48" height="48" rx="6" opacity=".3"/>')
    o.append(f'<text class="t" x="480" y="244" text-anchor="middle">{d["board1"]}</text>')
    o.append(f'<text x="480" y="266" text-anchor="middle" class="sub">{d["board2"]}</text>')
    # vlevo USB3
    for i, (name, y) in enumerate([(d["cam"], 165), (d["mount"], 235)]):
        o.append(f'<path class="ln-a" d="M380 {y}H210"/>')
        o.append(port(295, y - 8, f"USB3 · {i+1}"))
        o.append(box(40, y - 20, 170, 40, name))
    # gamepad přes Bluetooth
    # vpravo USB2: hub
    o.append('<path class="ln-a" d="M580 165H640"/>')
    o.append(port(610, 157, "USB2"))
    o.append(box(640, 120, 150, 50, d["hub"]))
    for name, y in [(d["guide"], 50), (d["foc"], 100), (d["pm"], 150)]:
        o.append(f'<path class="ln" d="M790 145C803 145 803 {y} 816 {y}"/>')
        o.append(box(816, y - 18, 136, 36, name))
    o.append('<path class="ln" d="M790 145C803 145 803 208 816 208"/>')
    o.append(box(816, 185, 136, 46, d["bt"], "box", d["gp"]))
    # vpravo USB2: WiFi
    o.append('<path class="ln-w" d="M580 245H715V300"/>')
    o.append(port(610, 237, "USB2").replace('class="port"', 'class="port warn-t"'))
    o.append(box(640, 300, 150, 40, d["wifi"], "box-w"))
    o.append('<path class="ln-a" d="M812 312c6 6 6 16 0 22M824 304c11 11 11 27 0 38M836 296c16 16 16 38 0 54"/>')
    o.append(box(860, 290, 90, 60, d["tab"].split(" / ")[0], "box", d["tab"].split(" / ")[1] if " / " in d["tab"] else None))
    # dole I2C a M.2
    o.append('<path class="ln-a" d="M440 280v70M520 280v70"/>')
    o.append(port(434, 320, "I2C", "end"))
    o.append(port(526, 320, "M.2", "start"))
    o.append(box(360, 350, 120, 40, d["oled"]))
    o.append(box(490, 350, 120, 40, d["nvme"]))
    return f'<svg class="dia" viewBox="0 0 960 410" role="img" aria-label="{d["board1"]}: USB3, USB2, I2C, M.2">{"".join(o)}</svg>'

def page(lang, t):
    s3, s4 = t["s3"], t["s4"]
    return head(lang, "hardware", t["title"], t["desc"]) + header(lang, "hardware") + f'''<main class="page">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <div class="card card-accent note"><span class="ico">{svg("info")}</span><p>{t["note"]}</p></div>
  </section>
{gallery(t["s1"], t, chr(10) + "    " + grid(t["small"]))}{boxsec(t["sbox"], t)}{gallery(t["s2"], t, chr(10) + f'    <div class="card card-accent note"><span class="ico">{svg("info")}</span><p>{t["vote_note"]}</p></div>')}  <section class="feat" id="{s3[0]}" aria-labelledby="h-{s3[0]}">
    {top(s3, t, False)}
    <figure class="figure">
      {diagram(t["dia"])}
      <figcaption>{t["cap"]}</figcaption>
    </figure>
    {grid(t["rules"])}
  </section>
  <section class="feat" id="{s4[0]}" aria-labelledby="h-{s4[0]}">
    {top(s4, t, False)}
    {grid(t["nots"])}
  </section>
</main>
''' + foot()

def keep(x):
    """Názvy desek nelámat (Raspberry Pi 5, Rock Pi 4A)."""
    if isinstance(x, str): return x.replace("Pi 5", "Pi\u00a05").replace("Pi 4A", "Pi\u00a04A")
    if isinstance(x, (list, tuple)): return type(x)(keep(i) for i in x)
    if isinstance(x, dict): return {k: keep(v) for k, v in x.items()}
    return x

if __name__ == "__main__":
    S["cs"] = nbsp(S["cs"])
    S = {k: keep(v) for k, v in S.items()}
    for lang, t in S.items():
        write(lang, "hardware", page(lang, t).replace("{vote}", vote_a(lang)))
    print("ok")
