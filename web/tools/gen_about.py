"""Stránka O projektu / About (public/{en,cs}/about/), skupina menu Alidade (za Funkcemi).
    python3 web/tools/gen_about.py
Honza 20.12.2026: kdo za Alidade stojí (Jan Filip) a proč vznikla; neduplikovat Proč Alidade (co Alidade umí a proč ji používat)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import head, header, foot, nbsp, write
from gen_download import keep

def _svg(d): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
ICON_USER = _svg('<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>')
ICON_MAIL = _svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>')

S = {
"cs": dict(
 title="O projektu – Alidade",
 desc="Kdo stojí za Alidade a jak vznikla: sada programů pro astrofotografii, kterou vyvíjí Jan Filip.",
 label="O projektu", h1="O projektu",
 lead="Alidade vyvíjí Jan Filip z Česka. Vznikla jako řídicí počítač pro jeho vlastní astrofotografickou sestavu.",
 sec=[
  ("Jak to začalo", [
    "Na začátku byl jeden Rock Pi 4A u dalekohledu, montáž Sky-Watcher, fotoaparát Canon a ostření s protokolem Moonlite. Cílem byla sestava, ke které v terénu stačí připojit napájení a montáž.",
    "Programy pro ni vznikaly postupně, vždy podle toho, co bylo při focení opravdu potřeba."]),
  ("Ze sestavy sada programů", [
    "Z programů pro jednu sestavu se stala sada, kterou si může nainstalovat každý na Rock Pi 4 nebo Raspberry Pi 5. Testujeme ji s testery na jejich vlastních sestavách. Co Alidade umí a proč ji používat, popisuje stránka {why}."]),
  ("Proč zdarma", [
    "Alidade je zdarma a není to podnikání. Registraci chceme proto, abychom věděli, kolik lidí Alidade používá. Vývoj můžete podpořit dobrovolným příspěvkem na stránce {sup}."]),
  ("Název", [
    "Alidáda je zaměřovací pravítko s průhledítky, které bývalo součástí astrolábu a dalších starých měřicích přístrojů. Jejím motivem je i logo."]),
 ],
 who_h="Autor", who_p="Jan Filip",
 mail_h="Kontakt", mail_p="Dotazy, nápady i chyby v překladu posílejte na {info}.",
 why_name="Proč Alidade", sup_name="Podpora",
),
"en": dict(
 title="About – Alidade",
 desc="Who is behind Alidade and how it started: an astrophotography software suite developed by Jan Filip.",
 label="About", h1="About the project",
 lead="Alidade is developed by Jan Filip from the Czech Republic. It started as the control computer for his own astrophotography setup.",
 sec=[
  ("How it started", [
    "It began with a single Rock Pi 4A at the telescope, a Sky-Watcher mount, a Canon camera and a focuser using the Moonlite protocol. The aim was a setup that needs nothing more than power and the mount connected in the field.",
    "The programs for it were written step by step, always for what was really needed during an imaging night."]),
  ("From one setup to a program suite", [
    "The programs for one setup grew into a suite that anyone can install on a Rock Pi 4 or a Raspberry Pi 5. We are testing it with testers on their own setups. What Alidade can do and why to use it is described on the {why} page."]),
  ("Why it is free", [
    "Alidade is free and it is not a business. We ask for registration so that we know how many people use Alidade. You can support development with a voluntary contribution on the {sup} page."]),
  ("The name", [
    "An alidade is a sighting rule with two sights, once part of the astrolabe and other old measuring instruments. The logo is based on it too."]),
 ],
 who_h="Author", who_p="Jan Filip",
 mail_h="Contact", mail_p="Send questions, ideas and translation mistakes to {info}.",
 why_name="Why Alidade", sup_name="Support",
),
}

def page(lang, t):
    secs = ""
    for h, ps in t["sec"]:
        secs += f'<section class="pv-sec"><h2>{h}</h2>' + "".join(f"<p>{p}</p>" for p in ps) + '</section>\n'
    rep = lambda x: (x.replace("{why}", f'<a href="/{lang}/why/">{t["why_name"]}</a>')
                      .replace("{sup}", f'<a href="/{lang}/support/">{t["sup_name"]}</a>')
                      .replace("{info}", '<a href="mailto:info@alidade.info">info@alidade.info</a>'))
    return head(lang, "about", t["title"], t["desc"]) + header(lang, "about") + f'''<main class="page dl ab pv">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <div class="hw-grid cols-2 ab-grid">
      <div class="card card-accent"><span class="ico">{ICON_USER}</span><div><h3>{t["who_h"]}</h3><p>{t["who_p"]}</p></div></div>
      <div class="card"><span class="ico">{ICON_MAIL}</span><div><h3>{t["mail_h"]}</h3><p>{rep(t["mail_p"])}</p></div></div>
    </div>
  </section>
  <section class="section pv-body">
{rep(secs)}  </section>
</main>
''' + foot()

if __name__ == "__main__":
    S["cs"] = nbsp(S["cs"])
    S = {k: keep(v) for k, v in S.items()}
    for lang, t in S.items():
        write(lang, "about", page(lang, t))
    print("ok")
