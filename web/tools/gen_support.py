"""Stránka Podpora / Support (public/{en,cs}/support/), skupina menu Vývoj (za Testováním).
    python3 web/tools/gen_support.py
Časté otázky + prosba o dobrovolný příspěvek (Honza 11.12.2026; texty směr A s lidskými otázkami).
QR Platba (SPD) na účet UCET, bez částky; obrázek vytvořen skriptem (qrcode), ověřit bankovní aplikací.
Odkazy v textech jako značky {hw} {status} {testing} {bugs} {reg} {mail}, doplní se až po nbsp()."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import head, header, foot, nbsp, write

QR = "/img/support/qr-podpora.png?v=4bc40f34a9"   # QR Platba (SPD) bez částky, zpráva PRISPEVEK NA VYVOJ ALIDADE (11.12.2026)
UCET = "154605897/0600"
IBAN = "CZ05 0600 0000 0001 5460 5897"   # pro platby ze zahraničí (25. 12. 2026); BIC podle číselníku ČNB
BIC = "AGBACZPP"

def _svg(d): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
ICON_HEART = _svg('<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>')
ICON_MAIL = _svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>')
ICON_Q = _svg('<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6"/><path d="M12 17h.01"/>')

S = {
"cs": dict(
 title="Podpora – Alidade",
 desc="Odpovědi na časté otázky o Alidade a možnost podpořit další vývoj.",
 label="Podpora", h1="Podpora",
 lead="Odpovědi na otázky, které dostáváme nejčastěji. Když tu svou nenajdete, napište nám na {mail}.",
 faq_n="01", faq_h="Časté otázky",
 faq=[
  ("Pruh instalace stojí a nic se neděje?",
   "Instalace nejčastěji selže ze dvou důvodů: vypadne internet, nebo deska nespolupracuje se SSD diskem. Poznáte to podle pruhu průběhu, který se přestane posouvat. Proto doporučujeme jen hardware, který jsme sami vyzkoušeli (stránka {hw}). Když si nevíte rady, ozvěte se přes stránku {bugs}."),
  ("Proč podporujete jen disk Patriot P320?",
   "Je to disk, který máme vyzkoušený. Že některé disky SSD s Rock Pi nebo Raspberry Pi nespolupracují, není chyba Alidade. Jde o popsaný problém těchto disků, který hlásí i další uživatelé (například u řady Patriot P310). Jiný disk proto před použitím vyzkoušejte."),
  ("Proč neuvádíte termíny?",
   "Každou funkci nejdřív ověřujeme na vlastní sestavě, často pod oblohou, a to záleží na počasí. Funkci vydáme, až spolehlivě funguje. Co je hotové a co ladíme, ukazuje stránka {status}."),
  ("Kdy bude další kolo testování?",
   "Přihlášky jsou nyní uzavřené. Další kolo oznámíme na stránce {testing}."),
  ("Proč Alidade nenastaví všechno za vás, třeba velikost ikon?",
   "Do systému zasahujeme co nejméně a nastavujeme jen to, co sestava nutně potřebuje. Vzhled plochy necháváme na vás. Ikonám na ploše doporučujeme velikost 44 (na Rock Pi 4A: Nastavení → Plocha → Velikost ikon)."),
  ("Plánujete podporu dalších zařízení?",
   "Dnes podporujeme montáže Sky-Watcher přes ovladač EQMod a ostření s protokolem Moonlite. Používáte jiné? Dejte hlas na stránce {vote}. Co chystáme, najdete na stránce {status}."),
  ("Proč je registrace povinná, když je Alidade zdarma?",
   "Registrace je zdarma a zabere vám pár minut. Nám ale řekne, kolik lidí Alidade skutečně používá a jaký je o ni zájem. Podle toho se rozhodujeme, kam směřovat další vývoj. Údaje z registrace nikomu nepředáváme, podrobnosti najdete na stránce {priv}."),
  ("Nepřišla vám licence?",
   "Licenci posíláme do 24 hodin od registrace. Pokud nepřišla, podívejte se do nevyžádané pošty, případně nám napište na {mail}. Registraci najdete na stránce {reg}."),
  ("Na jakých deskách a systémech Alidade běží?",
   "Na Rock Pi 4A se systémem Armbian (Xfce) a na Raspberry Pi 5 se systémem Raspberry Pi OS. Jiné sestavy instalace nepustí. Podrobnosti jsou na stránce {hw}."),
  ("V jakých jazycích je Alidade?",
   "V češtině a angličtině."),
 ],
 don_n="02", don_h="Podpořte vývoj",
 don_card_h="Alidade je zdarma",
 don_card_p="Vývoj ale zabral stovky hodin. Dobrovolný příspěvek nás potěší, motivuje do další práce a pomůže pokrýt provoz webu. I malý příspěvek na kávu se při probdělých nocích pod hvězdami hodí.",
 don_qr_soon="QR platbu sem brzy doplníme.",
 don_qr_alt="QR platba na dobrovolný příspěvek",
 don_qr_hint="Naskenujte v aplikaci své banky (jen české banky). Částku zvolte sami.",
 don_acc="Číslo účtu", don_home="Pouze pro platby z ČR", don_abroad="Pro platby ze zahraničí",
 don_copy="Kopírovat", don_copied="Zkopírováno", don_copyerr="Nepodařilo se",
 ask_h="Nenašli jste odpověď?",
 ask_p="Napište nám na {mail}. Chybu v programech nahlaste přes stránku {bugs}.",
 n_hw="Hardware", n_status="Stav vývoje", n_testing="Testování", n_bugs="Hlášení chyb", n_reg="Registrace desky", n_priv="Zpracování údajů",
),
"en": dict(
 title="Support – Alidade",
 desc="Answers to common questions about Alidade, and a way to support further development.",
 label="Support", h1="Support",
 lead="Answers to the questions we get most often. If yours is not here, write to us at {mail}.",
 faq_n="01", faq_h="Common questions",
 faq=[
  ("The installation progress bar has stopped and nothing is happening?",
   "Installation most often fails for one of two reasons: the internet connection drops, or the board does not work with the SSD drive. You can tell because the progress bar stops moving. That is why we recommend only hardware we have tested ourselves (see the {hw} page). If you are stuck, get in touch through the {bugs} page."),
  ("Why do you support only the Patriot P320 drive?",
   "It is the drive we have tested. When some SSDs do not work with Rock Pi or Raspberry Pi, it is not a fault of Alidade. It is a documented problem with those drives, reported by other users too (for example with the Patriot P310 series). Test any other drive before relying on it."),
  ("Why don't you give release dates?",
   "We first test every feature on our own rig, often under the sky, and that depends on the weather. A feature is released once it works reliably. The {status} page shows what is done and what we are fine-tuning."),
  ("When is the next round of testing?",
   "Applications are closed at the moment. We will announce the next round on the {testing} page."),
  ("Why doesn't Alidade set everything up for you, such as icon size?",
   "We change as little of the system as possible and set only what the rig really needs. The look of the desktop is up to you. For desktop icons we recommend size 44 (on Rock Pi 4A: Settings → Desktop → Icon size)."),
  ("Do you plan to support other devices?",
   "Today we support Sky-Watcher mounts through the EQMod driver and focusers using the Moonlite protocol. Using something else? Vote on the {vote} page. What we are preparing is on the {status} page."),
  ("Why is registration required if Alidade is free?",
   "Registration is free and takes you a few minutes. For us, though, it shows how many people actually use Alidade and how much interest there is. That helps us decide where to focus further development. We do not share registration data with anyone; details are on the {priv} page."),
  ("Your licence has not arrived?",
   "We send the licence within 24 hours of registration. If it has not arrived, check your spam folder, or write to us at {mail}. Registration is on the {reg} page."),
  ("Which boards and systems does Alidade run on?",
   "Rock Pi 4A with Armbian (Xfce) and Raspberry Pi 5 with Raspberry Pi OS. The installation will not run on other setups. Details are on the {hw} page."),
  ("Which languages is Alidade available in?",
   "Czech and English."),
 ],
 don_n="02", don_h="Support development",
 don_card_h="Alidade is free",
 don_card_p="Its development has taken hundreds of hours, though. A voluntary contribution makes us happy, motivates further work and helps cover the cost of running the website. Even the price of a coffee helps on those long nights under the stars.",
 don_qr_soon="We will add the QR payment here soon.",
 don_qr_alt="QR payment for a voluntary contribution",
 don_qr_hint="Scan it in your banking app (Czech banks). You choose the amount.",
 don_acc="Account number", don_home="Only for payments from the Czech Republic", don_abroad="For payments from abroad",
 don_copy="Copy", don_copied="Copied", don_copyerr="Copy failed",
 ask_h="Didn't find an answer?",
 ask_p="Write to us at {mail}. Report a bug in the programs through the {bugs} page.",
 n_hw="Hardware", n_status="Development status", n_testing="Testing", n_bugs="Bug reports", n_reg="Register board", n_priv="Data processing",
),
}
MAIL = "info@alidade.info"
ICON_COPY = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h8"/></svg>'

def links(lang, t, s):
    for k, slug in (("hw", "hardware"), ("status", "status"), ("testing", "testing"), ("bugs", "bugs"), ("reg", "register"), ("priv", "privacy")):
        s = s.replace("{" + k + "}", f'<a href="/{lang}/{slug}/">{t["n_" + k]}</a>')
    s = s.replace("{vote}", f'<a href="/{lang}/vote/">{"Hlasování" if lang == "cs" else "Vote"}</a>')
    return s.replace("{mail}", f'<a href="mailto:{MAIL}">{MAIL}</a>')

def page(lang, t):
    L = lambda s: links(lang, t, s)
    faq = "".join(f'<div class="card sp-q"><div><h3>{q}</h3><p>{L(a)}</p></div></div>' for q, a in t["faq"])
    if QR:
        # řádek s údajem a tlačítkem Kopírovat (copy.js); IBAN se kopíruje bez mezer
        row = lambda name, val: (f'<div class="sp-row"><span class="sp-k">{name}</span><span class="sp-acc">{val}</span>'
            f'<button type="button" class="sp-copy" hidden data-copy="{val.replace(" ", "")}" data-ok="{t["don_copied"]}" data-err="{t["don_copyerr"]}" aria-label="{t["don_copy"]}: {name}">'
            f'{ICON_COPY}<span class="cp-t" aria-live="polite">{t["don_copy"]}</span></button></div>')
        qr = (f'<figure class="sp-qr"><img src="{QR}" alt="{t["don_qr_alt"]}" width="200" height="200"><figcaption>{t["don_qr_hint"]}</figcaption></figure>'
              f'<div class="sp-pay"><p class="sp-abroad">{t["don_home"]}</p>{row(t["don_acc"], UCET)}<p class="sp-abroad">{t["don_abroad"]}</p>{row("IBAN", IBAN)}{row("BIC", BIC)}</div>')
    else:
        qr = f'<p class="sp-soon">{t["don_qr_soon"]}</p>'
    sec = lambda n, h, hid: f'<div class="feat-top"><div><p class="label">{n}</p><h2 id="{hid}">{h}</h2></div></div>'
    return head(lang, "support", t["title"], t["desc"]) + header(lang, "support") + f'''<main class="page dl sp">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{L(t["lead"])}</p>
  </section>
  <section class="section">
    {sec(t["faq_n"], t["faq_h"], "faq")}
    <div class="sp-list">{faq}</div>
  </section>
  <section class="section">
    {sec(t["don_n"], t["don_h"], "donate")}
    <div class="card card-accent sp-don"><span class="ico">{ICON_HEART}</span><div><h3>{t["don_card_h"]}</h3><p>{t["don_card_p"]}</p>{qr}</div></div>
  </section>
  <section class="section sp-ask">
    <div class="card"><span class="ico">{ICON_MAIL}</span><div><h3>{t["ask_h"]}</h3><p>{L(t["ask_p"])}</p></div></div>
  </section>
</main>
''' + foot('<script src="/copy.js"></script>\n')

if __name__ == "__main__":
    S["cs"] = nbsp(S["cs"])
    for lang, t in S.items():
        write(lang, "support", page(lang, t))
    print("ok")
