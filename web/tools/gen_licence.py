"""Stránka Licence (public/{en,cs}/licence/), mimo menu (jako Zpracování údajů) — odkaz v patičce úvodu,
na Ke stažení (oddíl Licence) a na Registraci desky.
    python3 web/tools/gen_licence.py
Podmínky odsouhlasil Honza 20.12.2026: zdarma pro osobní a nekomerční použití a pro vzdělávací instituce,
komerční využití po domluvě; sestavení počítače s Alidade jen pro osobní a vzdělávací účely, prodej = komerční; šířit jen odkazem na web
(záruka nejnovější verze); zákaz úprav, zpětného překladu a obcházení licence; cizí programy mají své licence.
Při změně textu přepsat UPDATED a UPDATED_ISO."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import head, header, foot, nbsp, write

UPDATED = {"cs": "1. 1. 2027", "en": "1 January 2027"}
UPDATED_ISO = "2027-01-01"
INFO = '<a href="mailto:info@alidade.info">info@alidade.info</a>'
# odkazy jen přes značky — nbsp() by v češtině dala pevnou mezeru i do „<a href“
NGC = '<a href="https://github.com/mattiaverga/OpenNGC">OpenNGC</a>'
HYG = '<a href="https://codeberg.org/astronexus/athyg">AT-HYG</a>'
CCBYSA = '<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>'

S = {
"cs": dict(
 title="Licence – Alidade",
 desc="Podmínky používání programů Alidade: zdarma pro osobní a nekomerční použití i pro vzdělávací instituce.",
 label="Licence", h1="Licence Alidade",
 lead="Alidade je zdarma. Tady najdete, za jakých podmínek ji můžete používat.",
 upd="Platí od",
 sec=[
  ("Kdo smí Alidade používat", [
    "Kdokoli pro osobní a nekomerční použití, zdarma.",
    "Školy a další vzdělávací instituce, také zdarma.",
    "Komerční využití je možné jen po domluvě. Napište nám na {info}.",
    "Počítač s Alidade, třeba podle našeho návrhu zapojení, si můžete sestavit pro osobní nebo vzdělávací účely. Každá deska potřebuje vlastní registraci.",
    "Sestavování a prodej počítačů s Alidade je komerční využití. Bez domluvy není dovolené."]),
  ("Registrace a licence desky", [
    "Licence je zdarma a bez časového omezení. Platí pro jednu desku, ke které ji vydáme podle kódu desky z {reg}.",
    "Bez registrace se balík programů ani jeho aktualizace na desku nenainstalují."]),
  ("Stahování a sdílení", [
    "Alidade stahujte jen ze stránky {dl}. Soubory Alidade dál nešiřte. Když chcete Alidade někomu doporučit, pošlete mu odkaz na tento web. Tak bude mít vždy nejnovější a ověřenou verzi."]),
  ("Co není dovoleno", [
    "Upravovat programy Alidade, zpětně je překládat (dekompilovat) nebo obcházet kontrolu licence.",
    "Nastavení programů si samozřejmě měnit můžete."]),
  ("Cizí programy", [
    "INDI, PHD2, EqmodGui, Watney a další programy, které System Setup instaluje, nejsou součástí Alidade. Řídí se vlastními licencemi (např. GNU GPL, LGPL nebo BSD) a tato licence je nijak neomezuje.",
    "Jejich přehled najdete na desce v programu Credits &amp; Licences (Autoři a licence) a ve složce licence v ZIPu System Setupu.",
    "Katalog objektů v Ovládání montáže vychází z databáze {ngc} (Mattia Verga), licence {ccbysa}, upraveno. Upravený katalog je pod stejnou licencí.",
    "Katalog hvězd v Polárním zarovnání je výběr z databáze {hyg} (David Nash, The Astronomy Nexus), licence {ccbysa}, upraveno. Upravený katalog je pod stejnou licencí."]),
  ("Bez záruky", [
    "Alidade poskytujeme tak, jak je, bez záruky. Programy ovládají montáž, ostření a fotoaparát. Používání je na vaše riziko a za škody na vybavení ani za ztrátu dat neodpovídáme."]),
  ("Osobní údaje", [
    "Jak nakládáme s údaji z registrace, popisuje stránka {priv}."]),
  ("Změny a ukončení", [
    "Když podmínky porušíte, licence zaniká.",
    "Podmínky můžeme změnit. Platí vždy znění na této stránce."]),
  ("Autor", [
    "Jan Filip. Kontakt: {info}."]),
 ],
 reg_name="registrace desky", dl_name="Ke stažení", priv_name="Zpracování údajů",
),
"en": dict(
 title="Licence – Alidade",
 desc="Terms of use for the Alidade programs: free for personal and non-commercial use and for educational institutions.",
 label="Licence", h1="Alidade licence",
 lead="Alidade is free. Here are the terms under which you can use it.",
 upd="Effective from",
 sec=[
  ("Who may use Alidade", [
    "Anyone, free of charge, for personal and non-commercial use.",
    "Schools and other educational institutions, also free of charge.",
    "Commercial use is possible only by agreement. Write to us at {info}.",
    "You may build a computer with Alidade, for example following our wiring design, for personal or educational purposes. Each board needs its own registration.",
    "Building and selling computers with Alidade is commercial use and is not allowed without agreement."]),
  ("Registration and board licence", [
    "The licence is free and has no time limit. It applies to one board, for which we issue it based on the board code from {reg}.",
    "Without registration, neither the program package nor its updates will install on the board."]),
  ("Downloading and sharing", [
    "Download Alidade only from the {dl} page. Please do not pass Alidade files on. If you want to recommend Alidade to someone, send them a link to this website, so they always get the latest, verified version."]),
  ("What is not allowed", [
    "Modifying the Alidade programs, decompiling them or circumventing the licence check.",
    "You are of course free to change the program settings."]),
  ("Third-party programs", [
    "INDI, PHD2, EqmodGui, Watney and the other programs installed by System Setup are not part of Alidade. They are covered by their own licences (e.g. GNU GPL, LGPL or BSD), and this licence does not restrict them in any way.",
    "You will find an overview on the board in Credits &amp; Licences and in the licence folder in the System Setup ZIP.",
    "The object catalogue in Mount Control is based on the {ngc} database (Mattia Verga), licensed under {ccbysa}, modified. The modified catalogue is under the same licence.",
    "The star catalogue in Polar Alignment is a selection from the {hyg} database (David Nash, The Astronomy Nexus), licensed under {ccbysa}, modified. The modified catalogue is under the same licence."]),
  ("No warranty", [
    "Alidade is provided as is, without warranty. The programs control the mount, the focuser and the camera. You use them at your own risk, and we are not liable for damage to equipment or loss of data."]),
  ("Personal data", [
    "How we handle registration data is described on the {priv} page."]),
  ("Changes and termination", [
    "If you breach these terms, the licence ends.",
    "We may change these terms. The version on this page always applies."]),
  ("Author", [
    "Jan Filip. Contact: {info}."]),
 ],
 reg_name="board registration", dl_name="Download", priv_name="Data processing",
),
}

def page(lang, t):
    secs = ""
    for h, ps in t["sec"]:
        body = "".join(f"<p>{p}</p>" for p in ps)
        secs += f'<section class="pv-sec"><h2>{h}</h2>{body}</section>\n'
    secs = (secs.replace("{info}", INFO)
                .replace("{reg}", f'<a href="/{lang}/register/">{t["reg_name"]}</a>')
                .replace("{dl}", f'<a href="/{lang}/download/">{t["dl_name"]}</a>')
                .replace("{priv}", f'<a href="/{lang}/privacy/">{t["priv_name"]}</a>')
                .replace("{ngc}", NGC).replace("{hyg}", HYG).replace("{ccbysa}", CCBYSA))
    return head(lang, "licence", t["title"], t["desc"]) + header(lang, "licence") + f'''<main class="page pv">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <p class="dv-upd">{t["upd"]}: <time datetime="{UPDATED_ISO}">{UPDATED[lang]}</time></p>
  </section>
  <section class="section pv-body">
{secs}  </section>
</main>
''' + foot()

if __name__ == "__main__":
    S["cs"] = nbsp(S["cs"])
    for lang, t in S.items():
        write(lang, "licence", page(lang, t))
    print("ok")
