"""Stránka Funkce (public/{en,cs}/features/). Texty CS/EN jsou tady, HTML se generuje:
    python3 web/tools/gen_features.py
Snímky oken: public/img/features/<klíč>.png — když soubor chybí, karta ukáže ikonu.
Anglická stránka bere public/img/features/en/<klíč>.png, když existuje (jinak český)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import head, header, foot, nbsp, write, PUBLIC, vote_a

IMG = os.path.join(PUBLIC, "img", "features")
PHOTOS = set()   # fotky (ne snímky oken): vyplní celou plochu karty

I = {  # 24px ikony, tah currentColor
 "setup": '<path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/><circle cx="12" cy="12" r="3.5"/>',
 "usb": '<path d="M12 21V5M12 5l-3 3M12 5l3 3M12 16l-5-3V10M12 14l5-3V8"/><circle cx="12" cy="21" r="1"/><rect x="5.5" y="8" width="3" height="2.5" rx=".5"/><circle cx="17" cy="7" r="1.5"/>',
 "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 "moon": '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
 "mount": '<path d="M7 21l5-8 5 8M12 13V9"/><rect x="6" y="3" width="13" height="4" rx="2" transform="rotate(-20 12 5)"/>',
 "target": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/>',
 "star": '<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>',
 "gamepad": '<path d="M7 8h10a4 4 0 0 1 4 4v1a3 3 0 0 1-5.4 1.8L14 13h-4l-1.6 1.8A3 3 0 0 1 3 13v-1a4 4 0 0 1 4-4z"/><path d="M7 10.5v3M5.5 12h3"/><circle cx="16" cy="11" r=".6"/><circle cx="18" cy="13" r=".6"/>',
 "focus": '<path d="M4 8V4h4M20 8V4h-4M4 16v4h4M20 16v4h-4"/><circle cx="12" cy="12" r="3"/>',
 "mask": '<circle cx="12" cy="12" r="9"/><path d="M12 3v18M12 7l-6 3M12 11l-8 2M12 15l-6 3M12 9l7-4M12 13l9-1M12 17l7 1"/>',
 "auto": '<path d="M4 18l4-10 4 10M5.5 14h5"/><path d="M15 9a4 4 0 1 1 0 6M15 9l-1.5-2M15 9l2.2-1"/>',
 "drop": '<path d="M12 3c3.5 4.5 6 7.6 6 11a6 6 0 0 1-12 0c0-3.4 2.5-6.5 6-11z"/>',
 "guide": '<circle cx="12" cy="12" r="7"/><path d="M12 2v6M12 16v6M2 12h6M16 12h6"/><circle cx="12" cy="12" r="1"/>',
 "dither": '<rect x="4" y="4" width="10" height="10" rx="1.5"/><rect x="10" y="10" width="10" height="10" rx="1.5"/>',
 "alarm": '<path d="M12 4a6 6 0 0 0-6 6v4l-2 3h16l-2-3v-4a6 6 0 0 0-6-6zM10 20a2 2 0 0 0 4 0"/>',
 "polar": '<circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16"/><circle cx="12" cy="9" r="1.3"/>',
 "seq": '<rect x="3" y="6" width="5" height="12" rx="1"/><rect x="9.5" y="6" width="5" height="12" rx="1"/><rect x="16" y="6" width="5" height="12" rx="1"/>',
 "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
 "preview": '<rect x="3" y="4" width="18" height="14" rx="2"/><circle cx="15" cy="10" r="3"/><path d="M17.2 12.2L20 15"/>',
 "images": '<rect x="3" y="5" width="14" height="12" rx="1.5"/><path d="M7 21h12a2 2 0 0 0 2-2V9"/><path d="M3 14l4-4 4 4 2-2 4 4"/>',
 "cmos": '<rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3"/>',
 "update": '<path d="M12 4v11M7.5 10.5L12 15l4.5-4.5M5 20h14"/>',
 "backup": '<rect x="4" y="3" width="16" height="7" rx="1.5"/><rect x="4" y="14" width="16" height="7" rx="1.5"/><path d="M8 6.5h.01M8 17.5h.01"/>',
 "flash": '<rect x="7" y="9" width="10" height="12" rx="2"/><path d="M9 9V3h6v6M11 5.5h.01M13 5.5h.01"/>',
 "oled": '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M6 10h3M10 10h3M14 10h3M6 14h8"/>',
 "check": '<path d="M9 11l2 2 4-4"/><path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/>',
 "logs": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 12h7M9 16h7"/>',
 "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
 "prev": '<path d="M15 5l-7 7 7 7"/>', "next": '<path d="M9 5l7 7-7 7"/>',
}
def svg(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'

# Oddíl: (klíč, číslo, nadpis, úvod, poznámka nebo None, karty)
# Karta: (soubor obrázku, ikona, nadpis, text, ve_vyvoji)
S = {
"cs": dict(
 title="Funkce – Alidade",
 desc="Co Alidade umí: příprava sestavy, ovládání montáže a najetí na cíl, ostření, pointace, snímání a údržba.",
 label="Funkce", h1="Co Alidade umí",
 lead="Jedna sada programů pro celou noc pod oblohou: od přípravy sestavy přes najetí na cíl a ostření až po snímání a zálohu. Velká tlačítka, noční vzhled a ovládání z tabletu nebo telefonu.",
 dev="Ve vývoji", prev="Předchozí", next="Další",
 shots="Snímky oken jsou z české verze programů. Alidade je k dispozici v češtině i angličtině.",
 secs=[
  ("setup", "01", "Příprava sestavy", "Od čisté desky po první snímek bez příkazové řádky.", None, [
    ("system-setup", "setup", "System Setup", "Připraví desku jedním průvodcem: nainstaluje INDI s ovladači, PHD2, plate solving Watney a vzdálenou plochu. Na konci ukáže souhrn a další kroky.", False),
    ("udev", "usb", "Průvodce připojením zařízení", "Montáž, ostření i kamery přiřadí podle sériového čísla nebo výrobce. Programy je pak najdou vždy pod stejným jménem, ať jsou zapojené do kteréhokoli USB portu.", False),
    ("pruvodce-fotoaparatu", "camera", "Průvodce fotoaparátem", "Tři krátké testy: zjištění těla, zkušební snímek a dlouhá expozice. Výsledkem je profil fotoaparátu, se kterým počítají další programy.", False),
    ("vzhled", "moon", "Vzhled pro noc", "Všechna okna mají společný vzhled ve třech variantách: Noc, Světlý a Noční vidění. Přepíná se na jednom místě pro všechny programy, stejně jako jazyk: čeština, nebo angličtina.", False),
  ]),
  ("mount", "02", "Montáž a cíl", "Montáž ovládáte prstem a na cíl najedete přesně podle hvězd.", "Přímá podpora montáží Sky-Watcher přes ovladač EQMod, ověřeno na AZ-EQ5 GT a EQ6. Používáte jinou montáž? {vote}.", [
    ("montaz", "mount", "Ovládání montáže", "Velká tlačítka pro tablet i telefon: držíte a montáž jede, pustíte a stojí. Vypadlo spojení při přejezdu? Bezpečnostní pojistka montáž zastaví.\n\nProgram montáž sám připojí, zjistí rychlost komunikace a nastaví polohu a čas, do nastavení INDI nemusíte.", False),
    ("centrovani", "target", "Najetí a vycentrování", "Montáž najede na cíl, vyfotí krátký snímek a pomocí plate solvingu (určení polohy na obloze podle hvězd ve snímku) zjistí, kam skutečně míří.\n\nOdchylku opravuje, dokud není cíl uprostřed. Cíl zadáte souřadnicemi nebo starším snímkem.", True),
    ("watney", "star", "Watney", "Plate solving přímo na desce, bez připojení k internetu. Umí hlídat složku se snímky a vycentrovat mapu v Cartes du Ciel.\n\nK dispozici jsou katalogy hvězd pro různá zorná pole: základní nainstaluje System Setup, další podle ohniska přidáte v Součástech. Samotný solver Watney není dílem Alidade, jeho autorem je Jussi Saarivirta. Alidade ho pouze nainstaluje, ale uživatelské rozhraní je naše práce.", False),
    ("gamepad", "gamepad", "Gamepad", "Montáž i ostření ovládáte ovladačem 8BitDo Zero 2 přes Bluetooth. Po spuštění je zamčený, tlačítko STOP funguje vždy.", False),
  ]),
  ("focus", "03", "Ostření", "Ostření s okamžitou zpětnou vazbou, ručně i automaticky.", "Motorové ostření s protokolem Moonlite. Používáte jiné? {vote}.", [
    ("focuser", "focus", "Motorové ostření", "Okno ostření s protokolem Moonlite: hrubý, normální a jemný krok, jízda na pozici, limity a STOP. Ovládat jde i gamepadem.", False),
    ("bahtinov", "mask", "Bahtinov asistent", "Ve snímači vyhodnotí snímek hvězdy přes Bahtinovovu masku a ukáže odchylku v pixelech. Nalezené paprsky jsou vidět přímo v náhledu.", False),
    ("autofokus", "auto", "Autofokus", "Zaostří sám podle Bahtinovovy masky nebo podle velikosti hvězd (HFR).\n\nPro každý dalekohled si udělá vlastní kalibraci.", True),
    ("rosa", "drop", "Hlídání rosy", "Součást okna ostření. Naše řídicí jednotka ostření má čidlo teploty a vlhkosti: okno ukazuje rosný bod, sleduje trend a včas upozorní, že hrozí orosení.", False),
  ]),
  ("guide", "04", "Pointace", "Pointace běží v osvědčeném PHD2. Programy Alidade se s ním domlouvají.", None, [
    ("phd2", "guide", "PHD2", "Centrování před přejezdem pointaci zastaví a po vycentrování ji znovu spustí. Nic nemusíte přepínat ručně.", False),
    ("dithering", "dither", "Dithering", "Snímač po nastaveném počtu snímků posune pole o pár pixelů (dithering, pro čistší výsledek po složení) a počká na ustálení. Když posun selže, sekvence se zastaví.", False),
    ("alarmy", "alarm", "Alarmy pointace", "Ztráta hvězdy, nepovedený dithering nebo výpadek spojení s PHD2 se zobrazí na displeji. Alarm je aktivní, dokud ho nepotvrdíte.", False),
    ("polemaster", "polar", "PoleMaster", "Volitelně nainstaluje program pro polární ustavení s kamerou PoleMaster od firmy QHYCCD.", False),
  ]),
  ("capture", "05", "Snímání", "Snímač pro dlouhé noci: sekvence, profily, náhled a dithering na jednom místě.", "Podporovány fotoaparáty Canon EOS. Snímač pro astrokamery CMOS je ve vývoji, zatím jsme ho zkoušeli jen se simulátorem kamery.", [
    ("snimac", "seq", "Snímač pro DSLR", "Pro fotoaparáty Canon EOS. Expozice od zlomků sekundy po dlouhé časy v režimu BULB, nepřetržité snímání do STOP a odhad konce podle skutečných časů. Snímky ukládá v RAW do složek podle noci a cíle.", False),
    ("cmos", "cmos", "Snímač pro CMOS", "Pro chlazené astrokamery přes INDI. Čip postupně vychladí na zvolenou teplotu, sekvence na ni počká a po skončení ho může zase pomalu zahřát. Nastavíte gain, offset i binning (spojení sousedních pixelů), snímky ukládá ve formátu FITS.", True),
    ("profily", "layers", "Profily a kombinace", "Šest pojmenovaných profilů snímání. Tlačítko Kombinace prokládá snímky z více profilů po kolech, třeba pro jádro mlhoviny s různými časy.", False),
    ("nahled", "preview", "Náhled a přepaly", "Náhled snímku s lupou, orientační barevný náhled a upozornění na přepálené hvězdy. Snímek z disku stačí přetáhnout do náhledu.", False),
    ("prohlizec", "images", "Prohlížeč snímků", "Procházení nasnímaných RAW snímků přímo na desce. Filtr podle expozice, ISO, teploty čipu nebo noci, porovnání snímků a vyřazení nepovedených.", False),
  ]),
  ("care", "06", "Údržba a jistota", "Aby sestava fungovala i za rok. Jednoduše a bez příkazové řádky.", None, [
    ("aktualizace", "update", "Aktualizace programů", "Nová verze přijde jako jeden soubor. Stačí ho přetáhnout do okna a o zbytek se postará aktualizace. Poškozený nebo podvržený soubor odmítne. Programy se nainstalují na registrovanou desku, registrace je zdarma.", False),
    ("zaloha-emmc", "backup", "Záloha systému", "Celý systém desky uloží jako přesnou kopii na externí disk nebo flashku. Když se něco pokazí, desku z ní vrátíte do původního stavu.", False),
    ("zaloha-usb", "flash", "Záloha snímků", "Snímky z noci zkopíruje na flashku, aby šly pohodlně přenést do počítače.", False),
    ("oled", "oled", "Stavový displej", "Malý displej na sestavě ukazuje jen podstatné: připojená zařízení, adresu v síti, stav INDI a místo na disku. Když je vše v pořádku, po chvíli zhasne. Při problému se probudí a zobrazí danou chybu.", False),
    ("diagnostika", "check", "Diagnostika INDI", "Zkontroluje obě verze INDI na desce, systémovou i sadu od Alidade, a ukáže, jestli fungují. Když novější verze selže, spouštěč INDI přepne na záložní. Podrobný test zařízení vyzkouší připojené kamery, fotoaparát, focuser a montáž.", False),
    ("spravce-logu", "logs", "Správce logů", "Když budete potřebovat pomoc, vyberete noc, připíšete popis a program zabalí záznamy do jednoho souboru k odeslání. Staré záznamy umí mazat sám.", False),
  ]),
 ],
 ch="Alidade je ve vývoji", cp="Každou verzi připravujeme a testujeme pod skutečnou oblohou.", badge="Ve vývoji",
),
"en": dict(
 title="Features – Alidade",
 desc="What Alidade does: rig setup, mount control and target centring, focusing, guiding, capture and maintenance.",
 label="Features", h1="What Alidade does",
 lead="One set of programs for the whole night under the sky: from setting up the rig, slewing to the target and focusing to capturing and backing up. Large buttons, a night look and control from a tablet or phone.",
 dev="In development", prev="Previous", next="Next",
 shots="Screenshots show the Czech version of the programs. Alidade is available in both Czech and English.",
 secs=[
  ("setup", "01", "Setting up the rig", "From a blank board to the first frame without a command line.", None, [
    ("system-setup", "setup", "System Setup", "Prepares the board in one wizard: installs INDI with drivers, PHD2, Watney plate solving and remote desktop. At the end it shows a summary and the next steps.", False),
    ("udev", "usb", "Device connection wizard", "Assigns the mount, focuser and cameras by serial number or manufacturer. Programs then always find them under the same name, whichever USB port they are plugged into.", False),
    ("pruvodce-fotoaparatu", "camera", "Camera wizard", "Three short tests: detecting the body, a test frame and a long exposure. The result is a camera profile that the other programs rely on.", False),
    ("vzhled", "moon", "Night look", "All windows share one look in three variants: Night, Light and Night vision. You switch it in one place for every program, together with the language: Czech or English.", False),
  ]),
  ("mount", "02", "Mount and target", "Control the mount with your finger and land precisely on target, guided by the stars.", "Direct support for Sky-Watcher mounts through the EQMod driver, tested on the AZ-EQ5 GT and the EQ6. Using a different mount? {vote}.", [
    ("montaz", "mount", "Mount control", "Large buttons for tablet and phone: hold and the mount moves, let go and it stops. Connection lost during a slew? A safety guard stops the mount.\n\nThe program connects the mount itself, detects the baud rate and sets location and time, so you never need to touch the INDI settings.", False),
    ("centrovani", "target", "Slew and centre", "The mount slews to the target, takes a short frame and uses plate solving (finding the sky position from the stars in the frame) to see where it really points.\n\nIt corrects the offset until the target is centred. Enter the target as coordinates or use an earlier frame.", True),
    ("watney", "star", "Watney", "Plate solving right on the board, no internet connection needed. It can watch a folder of frames and centre the chart in Cartes du Ciel.\n\nStar catalogues for different fields of view are available: System Setup installs the basic one, and you add more to match your focal length under Components. The Watney solver itself is not part of Alidade; its author is Jussi Saarivirta. Alidade only installs it, but the user interface is our own work.", False),
    ("gamepad", "gamepad", "Gamepad", "Drive the mount and focuser with an 8BitDo Zero 2 controller over Bluetooth. It starts locked, and the STOP button always works.", False),
  ]),
  ("focus", "03", "Focusing", "Focusing with instant feedback, by hand or automatically.", "Motorised focusers using the Moonlite protocol. Using a different one? {vote}.", [
    ("focuser", "focus", "Motorised focuser", "A focuser window using the Moonlite protocol: coarse, normal and fine steps, go to position, limits and STOP. It also works from the gamepad.", False),
    ("bahtinov", "mask", "Bahtinov assistant", "Inside the capture program it evaluates a star frame taken through a Bahtinov mask and shows the offset in pixels. The detected spikes are drawn right in the preview.", False),
    ("autofokus", "auto", "Autofocus", "Focuses on its own using a Bahtinov mask or star size (HFR).\n\nIt creates its own calibration for each telescope.", True),
    ("rosa", "drop", "Dew watch", "Part of the focuser window. Our focuser controller has a temperature and humidity sensor: the window shows the dew point, follows the trend and warns you in time when dew is coming.", False),
  ]),
  ("guide", "04", "Guiding", "Guiding runs in the proven PHD2. Alidade programs talk to it.", None, [
    ("phd2", "guide", "PHD2", "Centring pauses guiding before a slew and restarts it once the target is centred. Nothing to switch by hand.", False),
    ("dithering", "dither", "Dithering", "After a set number of frames the capture program shifts the field by a few pixels (dithering, for a cleaner stacked result) and waits for it to settle. If the shift fails, the sequence stops.", False),
    ("alarmy", "alarm", "Guiding alarms", "A lost star, a failed dither or a dropped PHD2 connection shows on the display. The alarm stays active until you acknowledge it.", False),
    ("polemaster", "polar", "PoleMaster", "Optionally installs the polar alignment program for the PoleMaster camera from QHYCCD.", False),
  ]),
  ("capture", "05", "Capture", "A capture program for long nights: sequences, profiles, preview and dithering in one place.", "Canon EOS cameras supported. The capture program for CMOS astro cameras is in development; so far we have only tested it with a camera simulator.", [
    ("snimac", "seq", "Capture for DSLR", "For Canon EOS cameras. Exposures from fractions of a second to long BULB times, continuous capture until STOP and an end-time estimate from real timings. Frames are saved as RAW into folders by night and target.", False),
    ("cmos", "cmos", "Capture for CMOS", "For cooled astro cameras via INDI. It cools the sensor gradually to the chosen temperature, the sequence waits for it, and afterwards it can slowly warm the sensor up again. Set gain, offset and binning (combining neighbouring pixels); frames are saved as FITS.", True),
    ("profily", "layers", "Profiles and combinations", "Six named capture profiles. The Combination button interleaves frames from several profiles round by round, for example for a nebula core at different exposures.", False),
    ("nahled", "preview", "Preview and clipping", "Frame preview with a loupe, an indicative colour preview and a warning about saturated stars. Drag a frame from disk onto the preview to check it.", False),
    ("prohlizec", "images", "Image viewer", "Browse captured RAW frames right on the board. Filter by exposure, ISO, sensor temperature or night, compare frames and set aside the failed ones.", False),
  ]),
  ("care", "06", "Maintenance and peace of mind", "So the rig still works a year from now. Simple, no command line.", None, [
    ("aktualizace", "update", "Program updates", "A new version arrives as a single file. Drag it into the window and the updater does the rest. It rejects a damaged or tampered file. Programs install on a registered board; registration is free.", False),
    ("zaloha-emmc", "backup", "System backup", "Saves the whole board system as an exact copy on an external drive or USB stick. If something breaks, you restore the board to its previous state.", False),
    ("zaloha-usb", "flash", "Frame backup", "Copies the night's frames to a USB stick so you can easily move them to your computer.", False),
    ("oled", "oled", "Status display", "A small display on the rig shows only what matters: connected devices, network address, INDI status and free disk space. When all is well it goes dark after a while. When a problem occurs, it wakes up and shows the error.", False),
    ("diagnostika", "check", "INDI diagnostics", "Checks both INDI versions on the board, the system one and the Alidade set, and shows whether they work. If the newer version fails, the INDI launcher falls back to the other. A detailed device test tries the connected cameras, camera body, focuser and mount.", False),
    ("spravce-logu", "logs", "Log manager", "When you need help, pick the night, add a description and the program packs the logs into one file to send. It can also delete old logs on its own.", False),
  ]),
 ],
 ch="Alidade is in development", cp="We prepare and test every version under real skies.", badge="In development",
),
}

def card(c, t):
    img, ic, h, txt, dev = c
    path = os.path.join(IMG, img + ".png")
    sub = ""
    if t is S["en"] and os.path.exists(os.path.join(IMG, "en", img + ".png")):   # anglický snímek okna, jinak český (Honza 22.12.2026)
        sub = "en/"; path = os.path.join(IMG, "en", img + ".png")
    if os.path.exists(path):
        import hashlib
        v = hashlib.md5(open(path, "rb").read()).hexdigest()[:8]   # verze v adrese: nový obrázek = nová adresa (žádná stará kopie z mezipaměti)
        cls = "shot zoom photo" if img in PHOTOS else "shot zoom"
        shot = f'<a class="{cls}" href="/img/features/{sub}{img}.png?v={v}"><img src="/img/features/{sub}{img}.png?v={v}" alt="{h}" loading="lazy"></a>'
    else:
        shot = f'<div class="shot ph">{svg(ic)}</div>'
    badge = f'<span class="dev">{t["dev"]}</span>' if dev else ''
    ps = "".join(f"<p>{x}</p>" for x in txt.split("\n\n"))
    return f'<article class="fcard">{shot}<div class="body">{badge}<h3>{h}</h3>{ps}</div></article>'

def section(sec, t):
    key, num, h, intro, note, cards = sec
    nt = (f'<div class="card card-accent note"><span class="ico">{svg("info")}</span><p>{note}</p></div>' if note else '')
    return f'''  <section class="feat gallery" id="{key}" aria-labelledby="h-{key}">
    <div class="feat-top">
      <div><p class="label">{num} / 06</p><h2 id="h-{key}">{h}</h2><p class="muted">{intro}</p></div>
      <div class="g-nav"><button class="g-prev" type="button" aria-label="{t["prev"]}">{svg("prev")}</button><button class="g-next" type="button" aria-label="{t["next"]}">{svg("next")}</button></div>
    </div>
    {nt}
    <div class="track" tabindex="0" aria-label="{h}">
      {"".join(card(c, t) for c in cards)}
    </div>
  </section>
'''

def page(lang, t):
    return head(lang, "features", t["title"], t["desc"]) + header(lang, "features") + f'''<main class="page">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <div class="card card-accent note"><span class="ico">{svg("info")}</span><p>{t["shots"]}</p></div>
  </section>
{"".join(section(s, t) for s in t["secs"])}
  <section class="closing">
    <div><h2>{t["ch"]}</h2><p>{t["cp"]}</p></div>
    <span class="badge">{t["badge"]}</span>
  </section>
</main>
''' + foot()

S["cs"] = nbsp(S["cs"])
for lang, t in S.items():
    write(lang, "features", page(lang, t).replace("{vote}", vote_a(lang)))
print("ok")
