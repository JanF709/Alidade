"""Stránka Novinky / What's new (public/{en,cs}/news/), skupina menu Vývoj (první, před Stavem vývoje).
    python3 web/tools/gen_news.py
Honza 20.12.2026: přehled vydaných verzí a novinek na webu, nejnovější nahoře. Jen to, co je opravdu
venku (ke stažení nebo na webu); bez plánů — ty jsou na Stavu vývoje. Nová položka = nový řádek na začátek NEWS."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import head, header, foot, nbsp, write
from gen_download import keep

# (datum ISO, [texty CS], [texty EN]); odkazy jako značky {dl} {vote} {fw} {reg} {sup} {inst} {status}
NEWS = [
 ("2027-01-01",
  ["Nová sada INDI 2.2.3 pro Rock Pi 4 s ovladači kamer ZWO a Player One. {dl}",
   "S kamerami ZWO a Player One jsme ji zatím nezkoušeli, ověřili jsme jen spuštění ovladačů."],
  ["New INDI 2.2.3 set for Rock Pi 4 with drivers for ZWO and Player One cameras. {dl}",
   "We have not tried it with ZWO or Player One cameras yet; we have only verified that the drivers start."]),
 ("2026-12-25",
  ["Nový ZIP System Setupu s programem Alidade Update 0.10.10. {dl}",
   "Když se nepodaří stáhnout ovladače kamer, okno aktualizace už nezůstane viset. Když deska při výměně sady INDI ztratí napájení, stačí instalaci sady spustit znovu."],
  ["New System Setup ZIP with Alidade Update 0.10.10. {dl}",
   "The update window no longer hangs when the camera drivers cannot be downloaded. If the board loses power while the INDI set is being replaced, just run the set installation again."]),
 ("2026-12-23",
  ["Na stránce Hardware je návrh krabičky: Rock Pi 4A s diskem NVMe v hliníkové krabičce s čely pro 3D tisk. {hw}"],
  ["The Hardware page now shows an enclosure design: Rock Pi 4A with an NVMe drive in an aluminium enclosure with 3D-printed end panels. {hw}"]),
 ("2026-12-21",
  ["Montáž Sky-Watcher EQ6 s kabelem EQDIR: připojení ověřeno, montáž se hlásí a Ovládání montáže se k ní připojí samo. V Ovládání montáže jsme opravili pojistku pohybu. {hw}"],
  ["Sky-Watcher EQ6 mount with an EQDIR cable: connection verified, the mount reports its position and Mount control connects to it on its own. We fixed the motion safety in Mount control. {hw}"]),
 ("2026-12-20",
  ["Nový ZIP System Setupu s programem Alidade Update 0.10.8: při instalaci sady INDI ukazuje uplynulý čas a upozorní, že instalace trvá několik minut. Opravené anglické texty. {dl}",
   "Instalace System Setupu měří rychlost a stabilitu internetu jen jednou."],
  ["New System Setup ZIP with Alidade Update 0.10.8: while installing the INDI set it shows the elapsed time and warns that the installation takes several minutes. English texts fixed. {dl}",
   "The System Setup installation measures internet speed and stability only once."]),
 ("2026-12-19",
  ["System Setup 0.8.53 instaluje ovladače všech podporovaných kamer vždy, bez ptaní. Program Alidade Update 0.10.3 má opravené anglické texty. {dl}",
   "Sada INDI 2.2.3 pro Rock Pi 4 ke stažení. Sadu pro Raspberry Pi 5 ještě testujeme. {dl}"],
  ["System Setup 0.8.53 always installs the drivers for all supported cameras, without asking. Alidade Update 0.10.3 has corrected English texts. {dl}",
   "INDI 2.2.3 set for Rock Pi 4 available for download. The set for Raspberry Pi 5 is still being tested. {dl}"]),
 ("2026-12-18",
  ["Hlasování o dalších montážích a ostřeních, které by Alidade měla podporovat. {vote}"],
  ["Vote on which mounts and focusers Alidade should support next. {vote}"]),
 ("2026-12-16",
  ["System Setup poprvé ke stažení (verze 0.8.52), v češtině i angličtině. Ovladače kamer QHY a SVBony stahuje z projektu INDI. {dl}"],
  ["System Setup available for download for the first time (version 0.8.52), in Czech and English. It downloads the QHY and SVBony camera drivers from the INDI project. {dl}"]),
 ("2026-12-11",
  ["Stránka Podpora: časté otázky a možnost podpořit vývoj. {sup}"],
  ["Support page: frequently asked questions and a way to support development. {sup}"]),
 ("2026-12-09",
  ["Firmware focuseru 0.4 (beta) s nahráním do ESP32-C3 přímo z prohlížeče. {fw}"],
  ["Focuser firmware 0.4 (beta), flashed to the ESP32-C3 straight from the browser. {fw}"]),
 ("2026-12-04",
  ["Registrace desky přes web. {reg}"],
  ["Board registration on the web. {reg}"]),
 ("2026-12-03",
  ["Ověřené obrazy systému pro Rock Pi 4 a Raspberry Pi 5 ke stažení, návod k instalaci a přehled stavu vývoje. {dl}"],
  ["Verified system images for Rock Pi 4 and Raspberry Pi 5 available for download, plus an installation guide and a development status overview. {dl}"]),
 ("2026-12-02",
  ["Spuštění webu alidade.info."],
  ["The alidade.info website goes live."]),
]

# Na stránce je vidět jen SHOWN nejnovějších záznamů, starší jsou pod rozbalovacím „Starší novinky“ (Honza 20.12.2026).
SHOWN = 5

MON_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
def fdate(iso, lang):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d}. {m}. {y}" if lang == "cs" else f"{d} {MON_EN[m-1]} {y}"

LINKS = {
 "cs": {"dl": ("download", "Ke stažení"), "vote": ("vote", "Hlasování"), "hw": ("hardware", "Hardware"), "fw": ("firmware", "Firmware focuseru"),
        "reg": ("register", "Registrace desky"), "sup": ("support", "Podpora"), "inst": ("install", "Instalace"), "status": ("status", "Stav vývoje")},
 "en": {"dl": ("download", "Download"), "vote": ("vote", "Vote"), "hw": ("hardware", "Hardware"), "fw": ("firmware", "Focuser firmware"),
        "reg": ("register", "Board registration"), "sup": ("support", "Support"), "inst": ("install", "Installation"), "status": ("status", "Development status")},
}

S = {
"cs": dict(
 title="Novinky – Alidade",
 desc="Co je v Alidade a na webu nového: vydané verze System Setupu, sady INDI, firmwaru a nové stránky.",
 label="Novinky", h1="Novinky", older="Starší novinky",
 lead="Co je nového v Alidade a na webu. Ukazujeme jen několik posledních novinek, předchozí najdete dole pod Starší novinky. Co teprve připravujeme, je na stránce {status}.",
),
"en": dict(
 title="What's new – Alidade",
 desc="What is new in Alidade and on the website: released versions of System Setup, the INDI set, firmware and new pages.",
 label="What's new", h1="What's new", older="Older news",
 lead="What is new in Alidade and on the website. We show only the latest few items; earlier ones are at the bottom under Older news. What we are still preparing is on the {status} page.",
),
}

def link(lang, txt):
    for k, (path, name) in LINKS[lang].items():
        txt = txt.replace("{" + k + "}", f'<a href="/{lang}/{path}/">{name}</a>')
    return txt

def page(lang, t):
    items = ""; older = ""
    for i, (iso, cs, en) in enumerate(NEWS):
        txts = cs if lang == "cs" else en
        if lang == "cs": txts = nbsp(txts)
        txts = keep(txts)
        body = "".join(f"<p>{link(lang, x)}</p>" for x in txts)
        li = f'<li class="nw-item"><time datetime="{iso}">{fdate(iso, lang)}</time><div class="nw-body">{body}</div></li>\n'
        if i < SHOWN: items += li
        else: older += li
    return head(lang, "news", t["title"], t["desc"]) + header(lang, "news") + f'''<main class="page dl nwp">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{link(lang, t["lead"])}</p>
    <ol class="nw-list">
{items}    </ol>
    {f'<details class="nw-older"><summary>{t["older"]}</summary><ol class="nw-list">{older}</ol></details>' if older else ''}
  </section>
</main>
''' + foot()

if __name__ == "__main__":
    S["cs"] = nbsp(S["cs"])
    for lang, t in S.items():
        write(lang, "news", page(lang, t))
    print("ok")
