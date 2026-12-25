"""Stránka Ke stažení / Download (public/{en,cs}/download/). Texty CS/EN jsou tady, HTML se generuje:
    python3 web/tools/gen_download.py
Obrazy systému jsou v GitHub Releases (tag OS_Armbian). Názvy souborů, velikosti a SHA-256
se berou jen odtud (OBRAZY níže) — při novém obrazu upravit OBRAZY i SHA256SUMS.txt a oba
soubory o původu v Release (PUVOD-A-LICENCE.txt, ORIGIN-AND-LICENSE.txt).
System Setup je ve vlastním Release (tag System_Setup) — při nové verzi upravit SETUP
(verze, datum, soubor, velikost v bajtech, SHA-256) a v Release nahradit ZIP i SHA256SUMS.txt.
Ilustrace desek a SD karty jsou z hw_illus.py."""
import os, re, sys, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import head, header, foot, nbsp, write
from hw_illus import ILL

REL = "https://github.com/JanF709/Alidade/releases/download/OS_Armbian/"
REL_SS = "https://github.com/JanF709/Alidade/releases/download/System_Setup/"
REL_BL = "https://github.com/JanF709/Alidade/releases/download/Balik_programu/"
REL_INDI = "https://github.com/JanF709/Alidade/releases/download/INDI_2.2.3/"

# Alidade System Setup (Release System_Setup; otisk podle Honzy 16. 12. 2026)
# public=False: karta bez tlačítka, verze a otisku, ověřovač ZIP nezná, Instalace píše
# „připravujeme“. Zveřejnění = Release System_Setup s oběma soubory + public=True, v gen_status.py
# přepsat kartu „System Setup a balík“ (ke stažení na {dl}) a vygenerovat
# download, install, status (Honza 16.12.2026: čeká se na licence SDK QHY a SVBony, Další kroky §1.5).
SETUP = dict(public=True, ver="0.8.53", date={"cs": "25. 12. 2026", "en": "25 December 2026"},
             file="alidade-system-setup-2026.12.25-1850.zip", size=55682946,
             sha="81dc3f90f5b8fbe229f496d27e6d288815a12bd603f9c0e3d4d368cbac2ae44d")   # 25. 12. 2026: aktualizátor 0.10.10, vzhled 1.27; otisk spočítán na hlavní desce

# Balík programů Alidade (Release s tagem Balik_programu: ZIP + SHA256SUMS.txt). Zatím nezveřejněný —
# stejně jako SETUP: public=False = karta bez tlačítka. Zveřejnění = Release + vyplnit ver, date, file,
# size (bajty), sha a public=True, vygenerovat download a install.
BALIK = dict(public=False, ver="", date={"cs": "", "en": ""}, file="", size=0, sha="")
# Sada INDI 2.2.3 (soubor .indi pro každou desku; Release s tagem INDI_2.2.3: obě sady + SHA256SUMS.txt).
# Bez SDK QHY / SVBony (stáhne je aktualizátor 0.10.2 z indi-3rdparty, téma INDI §2a). public=False:
# karta bez tlačítek, ověřovač sady nezná. Otisky z .sha256 na Disku (Zdrojáky / INDI 2.2.3, 16. 12. 2026).
# Poslední položka = zveřejnit tuto sadu (19. 12. 2026: Rock Pi ověřená čistou instalací záložní, denní 101;
# RPi 5 zatím jen simulace → „Připravujeme“, dokud ji Honza neověří).
INDI = dict(public=True, ver="2.2.3", date={"cs": "16. 12. 2026", "en": "16 December 2026"}, files=[
    ("rock", "alidade-indi-2.2.3-rockpi4-resolute-arm64-20261216-2159-sdk-z-indi.indi", 53298101,
     "4e114fe80c583c014b4f3b1a5b7643f0a24b07092c4518a774f1809b2d1e8ec8", True),
    ("rpi", "alidade-indi-2.2.3-rpi5-trixie-arm64-20261216-2159-sdk-z-indi.indi", 52264617,
     "38b89861583f5bee2e7bb1c0226fde07ca45f873fde80faaddbc0d32444ca86b", False)])
ANY_PUBLIC = SETUP["public"] or BALIK["public"] or INDI["public"]
PROD = {"ss": (SETUP, REL_SS, "gear"), "bl": (BALIK, REL_BL, "box")}

# Ověřené obrazy (z Release OS_Armbian, 3. 12. 2026)
OBRAZY = {
 "rockpi": dict(file="Armbian_community_26.11.0-trunk.130_Rockpi-4b_resolute_current_6.18.63_xfce_desktop.img.xz",
                sha="3661551b499b2010d7d83885f2caf923e9b33c7e6a0b92ba348addbf696e8bd2", mb=754),
 "rpi5":   dict(file="2026-10-06-raspios-trixie-arm64.img.xz",
                sha="976766570bee2aaf3047dd78649cfe82abb8fe9687b7f15030cd533ba4e9f7a9", mb=1301),
}

I = {  # 24px ikony, tah currentColor
 "down": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
 "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
 "file": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>',
 "box": '<path d="M3 7.5L12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5L12 12l9-4.5M12 12v9"/>',
 "disk": '<path d="M7 3h8l4 4v12a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"/><path d="M9 3v4M12 3v4M15 3v3"/>',
 "prev": '<path d="M15 5l-7 7 7 7"/>', "next": '<path d="M9 5l7 7-7 7"/>',
}
def svg(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'

S = {
"cs": dict(
 title="Ke stažení – Alidade",
 desc="Ověřené obrazy systému pro Rock Pi 4A a Raspberry Pi 5, kontrola otisku SHA-256 a zápis na kartu.",
 label="Ke stažení", h1="Ke stažení",
 lead="Alidade se skládá ze tří částí. Začněte obrazem systému pro svou desku.",
 n="06", avail="K dispozici", prep="Připravujeme", dev="Ve vývoji",
 steps=[("disk", "Obraz systému", "Vyzkoušený systém pro vaši desku.", True),
        ("gear", "Alidade System Setup", "Připraví systém pro Alidade.", "SS"),
        ("box", "Balík programů Alidade", "Samotné programy.", "BL")],
 s1=("system", "01", "Obraz systému",
     "Pro každou podporovanou desku nabízíme jeden obraz, který jsme vyzkoušeli s Alidade System Setupem. Obrazy jsou beze změny, tak jak je vydali jejich autoři."),
 boards=[
  ("rockpi", "Rock Pi 4A", "Armbian (Xfce), Ubuntu 26.04", False,
   "Obraz je sestavený pro Rock Pi 4B, na Rock Pi 4A funguje stejně. Systém se nahraje na SD kartu a pak přenese na eMMC, postup najdete na stránce {inst}."),
  ("rpi5", "Raspberry Pi 5", "Raspberry Pi OS (64bit), Debian 13 Trixie", True,
   "Podporu Raspberry Pi 5 dokončujeme."),
 ],
 dl="Stáhnout obraz", size="Velikost", origin_file="PUVOD-A-LICENCE.txt", origin_lbl="Původ a licence",
 why_h="Proč ne z Armbian Imageru nebo z webu Armbianu",
 why="Armbian starší obrazy ze serveru maže a u nových obrazů pro Rock Pi nemůžeme zaručit funkčnost. Proto stahujte jen obraz odsud.",
 s2=("verify", "02", "Ověření staženého souboru",
     "Před zápisem zkontrolujte, že se soubor stáhl celý a beze změny."),
 chk_h="Ověřte stažený soubor",
 chk_p="Přetáhněte sem stažený obraz .img.xz nebo soubor Alidade, případně ho vyberte. Otisk se spočítá přímo ve vašem prohlížeči, soubor se nikam neodesílá.",
 chk_h_img="Ověřte stažený obraz",
 chk_p_img="Přetáhněte sem stažený soubor .img.xz, nebo ho vyberte. Otisk se spočítá přímo ve vašem prohlížeči, soubor se nikam neodesílá.",
 chk_bad_img="Otisk nesedí s žádným z našich obrazů. Stáhněte soubor znovu.",
 chk_btn="Vybrat soubor", chk_run="Počítám otisk…", chk_ok="Soubor je v pořádku:", chk_bad="Otisk nesedí s žádným z našich souborů. Stáhněte soubor znovu.",
 chk_err="Soubor se nepodařilo přečíst.", chk_old="Váš prohlížeč ověření nepodporuje, použijte příkaz níže.",
 cmd_h="Nebo příkazem",
 lin="Linux", lin_note="Do stejné složky stáhněte i soubor SHA256SUMS.txt. U obrazu se má objevit OK.",
 win="Windows (PowerShell)", win_cmd=r"Get-FileHash .\<soubor>.img.xz -Algorithm SHA256",
 win_note="Výsledek porovnejte s otiskem SHA-256 u obrazu výše.",
 bad="Když otisk nesedí, stáhněte soubor znovu.",
 s3=("write", "03", "Zápis na kartu", "Obraz zapište programem Raspberry Pi Imager."),
 write_steps=["Choose OS → Use custom.",
              "Vyberte stažený soubor .img.xz, není potřeba ho rozbalovat.",
              "Zvolte kartu a zapište."],
 card_h="Karta", card_p="Značková (SanDisk, Samsung), aspoň 32 GB.",
 first="Co dělat při prvním spuštění, najdete na stránce {inst}.",
 s4=("alidade", "04", "Alidade: System Setup a balík programů", "System Setup si stáhněte až po zápisu systému na kartu. Balík programů připravujeme."),
 s4_wait_h="Programy Alidade zatím ke stažení nejsou",
 s4_wait="System Setup připraví systém a nainstaluje INDI, PHD2, ovladače kamer a Watney. Samotné programy Alidade jsou v balíku programů, který zveřejníme s první verzí. Systém si tak můžete připravit už teď a balík doinstalujete, až bude k dispozici.",
 s4_prep="Obojí připravujeme. Až bude hotové, najdete to tady.",
 s4_both="System Setup si stáhněte až po zápisu systému na kartu, balík programů až po dokončení System Setupu.",
 ss_soon="Odkaz ke stažení doplníme, jakmile bude System Setup připravený k vydání.",
 ss_h="Alidade System Setup", ver="Verze", rdate="Vydáno", ss_dl="Stáhnout System Setup",
 ss_p="Připraví čistý systém: doinstaluje INDI, PHD2, ovladače kamer a Watney pro plate solving (určení polohy na obloze podle hvězd ve snímku) a nastaví vzdálenou plochu přes VNC.",
 ss_how="ZIP rozbalte v počítači na flashku a na desce spusťte <code>bash instaluj.sh</code>. Krok za krokem to popisuje stránka {inst}.",
 bl_h="Balík programů Alidade", bl_dl="Stáhnout balík programů",
 bl_p="Samotné programy Alidade. Nainstaluje je program Aktualizace programů, který na desku dá System Setup.",
 bl_how="Stažený soubor přetáhněte do okna Aktualizace programů.",
 bl_soon="Odkaz ke stažení doplníme s první veřejnou verzí.",
 reg="Balík programů i jeho aktualizace se nainstalují jen na registrovanou desku. Registrace je zdarma: {reg}.",
 s5=("licence", "06", "Licence", None),
 si=("indi", "05", "Sada INDI 2.2.3", "Volitelná novější verze INDI. Instaluje se až po balíku programů."),
 indi_h="Sada INDI 2.2.3",
 indi_p="INDI 2.2.3 s ovladači kamer, montáží, ostření a dalších zařízení. Spouštěč INDI ji používá přednostně, INDI ze systému zůstává jako záložní.",
 indi_how="Stáhněte sadu pro svou desku a otevřete ji dvojklikem, otevře se v Aktualizaci programů. Ovladače kamer QHY a SVBony si při instalaci stáhne z projektu INDI, deska proto musí být připojená k internetu. Ovladače ostatních kamer a zařízení jsou v sadě už přiložené; kamery ZWO a Player One používají INDI ze systému.",
 indi_pick="Vyberte desku", prev="Předchozí deska", next="Další deska",
 indi_soon="Odkaz ke stažení doplníme po dokončení testů.",
 indi_soon_b="Sadu pro tuto desku ještě testujeme.",
 indi_dl="Stáhnout", indi_b={"rock": "Rock Pi 4 + Armbian", "rpi": "Raspberry Pi 5 + Raspberry Pi OS"},
 lic=["Obrazy systému nejsou součástí Alidade. Jsou to nezměněné obrazy projektů Armbian a Raspberry Pi se svobodným softwarem pod licencí GNU GPL a dalšími.",
      "Zdrojový kód k obrazu Armbianu vám na požádání poskytneme (nabídka platí 3\u00a0roky). Podrobnosti jsou v souboru {origin}.",
      "Alidade má svoji licenci, podmínky najdete na stránce {lic}. Licence cizích programů, které System Setup instaluje, jsou ve složce licence v ZIPu.",],
),
"en": dict(
 title="Download – Alidade",
 desc="Verified system images for Rock Pi 4A and Raspberry Pi 5, SHA-256 check and writing to a card.",
 label="Download", h1="Download",
 lead="Alidade comes in three parts. Start with the system image for your board.",
 n="06", avail="Available", prep="In preparation", dev="In development",
 steps=[("disk", "System image", "A tested system for your board.", True),
        ("gear", "Alidade System Setup", "Prepares the system for Alidade.", "SS"),
        ("box", "Alidade program package", "The programs themselves.", "BL")],
 s1=("system", "01", "System image",
     "For each supported board we offer one image that we have tested with Alidade System Setup. The images are unmodified, exactly as their authors released them."),
 boards=[
  ("rockpi", "Rock Pi 4A", "Armbian (Xfce), Ubuntu 26.04", False,
   "The image is built for the Rock Pi 4B and works the same on the Rock Pi 4A. The system goes onto an SD card first and is then moved to the eMMC; the {inst} page describes how."),
  ("rpi5", "Raspberry Pi 5", "Raspberry Pi OS (64-bit), Debian 13 Trixie", True,
   "Raspberry Pi 5 support is being finalised."),
 ],
 dl="Download image", size="Size", origin_file="ORIGIN-AND-LICENSE.txt", origin_lbl="Origin and licence",
 why_h="Why not Armbian Imager or the Armbian website",
 why="Armbian removes older images from its servers, and we cannot guarantee that newer Rock Pi images will work. Please download the image only from here.",
 s2=("verify", "02", "Verify the download",
     "Before writing, check that the file downloaded completely and unchanged."),
 chk_h="Verify the downloaded file",
 chk_p="Drag the downloaded .img.xz image or Alidade file here, or select it. The checksum is calculated right in your browser; the file is not sent anywhere.",
 chk_h_img="Verify the downloaded image",
 chk_p_img="Drag the downloaded .img.xz file here, or select it. The checksum is calculated right in your browser; the file is not sent anywhere.",
 chk_bad_img="The checksum does not match any of our images. Please download the file again.",
 chk_btn="Select file", chk_run="Calculating checksum…", chk_ok="The file is OK:", chk_bad="The checksum does not match any of our files. Please download the file again.",
 chk_err="The file could not be read.", chk_old="Your browser does not support this check; please use a command below.",
 cmd_h="Or with a command",
 lin="Linux", lin_note="Put the SHA256SUMS.txt file in the same folder. The image should show OK.",
 win="Windows (PowerShell)", win_cmd=r"Get-FileHash .\<file>.img.xz -Algorithm SHA256",
 win_note="Compare the result with the SHA-256 checksum of the image above.",
 bad="If the checksum does not match, download the file again.",
 s3=("write", "03", "Write to a card", "Write the image with Raspberry Pi Imager."),
 write_steps=["Choose OS → Use custom.",
              "Select the downloaded .img.xz file; there is no need to unpack it.",
              "Choose the card and write."],
 card_h="Card", card_p="Brand-name (SanDisk, Samsung), at least 32 GB.",
 first="What to do at first start is described on the {inst} page.",
 s4=("alidade", "04", "Alidade: System Setup and program package", "Download System Setup once the system is on the card. The program package is in preparation."),
 s4_wait_h="The Alidade programs are not available for download yet",
 s4_wait="System Setup prepares the system and installs INDI, PHD2, camera drivers and Watney. The Alidade programs themselves come in the program package, which we will publish with the first release. You can prepare the system now and add the package once it is available.",
 s4_prep="Both are in preparation and will be available here.",
 s4_both="Download System Setup once the system is on the card, and the program package once System Setup has finished.",
 ss_soon="We will add the download link once System Setup is ready for release.",
 ss_h="Alidade System Setup", ver="Version", rdate="Released", ss_dl="Download System Setup",
 ss_p="Prepares a clean system: installs INDI, PHD2, camera drivers and Watney for plate solving (working out where the telescope points from the stars in a frame) and sets up remote desktop over VNC.",
 ss_how="Unpack the ZIP to a USB stick on your computer and run <code>bash instaluj.sh</code> on the board. The {inst} page describes every step.",
 bl_h="Alidade program package", bl_dl="Download program package",
 bl_p="The Alidade programs themselves. They are installed by the Program updates tool, which System Setup puts on the board.",
 bl_how="Drag the downloaded file into the Program updates window.",
 bl_soon="We will add the download link with the first public release.",
 reg="The program package and its updates install only on a registered board. Registration is free: {reg}.",
 s5=("licence", "06", "Licence", None),
 si=("indi", "05", "INDI 2.2.3 set", "An optional newer version of INDI. Install it after the program package."),
 indi_h="INDI 2.2.3 set",
 indi_p="INDI 2.2.3 with drivers for cameras, mounts, focusers and other devices. The INDI launcher uses it first; the system INDI stays as a fallback.",
 indi_how="Download the set for your board and double-click it; it opens in Program updates. During installation it downloads the QHY and SVBony camera drivers from the INDI project, so the board must be connected to the internet. Drivers for the other cameras and devices are already included in the set; ZWO and Player One cameras use the system INDI.",
 indi_pick="Choose your board", prev="Previous board", next="Next board",
 indi_soon="We will add the download link once testing is finished.",
 indi_soon_b="We are still testing the set for this board.",
 indi_dl="Download", indi_b={"rock": "Rock Pi 4 + Armbian", "rpi": "Raspberry Pi 5 + Raspberry Pi OS"},
 lic=["The system images are not part of Alidade. They are unmodified images from the Armbian and Raspberry Pi projects, containing free software under the GNU GPL and other licences.",
      "We will provide the source code for the Armbian image on request (the offer is valid for 3 years). Details are in the {origin} file.",
      "Alidade has its own licence; see the {lic} page for the terms. The licences of the third-party programs that System Setup installs are in the licence folder in the ZIP.",],
),
}

def size(mb, lang):
    s = f"{mb/1024:.1f} GB" if mb >= 1000 else f"{mb} MB"
    return s.replace(".", ",") if lang == "cs" else s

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

def steps(t):
    o = []
    for i, (ic, h, p, ok) in enumerate(t["steps"], 1):
        if ok in ("SS", "BL"): ok = PROD[ok.lower()][0]["public"]
        st = f'<span class="avail">{t["avail"]}</span>' if ok else f'<span class="dev">{t["prep"]}</span>'
        cls = "card card-accent" if ok else "card"
        o.append(f'<li class="{cls}"><span class="ico">{svg(ic)}</span><div><p class="num">{i}</p><h3>{h}</h3><p>{p}</p>{st}</div></li>')
    return f'<ol class="dl-steps">{"".join(o)}</ol>'

def board(b, t, lang):
    key, name, os_, dev, txt = b
    im = OBRAZY[key]
    badge = f'<span class="dev">{t["dev"]}</span>' if dev else ''
    return f'''<article class="fcard dl-card">
      <div class="shot ill"><svg viewBox="0 0 240 150" aria-hidden="true">{ILL[key]}</svg></div>
      <div class="body">{badge}<h3>{name}</h3><p class="os">{os_}</p><p>{txt}</p>
        <dl class="meta"><dt>{t["size"]}</dt><dd>{size(im["mb"], lang)}</dd>
          <dt>SHA-256</dt><dd><code class="hash">{im["sha"]}</code></dd></dl>
        <p class="fname"><code>{im["file"]}</code></p>
        <a class="btn-primary" href="{REL}{im["file"]}">{svg("down")}{t["dl"]}</a>
      </div>
    </article>'''

def prod_card(key, t, lang):
    """Karta System Setupu (ss) nebo balíku (bl); bez public jen popis a „odkaz doplníme“.
    Zveřejněná karta je bez štítku „K dispozici“ — tlačítko Stáhnout to říká samo (Honza 19.12.2026)."""
    d, rel, ic = PROD[key]
    if not d["public"]:
        return f'''<article class="card dl-ss">
      <span class="ico">{svg(ic)}</span>
      <div class="body"><span class="dev">{t["prep"]}</span><h3>{t[key + "_h"]}</h3><p>{t[key + "_p"]}</p>
        <p class="ss-how">{t[key + "_how"]}</p>
        <p class="ss-how">{t[key + "_soon"]}</p>
      </div>
    </article>'''
    mb = d["size"] / 1048576
    sz = f"{mb:.1f} MB".replace(".", ",") if lang == "cs" else f"{mb:.1f} MB"
    return f'''<article class="card card-accent dl-ss">
      <span class="ico">{svg(ic)}</span>
      <div class="body"><h3>{t[key + "_h"]}</h3><p>{t[key + "_p"]}</p>
        <dl class="meta"><dt>{t["ver"]}</dt><dd>{d["ver"]}</dd><dt>{t["rdate"]}</dt><dd>{d["date"][lang]}</dd>
          <dt>{t["size"]}</dt><dd>{sz}</dd><dt>SHA-256</dt><dd><code class="hash">{d["sha"]}</code></dd></dl>
        <p class="fname"><code>{d["file"]}</code></p>
        <p class="ss-how">{t[key + "_how"]}</p>
        <p class="ss-act"><a class="btn-primary" href="{rel}{d["file"]}">{svg("down")}{t[key + "_dl"]}</a></p>
      </div>
    </article>'''

def checker(t, lang):
    """Ověření obrazu v prohlížeči (public/download.js + sha256-worker.js); známé otisky z OBRAZY."""
    names = {"rockpi": "Rock Pi 4A", "rpi5": "Raspberry Pi 5"}
    kn = {v["sha"]: names[k] for k, v in OBRAZY.items()}
    for k, (d, _, _) in PROD.items():
        if d["public"]: kn[d["sha"]] = f'{t[k + "_h"]} {d["ver"]}'
    if INDI["public"]:
        for b, f, size, sha, pub in INDI["files"]:
            if pub: kn[sha] = f'{t["indi_h"]} ({t["indi_b"][b]})'
    known = json.dumps(kn)
    msg = json.dumps({k: t[k] for k in ("chk_run", "chk_ok", "chk_bad", "chk_err", "chk_old")}, ensure_ascii=False)
    return f'''<div class="card card-accent chk" id="chk" data-known='{html.escape(known)}' data-msg='{html.escape(msg)}'>
      <span class="ico">{svg("check")}</span>
      <div class="chk-body">
        <h3>{t["chk_h"]}</h3><p>{t["chk_p"]}</p>
        <label class="drop"><input type="file" accept=".xz,.img{",.zip" if SETUP["public"] or BALIK["public"] else ""}{",.indi" if INDI["public"] else ""}" id="chk-file"><span class="btn-ghost">{svg("file")}{t["chk_btn"]}</span></label>
        <div class="chk-out" aria-live="polite" hidden>
          <div class="bar"><span></span></div>
          <p class="chk-msg"></p>
          <p class="chk-hash"><code></code></p>
        </div>
      </div>
    </div>'''

def code(cmd):
    return f'<pre class="code"><code>{cmd}</code></pre>'

def indi_card(t, lang):
    """Sada INDI: dvě desky; bez public jen popis a „odkaz doplníme“."""
    head_ = f'<span class="ico">{svg("box")}</span>'
    if not INDI["public"]:
        return f'''<article class="card dl-ss">{head_}
      <div class="body"><span class="dev">{t["prep"]}</span><h3>{t["indi_h"]}</h3><p>{t["indi_p"]}</p>
        <p class="ss-how">{t["indi_how"]}</p><p class="ss-how">{t["indi_soon"]}</p></div>
    </article>'''
    # 19.12.2026 (Honza): každá deska = jeden snímek galerie, šipky vlevo / vpravo jako na stránce Funkce
    # (posouvání řídí menu.js pro .gallery, na mobilu tažením)
    ill = {"rock": "rockpi", "rpi": "rpi5"}
    rows = ""
    for b, f, size, sha, pub in INDI["files"]:
        obr = f'<div class="shot ill"><svg viewBox="0 0 240 150" aria-hidden="true">{ILL[ill[b]]}</svg></div>'
        if not pub:
            rows += (f'<article class="fcard ss-slide">{obr}<div class="body"><span class="dev">{t["prep"]}</span>'
                     f'<h4>{t["indi_b"][b]}</h4><p class="ss-how">{t["indi_soon_b"]}</p></div></article>')
            continue
        mb = size / 1048576
        sz = f"{mb:.1f} MB".replace(".", ",") if lang == "cs" else f"{mb:.1f} MB"
        rows += (f'<article class="fcard ss-slide">{obr}<div class="body"><h4>{t["indi_b"][b]}</h4>'
                 f'<dl class="meta"><dt>{t["size"]}</dt><dd>{sz}</dd>'
                 f'<dt>SHA-256</dt><dd><code class="hash">{sha}</code></dd></dl><p class="fname"><code>{f}</code></p>'
                 f'<p class="ss-act"><a class="btn-primary" href="{REL_INDI}{f}">{svg("down")}{t["indi_dl"]}</a></p></div></article>')
    rows = (f'<div class="gallery ss-gal"><div class="ss-gal-top"><p class="label">{t["indi_pick"]}</p>'
            f'<div class="g-nav"><button class="g-prev" type="button" aria-label="{t["prev"]}">{svg("prev")}</button>'
            f'<button class="g-next" type="button" aria-label="{t["next"]}">{svg("next")}</button></div></div>'
            f'<div class="track one" tabindex="0" aria-label="{t["indi_h"]}">{rows}</div></div>')
    return f'''<article class="card card-accent dl-ss">{head_}
      <div class="body"><h3>{t["indi_h"]}</h3><p>{t["indi_p"]}</p>
        <dl class="meta"><dt>{t["ver"]}</dt><dd>{INDI["ver"]}</dd><dt>{t["rdate"]}</dt><dd>{INDI["date"][lang]}</dd></dl>
        <p class="ss-how">{t["indi_how"]}</p>
        {rows}
      </div>
    </article>'''

def page(lang, t):
    if not ANY_PUBLIC:   # nic od Alidade zatím ke stažení: ověřovač jen pro obrazy
        t = dict(t, chk_p=t["chk_p_img"], chk_bad=t["chk_bad_img"], chk_h=t["chk_h_img"])
    intro = t["s4_prep"] if not SETUP["public"] else (t["s4_both"] if BALIK["public"] else t["s4"][3])
    t = dict(t, s4=t["s4"][:3] + (intro,))
    o = t["origin_file"]
    files = (f'<p class="files">{svg("file")}<a href="{REL}SHA256SUMS.txt">SHA256SUMS.txt</a>'
             f'<span aria-hidden="true">·</span><a href="{REL}{o}">{o}</a></p>')
    s1 = (f'<div class="dl-grid">{"".join(board(b, t, lang) for b in t["boards"])}</div>{files}'
          f'<div class="card note-c"><span class="ico">{svg("info")}</span><div><h3>{t["why_h"]}</h3><p>{t["why"]}</p></div></div>')
    s2 = (checker(t, lang) + f'<h3 class="sub-h">{t["cmd_h"]}</h3><div class="dl-grid cmd"><div class="card col"><h3>{t["lin"]}</h3>{code("sha256sum -c --ignore-missing SHA256SUMS.txt")}<p>{t["lin_note"]}</p></div>'
          f'<div class="card col"><h3>{t["win"]}</h3>{code(t["win_cmd"].replace("<", "&lt;").replace(">", "&gt;"))}<p>{t["win_note"]}</p></div></div>'
          f'<p class="after">{t["bad"]}</p>')
    li = "".join(f"<li>{x}</li>" for x in t["write_steps"])
    s3 = (f'<div class="dl-write"><figure class="ill-box"><svg viewBox="0 0 240 150" aria-hidden="true" class="ill">{ILL["sdkarta"]}</svg></figure>'
          f'<div><ol class="dl-list">{li}</ol>'
          f'<div class="card card-accent tight"><span class="ico">{svg("disk")}</span><div><h3>{t["card_h"]}</h3><p>{t["card_p"]}</p></div></div>'
          f'</div></div><p class="after">{t["first"]}</p>')
    reg_a = f'<a href="/{lang}/register/">{"Registrace desky" if lang == "cs" else "Board registration"}</a>'
    s4 = f'<div class="hw-grid cols-2 dl-four">{prod_card('ss', t, lang)}{prod_card('bl', t, lang)}</div><p class="after">{t["reg"].replace("{reg}", reg_a)}</p>'
    if SETUP["public"] and not BALIK["public"]:   # co dál po System Setupu, dokud balík není venku (Honza 20.12.2026)
        s4 += f'<div class="card note-c"><span class="ico">{svg("info")}</span><div><h3>{t["s4_wait_h"]}</h3><p>{t["s4_wait"]}</p></div></div>'
    si = f'<div class="hw-grid dl-indi">{indi_card(t, lang)}</div>'
    s5 = "".join(f'<p>{x.format(origin=f"<a href={chr(34)}{REL}{o}{chr(34)}>{o}</a>", lic=f"<a href={chr(34)}/{lang}/licence/{chr(34)}>{chr(76)}icence</a>")}</p>' for x in t["lic"])
    return head(lang, "download", t["title"], t["desc"]) + header(lang, "download") + f'''<main class="page dl">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    {steps(t)}
  </section>
{section(t["s1"], t, s1)}{section(t["s2"], t, s2)}{section(t["s3"], t, s3)}{section(t["s4"], t, s4)}{section(t["si"], t, si)}{section(t["s5"], t, '<div class="prose">' + s5 + '</div>')}</main>
''' + foot('<script src="/download.js"></script>\n')

def keep(x):
    """Názvy desek nelámat (Raspberry Pi 5, Rock Pi 4A, Rock Pi 4)."""
    if isinstance(x, str): return re.sub(r"(Rock|Raspberry) Pi", "\\1\u00a0Pi", re.sub(r"Pi (\d)", "Pi\u00a0\\1", x))
    if isinstance(x, (list, tuple)): return type(x)(keep(i) for i in x)
    if isinstance(x, dict): return {k: keep(v) for k, v in x.items()}
    return x

if __name__ == "__main__":
    S["cs"] = nbsp(S["cs"])
    S = {k: keep(v) for k, v in S.items()}
    for k in ("win_note",):   # „SHA-256“ v textu nelámat za pomlčkou
        for t in S.values(): t[k] = t[k].replace("SHA-256", '<span class="nw">SHA-256</span>')
    for lang, t in S.items():
        inst = f'<a href="/{lang}/install/">{"Instalace" if lang == "cs" else "Installation"}</a>'
        write(lang, "download", page(lang, t).replace("{inst}", inst))
    print("ok")
