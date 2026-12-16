"""Stránka Hlášení chyb / Bug reports (public/{en,cs}/bugs/), skupina menu Vývoj.
    python3 web/tools/gen_bugs.py
Jen návod a e-mail (Honza 4.12.2026): tlačítko otevře poštu na support@alidade.info s předmětem a osnovou;
uživatel přiloží ZIP ze Správce logů (menu Alidade → Systém, složka ~/Logy-k-odeslani). Web nic neukládá.
Fakta o Správci logů z 11-OLED §5.1: logy Alidade, PHD2, INDI, systémový log, info o sestavě, fotoaparat.json,
žádná hesla. Logy smažeme po vyřešení, nejpozději do 3 měsíců (Honza 4.12.2026)."""
import os, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import head, header, foot, nbsp, write

MAIL = "support@alidade.info"

def _svg(d): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
ICONS = [
    _svg('<path d="M21 8v13H3V8"/><path d="M1 3h22v5H1z"/><path d="M10 12h4"/>'),                 # zabalit
    _svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),            # e-mail
    _svg('<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>'),            # odpověď
]
ICON_MAIL = _svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>')

S = {
"cs": dict(
 title="Hlášení chyb – Alidade",
 desc="Narazili jste v Alidade na problém? Pošlete nám popis a logy z desky.",
 label="Hlášení chyb", h1="Narazili jste na problém?",
 lead="Alidade je ve vývoji a chyby se stávají. Pošlete nám popis a logy z desky, s nimi najdeme příčinu mnohem rychleji.",
 btn="Napsat e-mail",
 btn_note="Tlačítko otevře e-mail na {mail} s předvyplněnou osnovou. Nezapomeňte přiložit ZIP s logy.",
 steps_h="Jak problém nahlásit",
 steps=[
  ("Zabalte logy", "Otevřete program Správce logů (menu Alidade → Systém), vyberte noci, kdy se problém objevil, a logy zabalte. ZIP najdete ve složce Logy-k-odeslani ve vaší domovské složce."),
  ("Napište nám", "Tlačítkem výše otevřete e-mail s osnovou. Doplňte, co se stalo a kdy, a přiložte ZIP. Pokud je soubor větší než 20 MB, vyberte ve Správci logů méně nocí."),
  ("Odpovíme vám", "Odpověď zasíláme e-mailem. Pokud budeme potřebovat více informací, požádáme vás o jejich doplnění."),
 ],
 logs_h="Co logy obsahují",
 logs="Záznamy programů Alidade, PHD2 a INDI, systémový log a údaje o sestavě. Hesla v nich nejsou. Mohou ale obsahovat například polohu stanoviště z nastavení montáže nebo názvy WiFi sítí. Logy použijeme jen k hledání příčiny a smažeme je po vyřešení problému, nejpozději do 3 měsíců. Více na stránce {priv}.",
 priv="Zpracování údajů",
 subject="Hlášení chyby Alidade",
 body="Kód desky (pokud ho znáte):\nDeska a systém (Rock Pi 4A / Raspberry Pi 5):\n\nCo se stalo:\n\nKdy (datum, přibližný čas):\n\nCo jste už zkoušeli:\n\n---\nNezapomeňte přiložit ZIP ze Správce logů (složka Logy-k-odeslani).\n",
),
"en": dict(
 title="Bug reports – Alidade",
 desc="Ran into a problem with Alidade? Send us a description and the logs from your board.",
 label="Bug reports", h1="Ran into a problem?",
 lead="Alidade is in development and bugs happen. Send us a description and the logs from your board; with them we can find the cause much faster.",
 btn="Write an email",
 btn_note="The button opens an email to {mail} with a prepared outline. Remember to attach the ZIP with the logs.",
 steps_h="How to report a problem",
 steps=[
  ("Package the logs", "Open the Správce logů (Log manager) program in the Alidade menu under Systém (the programs are currently in Czech), select the nights when the problem occurred and package the logs. You will find the ZIP in the Logy-k-odeslani folder in your home folder."),
  ("Write to us", "Use the button above to open an email with an outline. Describe what happened and when, and attach the ZIP. If the file is larger than 20 MB, select fewer nights in the Log manager."),
  ("We will reply", "We send our reply by email. If we need more information, we will ask you to provide it."),
 ],
 logs_h="What the logs contain",
 logs="Records from the Alidade programs, PHD2 and INDI, the system log and details of your setup. They contain no passwords. They may, however, include for example your observing site location from the mount settings or Wi-Fi network names. We use the logs only to find the cause and delete them once the problem is solved, within 3 months at the latest. More on the {priv} page.",
 priv="Data processing",
 subject="Alidade bug report",
 body="Board code (if you know it):\nBoard and system (Rock Pi 4A / Raspberry Pi 5):\n\nWhat happened:\n\nWhen (date, approximate time):\n\nWhat you have already tried:\n\n---\nRemember to attach the ZIP from the Log manager (Správce logů, folder Logy-k-odeslani).\n",
),
}

def page(lang, t):
    href = f'mailto:{MAIL}?subject={quote(t["subject"])}&body={quote(t["body"])}'
    steps = "".join(f'<li class="card"><span class="ico">{ICONS[i-1]}</span><div><p class="num">{i}</p><h3>{h}</h3><p>{p}</p></div></li>'
                    for i, (h, p) in enumerate(t["steps"], 1))
    priv = f'<a href="/{lang}/privacy/">{t["priv"]}</a>'
    return head(lang, "bugs", t["title"], t["desc"]) + header(lang, "bugs") + f'''<main class="page bg">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <a class="btn-primary bg-mail" href="{href}">{ICON_MAIL}{t["btn"]}</a>
    <p class="bg-note">{t["btn_note"].replace("{mail}", f'<a href="mailto:{MAIL}">{MAIL}</a>')}</p>
  </section>
  <section class="section">
    <h2>{t["steps_h"]}</h2>
    <ol class="dl-steps">{steps}</ol>
  </section>
  <section class="section">
    <h2>{t["logs_h"]}</h2>
    <p>{t["logs"].replace("{priv}", priv)}</p>
  </section>
</main>
''' + foot()

if __name__ == "__main__":
    cs = dict(S["cs"]); body, subj = cs.pop("body"), cs.pop("subject")
    cs = nbsp(cs); cs["body"], cs["subject"] = body, subj   # do e-mailu nezlomitelné mezery nedávat
    S["cs"] = cs
    for lang, t in S.items():
        write(lang, "bugs", page(lang, t))
    print("ok")
