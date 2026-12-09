"""Stránka Testování / Testing (public/{en,cs}/testing/), skupina menu Vývoj.
    python3 web/tools/gen_testing.py
Honza 9.12.2026: probíhá testování, přihlášky jsou teď uzavřené; až se otevře další kolo, oznámíme to tady.
Při otevření dalšího kola přepsat STATE a texty (kdo, co dostane, jak se přihlásit)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import head, header, foot, nbsp, write

def _svg(d): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
ICON_TEST = _svg('<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.7 3h10.6a2 2 0 0 0 1.7-3l-5-9V3"/><path d="M7.5 15h9"/>')
ICON_BELL = _svg('<path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 0 1-3.4 0"/>')

S = {
"cs": dict(
 title="Testování – Alidade",
 desc="Alidade právě prochází testováním. Přihlášky jsou teď uzavřené.",
 label="Testování", h1="Testování",
 lead="Alidade právě testujeme s testery na jejich vlastních sestavách.",
 tag="Přihlášky uzavřené",
 card_h="Přihlášky jsou teď uzavřené",
 card_p="Do probíhajícího kola se už přihlásit nelze.",
 next_h="Další kolo",
 next_p="Až otevřeme další kolo testování, oznámíme to tady na této stránce.",
 bugs="Narazili jste na problém s Alidade? Napište nám přes stránku {bugs}.",
 bugs_name="Hlášení chyb",
),
"en": dict(
 title="Testing – Alidade",
 desc="Alidade is currently being tested. Applications are closed at the moment.",
 label="Testing", h1="Testing",
 lead="We are currently testing Alidade with testers on their own setups.",
 tag="Applications closed",
 card_h="Applications are closed at the moment",
 card_p="It is no longer possible to join the current round.",
 next_h="Next round",
 next_p="When we open the next round of testing, we will announce it here on this page.",
 bugs="Ran into a problem with Alidade? Let us know through the {bugs} page.",
 bugs_name="Bug reports",
),
}

def page(lang, t):
    bugs = t["bugs"].replace("{bugs}", f'<a href="/{lang}/bugs/">{t["bugs_name"]}</a>')
    return head(lang, "testing", t["title"], t["desc"]) + header(lang, "testing") + f'''<main class="page dl ts">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <div class="hw-grid cols-2 ts-grid">
      <div class="card card-accent"><span class="ico">{ICON_TEST}</span><div><span class="dev">{t["tag"]}</span><h3>{t["card_h"]}</h3><p>{t["card_p"]}</p></div></div>
      <div class="card"><span class="ico">{ICON_BELL}</span><div><h3>{t["next_h"]}</h3><p>{t["next_p"]}</p></div></div>
    </div>
    <p class="after">{bugs}</p>
  </section>
</main>
''' + foot()

if __name__ == "__main__":
    S["cs"] = nbsp(S["cs"])
    for lang, t in S.items():
        write(lang, "testing", page(lang, t))
    print("ok")
