"""Stránka Instalace / Installation (public/{en,cs}/install/). Texty CS/EN jsou tady, HTML se generuje:
    python3 web/tools/gen_install.py
Fakta podle projektové dokumentace (02-INST §0, §2.1–2.3, §3.2, §4, §5.1; 03-SS §0, §2, §2.5, §9).
System Setup je ke stažení na stránce Ke stažení (od 16. 12. 2026), spuštění podle 03-SS §9 (rozbalit na flashku, bash instaluj.sh).
Balík programů je „připravujeme“ — o tom, kde a jak se stáhne, nic nepsat, dokud to není rozhodnuté.
Odkazy v textech jsou zástupné značky {dl} {hw} {feat} … (doplní se až po nbsp(), jinak by se rozbilo „<a href“).
Ilustrace desek a přenosu SD → eMMC jsou z hw_illus.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import head, header, foot, nbsp, write
from hw_illus import ILL
from gen_download import SETUP, BALIK

I = {  # 24px ikony, tah currentColor
 "disk": '<path d="M7 3h8l4 4v12a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"/><path d="M9 3v4M12 3v4M15 3v3"/>',
 "screen": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M9 20h6M12 16v4"/>',
 "net": '<path d="M2.5 9a14 14 0 0 1 19 0M5.5 12.5a9.5 9.5 0 0 1 13 0M8.6 16a5 5 0 0 1 6.8 0"/><path d="M12 19.5h.01"/>',
 "power": '<path d="M13 2L5 13.5h6L10 22l9-12h-6z"/>',
 "play": '<circle cx="12" cy="12" r="9"/><path d="M10 8.5l5 3.5-5 3.5z"/>',
 "move": '<path d="M4 12h13M13 7l5 5-5 5"/><path d="M20 5v14"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>',
 "box": '<path d="M3 7.5L12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5L12 12l9-4.5M12 12v9"/>',
 "key": '<rect x="2.5" y="6" width="19" height="12" rx="2"/><path d="M6 10h.01M9 10h.01M12 10h.01M15 10h.01M18 10h.01M7 14h10"/>',
 "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
 "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/>',
 "usb": '<path d="M12 3v14M12 17a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM12 7l-4 4v2M12 10l4-3v2"/><path d="M6.5 13h3v-2h-3zM14.5 9h3V7h-3z"/>',
 "camera": '<path d="M4 8h3l1.5-2h7L17 8h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 "vnc": '<rect x="2.5" y="4" width="13" height="9" rx="1"/><rect x="11" y="11" width="10.5" height="8" rx="1"/><path d="M6 16v3h3"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
}
def svg(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'

S = {
"cs": dict(
 title="Instalace – Alidade",
 desc="Jak nainstalovat systém na Rock Pi 4A a Raspberry Pi 5: první start, přenos na eMMC, internet a Alidade System Setup.",
 label="Instalace", h1="Instalace",
 lead="Od prvního zapnutí desky po plochu s programy Alidade. Systém nastavíte v jeho průvodci, zbytek za vás udělá Alidade System Setup.",
 n="06", prep="Připravujeme", dev="Ve vývoji",
 need_h="Co budete potřebovat",
 need=[("disk", "Kartu se systémem", "SD kartu se zapsaným obrazem systému ze stránky {dl}."),
       ("screen", "Monitor, klávesnici a myš", "Jen na instalaci. Potom se k desce připojíte vzdáleně přes VNC."),
       ("net", "Internet", "Síťový kabel, nebo WiFi blízko routeru. Rock Pi 4A vlastní WiFi nemá, potřebuje USB WiFi modul.")],
 order_h="Pořadí kroků",
 steps=[("play", "První start", "Průvodce systému: uživatel, heslo, časové pásmo.", None),
        ("move", "Přenos na eMMC", "Jen u Rock Pi 4A.", None),
        ("net", "Internet", "Až na ploše.", None),
        ("gear", "Alidade System Setup", "Připraví systém pro Alidade.", "" if SETUP["public"] else "prep"),
        ("box", "Balík programů", "Samotné programy Alidade.", "prep")],
 # 01 Rock Pi – první start
 s1=("rockpi-start", "01", "Rock Pi 4A: první start", "Obraz pro Rock Pi se nejdřív spustí z SD karty."),
 r_prep=["Kartu zasuňte do slotu. Modul eMMC nechte v desce: při startu má SD karta přednost, i když je na eMMC starý systém.",
         "Připojte monitor (HDMI), USB klávesnici a myš.",
         "Připojte napájení: USB-C nabíječku s PD, nebo zdroj 9–20 V. Obyčejná 5V nabíječka nestačí, deska pod zátěží není stabilní."],
 wiz_h="Průvodce prvním spuštěním",
 wiz_p="Na obrazovce se objeví textový průvodce. Volby potvrzujete klávesou Enter.",
 r_wiz=["Heslo pro správce systému (root).",
        "Shell: bash.",
        "Uživatel: jméno malými písmeny, bez háčků a mezer, a heslo.",
        "Skutečné jméno (Please provide your real name): libovolné, například vaše jméno a příjmení.",
        "Regionální volby: vaše země a časové pásmo, například Czech Republic → Europe/Prague.",
        "Datum bude zatím špatné (datum vytvoření obrazu). Na otázku „Is the above information OK?“ odpovězte Yes, týká se jen časového pásma.",
        "Připojení k síti (WiFi) přeskočte. Internet připojíte až na ploše."],
 kb_h="Klávesnice v průvodci je anglická",
 kb_p="Průvodce počítá s anglickým rozložením (US). Pokud používáte jiné rozložení, některá písmena, číslice a speciální znaky budou jinde, než jste zvyklí. Hesla volte ze znaků, které jsou na obou rozloženích stejné, nebo je pište pozorně.",
 r_after="Po průvodci naběhne plocha. Systém teď běží z SD karty, v dalším kroku ho přenesete na eMMC.",
 # 02 Rock Pi – eMMC
 s2=("emmc", "02", "Rock Pi 4A: přenos systému na eMMC",
     "Systém se z SD karty zkopíruje na modul eMMC v desce, i s uživatelem, heslem a časovým pásmem. Průvodce se už neopakuje."),
 e_open="Na ploše otevřete terminál a spusťte nástroj Armbianu:",
 e_menu="Nebo ho spusťte z nabídky aplikací na ploše: System → Armbian config a zadejte své heslo.",
 e_steps=["V menu zvolte System → Storage → STO001 Install.",
          "Cíl: eMMC (mmcblk0).",
          "Souborový systém: ext4.",
          "Zvolte Erase and install: obsah eMMC se před instalací smaže.",
          "Pokud se objeví otázka „Encrypt?“, odpovězte No. Šifrovaný systém chce heslo při každém startu, takže by deska v terénu bez klávesnice nenaběhla.",
          "Po dokončení desku vypněte, počkejte, až zhasne, odpojte napájení a vyndejte SD kartu. Pak desku znovu zapněte."],
 sd_h="SD kartu si schovejte",
 sd_p="Zatím ji nemažte. Kdyby systém na eMMC nenaběhl, nastartujete z ní, protože má při startu přednost.",
 # 03 RPi 5
 s3=("rpi5-start", "03", "Raspberry Pi 5: první start", "Podporu Raspberry Pi 5 dokončujeme."),
 p_steps=["Kartu zasuňte do slotu, připojte klávesnici, myš a napájení.",
          "Monitor zapojte do HDMI vedle napájecího konektoru. S monitorem ve druhém HDMI by po instalaci Alidade plocha nenaběhla.",
          "Řiďte se pokyny na obrazovce. Pokud průvodce nabídne připojení k WiFi, přeskočte ho, internet připojíte až na ploše.",
          "Systém zůstává na kartě, přenos jako u Rock Pi se nedělá."],
 # 04 Internet
 s4=("internet", "04", "Na ploše: internet", "Internet připojte až na ploše, přes ikonu sítě."),
 net_how_h="Jak připojit",
 net_how=["Nejlépe síťovým kabelem.",
          "Nebo WiFi blízko routeru, případně hotspot z mobilu položeného vedle desky.",
          "Rock Pi 4A nemá vlastní WiFi: USB WiFi modul zapojte do USB2, ne do USB3 (viz {hw})."],
 net_why_h="Proč ne v průvodci",
 net_why=["V průvodci je anglická klávesnice, název nebo heslo sítě se snadno zadá špatně.",
          "Připojení v průvodci může instalaci systému zaseknout. Kartu pak musíte zapsat znovu.",
          "Při instalaci se stahuje hodně dat a slabý signál ji přeruší."],
 upd_h="Systém ručně neaktualizujte",
 upd_p="Aktualizaci systému provede Alidade System Setup jako první krok. Na Rock Pi předtím zamkne jádro a zavaděč z ověřeného obrazu, ruční aktualizace by je povýšila na neověřené verze.",
 lang_h="Jazyk a klávesnice",
 lang_p="Nastavte si v nastavení systému podle toho, kde jste a co používáte.",
 # 05 System Setup a balík
 s5=("setup", "05", "Alidade System Setup a balík programů", "System Setup si stáhněte na stránce {dl}. Balík programů připravujeme."),
 s5_prep="System Setup i balík programů připravujeme. Až budou hotové, najdete je na stránce {dl}. Postup spuštění je níže.",
 wait_h="Programy Alidade zatím ke stažení nejsou",
 wait_p="System Setup připraví systém a nainstaluje INDI, PHD2, ovladače kamer a Watney. Samotné programy Alidade jsou v balíku programů, který zveřejníme s první verzí. Systém si tak můžete připravit už teď a balík doinstalujete, až bude k dispozici.",
 start_h="Spuštění System Setupu",
 start=["Na počítači stáhněte ZIP ze stránky {dl} a rozbalte ho na flashku.",
        "Flashku zasuňte do desky a ve správci souborů otevřete rozbalenou složku.",
        "Pravým tlačítkem myši v okně složky otevřete terminál.",
        "Spusťte tento příkaz:"],
 start_note="Krátký návod je i v souboru NEJDRIV-CTI.txt v ZIPu.",
 apps=[("gear", "Alidade System Setup",
        "Připraví čistý systém: nejdřív ho aktualizuje, pak doinstaluje INDI, PHD2, ovladače kamer a Watney pro plate solving (určení polohy na obloze podle hvězd ve snímku) a nastaví vzdálenou plochu přes VNC. Během instalace se zeptá na pár voleb, doporučené jsou označené."),
       ("box", "Balík programů Alidade",
        "Samotné programy Alidade. Po restartu se otevře okno Další kroky, odkud instalaci balíku spustíte. Po prvním balíku se počítač restartuje ještě jednou sám.")],
 run_h="Průběh instalace",
 run=["Trvá 30–60 minut, podle rychlosti internetu.",
      "Počítač během instalace nevypínejte a instalaci nepřerušujte.",
      "Během instalace na ploše nic neměňte, ani nepřesouvejte ikony.",
      "Na konci se počítač sám restartuje a otevře se okno Další kroky.",
      "Ikony na ploše se srovnají až po instalaci balíku programů. Teprve potom se objeví i položky Alidade v nabídce aplikací."],
 vnc_h="Vzdálená plocha jen ve stejné síti",
 vnc_p="Přes VNC se k desce připojíte, jen když je počítač nebo tablet ve stejné síti jako deska. Když je deska na hotspotu telefonu a počítač doma na WiFi, spojení nevznikne.",
 # 06 Co dál
 s6=("next", "06", "Co dál", None),
 next=[("usb", "Připojení zařízení", "UDEV průvodce přiřadí montáž, ostření a další USB zařízení, aby je programy poznaly i po přepojení do jiného USB."),
       ("camera", "Profil fotoaparátu", "Průvodce fotoaparátem zjistí, co umí váš fotoaparát, a uloží profil pro další programy.")],
 next_after="Oba průvodce spustíte z okna Další kroky, jdou spustit i později. Co programy umí, ukazuje stránka {feat}.",
 links=dict(dl=("download", "Ke stažení"), hw=("hardware", "Hardware"), feat=("features", "Funkce")),
),
"en": dict(
 title="Installation – Alidade",
 desc="How to install the system on Rock Pi 4A and Raspberry Pi 5: first start, moving to eMMC, internet and Alidade System Setup.",
 label="Installation", h1="Installation",
 lead="From switching on the board to a desktop with the Alidade programs. You set up the system in its own wizard; Alidade System Setup does the rest.",
 n="06", prep="In preparation", dev="In development",
 need_h="What you need",
 need=[("disk", "A card with the system", "An SD card with the system image from the {dl} page written to it."),
       ("screen", "Monitor, keyboard and mouse", "Only for the installation. Afterwards you connect to the board remotely over VNC."),
       ("net", "Internet", "A network cable, or Wi-Fi close to the router. The Rock Pi 4A has no Wi-Fi of its own and needs a USB Wi-Fi adapter.")],
 order_h="Order of steps",
 steps=[("play", "First start", "System wizard: user, password, time zone.", None),
        ("move", "Move to eMMC", "Rock Pi 4A only.", None),
        ("net", "Internet", "Once on the desktop.", None),
        ("gear", "Alidade System Setup", "Prepares the system for Alidade.", "" if SETUP["public"] else "prep"),
        ("box", "Program package", "The Alidade programs themselves.", "prep")],
 s1=("rockpi-start", "01", "Rock Pi 4A: first start", "The Rock Pi image starts from the SD card first."),
 r_prep=["Insert the card into the slot. Leave the eMMC module in the board: the SD card takes priority at start-up, even if there is an old system on the eMMC.",
         "Connect a monitor (HDMI), a USB keyboard and a mouse.",
         "Connect power: a USB-C charger with PD, or a 9–20 V supply. An ordinary 5 V charger is not enough; the board is unstable under load."],
 wiz_h="First-start wizard",
 wiz_p="A text wizard appears on the screen. Confirm each choice with Enter.",
 r_wiz=["A password for the system administrator (root).",
        "Shell: bash.",
        "User: a name in lower case, without accents or spaces, and a password.",
        "Real name (Please provide your real name): anything, for example your first and last name.",
        "Regional settings: your country and time zone.",
        "The date will be wrong for now (the date the image was built). When asked “Is the above information OK?”, answer Yes; it only refers to the time zone.",
        "Skip the network (Wi-Fi) connection. You will connect to the internet on the desktop."],
 kb_h="The wizard uses an English keyboard",
 kb_p="The wizard assumes the English (US) layout. If your keyboard uses a different layout, some letters, digits and special characters will be in other places. Choose passwords from characters that are the same on both layouts, or type them carefully.",
 r_after="After the wizard the desktop starts. The system now runs from the SD card; in the next step you move it to the eMMC.",
 s2=("emmc", "02", "Rock Pi 4A: moving the system to eMMC",
     "The system is copied from the SD card to the eMMC module in the board, including the user, password and time zone. The wizard does not run again."),
 e_open="On the desktop, open a terminal and start the Armbian tool:",
 e_menu="Or start it from the applications menu on the desktop: System → Armbian config, and enter your password.",
 e_steps=["In the menu choose System → Storage → STO001 Install.",
          "Target: eMMC (mmcblk0).",
          "File system: ext4.",
          "Choose Erase and install: the eMMC is wiped before installation.",
          "If you are asked “Encrypt?”, answer No. An encrypted system asks for a password at every start, so the board would not start in the field without a keyboard.",
          "When it finishes, shut the board down, wait until it goes dark, disconnect power and remove the SD card. Then switch the board on again."],
 sd_h="Keep the SD card",
 sd_p="Do not wipe it yet. If the system on the eMMC does not start, you can start from the card, because it takes priority at start-up.",
 s3=("rpi5-start", "03", "Raspberry Pi 5: first start", "Raspberry Pi 5 support is being finalised."),
 p_steps=["Insert the card into the slot and connect the keyboard, mouse and power.",
          "Plug the monitor into the HDMI port next to the power connector. With the monitor on the other HDMI port, the desktop would not start after installing Alidade.",
          "Follow the instructions on the screen. If the wizard offers to connect to Wi-Fi, skip it; you will connect to the internet on the desktop.",
          "The system stays on the card; there is no move as on the Rock Pi."],
 s4=("internet", "04", "On the desktop: internet", "Connect to the internet only once you are on the desktop, using the network icon."),
 net_how_h="How to connect",
 net_how=["Ideally with a network cable.",
          "Or Wi-Fi close to the router, or a hotspot from a phone placed next to the board.",
          "The Rock Pi 4A has no Wi-Fi of its own: plug the USB Wi-Fi adapter into USB2, not USB3 (see {hw})."],
 net_why_h="Why not in the wizard",
 net_why=["The wizard uses an English keyboard, so the network name or password is easily mistyped.",
          "Connecting in the wizard can make the system installation hang. You then have to write the card again.",
          "The installation downloads a lot of data, and a weak signal interrupts it."],
 upd_h="Do not update the system by hand",
 upd_p="Alidade System Setup updates the system as its first step. On the Rock Pi it first locks the kernel and bootloader from the tested image; a manual update would upgrade them to untested versions.",
 lang_h="Language and keyboard",
 lang_p="Set them in the system settings to suit where you are and what you use.",
 s5=("setup", "05", "Alidade System Setup and program package", "Download System Setup from the {dl} page. The program package is in preparation."),
 s5_prep="System Setup and the program package are in preparation and will be available on the {dl} page. How to start it is described below.",
 wait_h="The Alidade programs are not available for download yet",
 wait_p="System Setup prepares the system and installs INDI, PHD2, camera drivers and Watney. The Alidade programs themselves come in the program package, which we will publish with the first release. You can prepare the system now and add the package once it is available.",
 start_h="Starting System Setup",
 start=["On your computer, download the ZIP from the {dl} page and unpack it to a USB stick.",
        "Plug the stick into the board and open the unpacked folder in the file manager.",
        "Right-click inside the folder window and open a terminal.",
        "Run this command:"],
 start_note="A short guide is also in the READ-FIRST.txt file in the ZIP.",
 apps=[("gear", "Alidade System Setup",
        "Prepares a clean system: first updates it, then installs INDI, PHD2, camera drivers and Watney for plate solving (working out where the telescope points from the stars in a frame) and sets up remote desktop over VNC. During installation it asks a few questions; the recommended choices are marked."),
       ("box", "Alidade program package",
        "The Alidade programs themselves. After the restart the Next steps window opens, and you start the package installation from there. After the first package the computer restarts once more on its own.")],
 run_h="During installation",
 run=["It takes 30–60 minutes, depending on your internet speed.",
      "Do not switch off the computer or interrupt the installation.",
      "Do not change anything on the desktop during installation, not even move icons.",
      "At the end the computer restarts on its own and the Next steps window opens.",
      "The desktop icons are arranged only after the program package is installed. Only then do the Alidade entries appear in the applications menu."],
 vnc_h="Remote desktop only on the same network",
 vnc_p="You can connect to the board over VNC only when your computer or tablet is on the same network as the board. If the board is on a phone hotspot and your computer is on Wi-Fi at home, the connection will not work.",
 s6=("next", "06", "What next", None),
 next=[("usb", "Connecting devices", "The UDEV wizard assigns the mount, focuser and other USB devices so that the programs recognise them even after you plug them into a different USB port."),
       ("camera", "Camera profile", "The camera wizard finds out what your camera can do and saves a profile for the other programs.")],
 next_after="You start both wizards from the Next steps window; you can also run them later. The {feat} page shows what the programs can do.",
 links=dict(dl=("download", "Download"), hw=("hardware", "Hardware"), feat=("features", "Features")),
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

def ol(items): return '<ol class="dl-list">' + "".join(f"<li>{x}</li>" for x in items) + '</ol>'
def ul(items): return '<ul class="in-list">' + "".join(f"<li>{x}</li>" for x in items) + '</ul>'
def code(cmd): return f'<pre class="code"><code>{cmd}</code></pre>'
def card(ic, h, p, cls="card", badge=""):
    return f'<div class="{cls}"><span class="ico">{svg(ic)}</span><div>{badge}<h3>{h}</h3><p>{p}</p></div></div>'
def ill(key): return f'<figure class="ill-box"><svg viewBox="0 0 240 150" aria-hidden="true" class="ill">{ILL[key]}</svg></figure>'

def steps(t):
    o = []
    for i, (ic, h, p, st) in enumerate(t["steps"], 1):
        b = f'<span class="dev">{t["prep"]}</span>' if st == "prep" else ''
        o.append(f'<li class="card"><span class="ico">{svg(ic)}</span><div><p class="num">{i}</p><h3>{h}</h3><p>{p}</p>{b}</div></li>')
    return f'<ol class="dl-steps in-steps">{"".join(o)}</ol>'

def page(lang, t):
    need = "".join(card(ic, h, p, "card card-accent") for ic, h, p in t["need"])
    intro = (f'<h2 class="sub-h">{t["need_h"]}</h2><div class="hw-grid in-need">{need}</div>'
             f'<h2 class="sub-h">{t["order_h"]}</h2>{steps(t)}')
    s1 = (f'<div class="dl-write">{ill("rockpi")}<div>{ol(t["r_prep"])}</div></div>'
          f'<h3 class="sub-h">{t["wiz_h"]}</h3><p class="in-p">{t["wiz_p"]}</p>{ol(t["r_wiz"])}'
          + card("key", t["kb_h"], t["kb_p"], "card card-warn in-warn") +
          f'<p class="after">{t["r_after"]}</p>')
    s2 = (f'<div class="dl-write">{ill("emmc")}<div><p class="in-p first">{t["e_open"]}</p>{code("sudo armbian-config")}<p class="in-p">{t["e_menu"]}</p>'
          f'<ol class="dl-list in-gap">' + "".join(f"<li>{x}</li>" for x in t["e_steps"]) + '</ol></div></div>'
          + card("disk", t["sd_h"], t["sd_p"], "card card-accent tight"))
    s3 = (f'<div class="dl-write">{ill("rpi5")}<div><span class="dev">{t["dev"]}</span>{ol(t["p_steps"])}</div></div>')
    s4 = (f'<div class="dl-grid cmd in-two"><div class="card col"><h3>{t["net_how_h"]}</h3>{ul(t["net_how"])}</div>'
          f'<div class="card col"><h3>{t["net_why_h"]}</h3>{ul(t["net_why"])}</div></div>'
          f'<div class="hw-grid cols-2">' + card("shield", t["upd_h"], t["upd_p"], "card card-accent")
          + card("key", t["lang_h"], t["lang_p"]) + '</div>')
    apps = "".join(card(ic, h, p, badge=(f'<span class="dev">{t["prep"]}</span>' if not (BALIK if ic == "box" else SETUP)["public"] else '')) for ic, h, p in t["apps"])
    if not SETUP["public"]: t = dict(t, s5=t["s5"][:3] + (t["s5_prep"],))
    # BALIK["public"]: úvod oddílu 05 a text karty balíku pak přepsat (kde se stáhne)
    s5 = (f'<h3 class="sub-h">{t["start_h"]}</h3>{ol(t["start"])}{code("bash instaluj.sh")}<p class="after">{t["start_note"]}</p>'
          f'<div class="hw-grid cols-2">{apps}</div>'
          + (card("info", t["wait_h"], t["wait_p"], "card note-c") if SETUP["public"] and not BALIK["public"] else '') +
          f'<div class="hw-grid cols-2">' + card("clock", t["run_h"], ul(t["run"]), "card card-accent in-run")
          + card("vnc", t["vnc_h"], t["vnc_p"], "card card-accent") + '</div>')
    nx = "".join(card(ic, h, p) for ic, h, p in t["next"])
    s6 = f'<div class="hw-grid cols-2">{nx}</div><p class="after">{t["next_after"]}</p>'
    html = head(lang, "install", t["title"], t["desc"]) + header(lang, "install") + f'''<main class="page dl in">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    {intro}
  </section>
{section(t["s1"], t, s1)}{section(t["s2"], t, s2)}{section(t["s3"], t, s3)}{section(t["s4"], t, s4)}{section(t["s5"], t, s5)}{section(t["s6"], t, s6)}</main>
''' + foot()
    # karta s odrážkami: <p> nesmí obsahovat <ul>
    html = html.replace('<p><ul class="in-list">', '<ul class="in-list">').replace('</ul></p>', '</ul>')
    links = {k: f'<a href="/{lang}/{p}/">{n}</a>' for k, (p, n) in t["links"].items()}
    for k, a in links.items(): html = html.replace("{" + k + "}", a)
    return html

def keep(x):
    """Názvy desek a jednotky nelámat (Raspberry Pi 5, Rock Pi 4A, 9–20 V, 5V)."""
    if isinstance(x, str):
        for a in ("Pi 5", "Pi 4A", "9–20 V", "5 V", "30–60 minut", "30–60 minutes"):
            x = x.replace(a, a.replace(" ", " "))
        return x
    if isinstance(x, (list, tuple)): return type(x)(keep(i) for i in x)
    if isinstance(x, dict): return {k: keep(v) for k, v in x.items()}
    return x

if __name__ == "__main__":
    S["cs"] = nbsp(S["cs"])
    S = {k: keep(v) for k, v in S.items()}
    for lang, t in S.items():
        write(lang, "install", page(lang, t))
    print("ok")
