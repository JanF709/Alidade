"""Stránky Registrace desky (public/{en,cs}/register/) a Zpracování údajů (public/{en,cs}/privacy/).
    python3 web/tools/gen_register.py
Formulář odesílá /register.js na POST /api/registrace (src/index.js): ověří Turnstile a pošle e-mail
na accounts@alidade.info (Cloudflare Email Sending, binding EMAIL). Web nic neukládá.
Programy na desce odkazují na https://alidade.info/registrace?kod=XXXX-XXXX-XXXX — adresa musí platit napořád
(Worker ji přesměruje na /cs/register/ nebo /en/register/ i s kódem).
Fakta: registrace zdarma a povinná (bez licence se balík nenainstaluje); licence = soubor .licence e-mailem, zdarma, bez časového
omezení, vázaná na desku; načtení v programu Aktualizace programů (Honza 4.12.2026).
Zpracování údajů: jméno, e-mail, kód desky; účel licence, evidence, informace k aktualizacím; do žádosti
o smazání; nepředává se (technicky Cloudflare a Seznam) (Honza 4.12.2026). Nejsme právníci."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import head, header, foot, nbsp, write

# Turnstile: veřejný klíč widgetu „Registrace desky“ (hostname alidade.info, Managed; 4.12.2026).
# Tajný klíč je secret TURNSTILE_SECRET ve Workeru alidade. Mimo alidade.info (náhled) přepne
# register.js na testovací klíč Cloudflaru a Worker náhledu ověřuje testovacím secretem.
SITEKEY = "0x4AAAAAAGgM5AUNH8DuVOak"
UPDATED = {"cs": "18. 12. 2026", "en": "18 December 2026"}
MAIL = "accounts@alidade.info"

S = {
"cs": dict(
 title="Registrace desky – Alidade",
 desc="Registrace desky pro programy Alidade. Zdarma, licenci vám pošleme e-mailem.",
 label="Registrace desky", h1="Registrace desky",
 lead="Registrace je zdarma. Bez ní nelze na desku nainstalovat programy Alidade ani jejich aktualizace. Vyplňte formulář a licenci pro vaši desku vám pošleme e-mailem.",
 f_code="Kód desky", f_code_hint="Kód najdete v programu Aktualizace programů pod tlačítkem Registrace. Má tvar XXXX-XXXX-XXXX.",
 f_code_from="Kód jsme převzali z odkazu z vaší desky.",
 f_name="Jméno", f_mail="E-mail", f_mail_hint="Na tuto adresu pošleme licenci.",
 f_note="Poznámka", f_opt="nepovinné",
 f_priv="Odesláním berete na vědomí, jak s údaji nakládáme: {priv}.",
 f_send="Odeslat registraci", f_sending="Odesílám…",
 ok_h="Děkujeme, registraci jsme přijali", ok_p="Licenci pošleme na adresu {mail}. Pokud do 24 hodin nepřijde, podívejte se prosím do složky s nevyžádanou poštou, případně nás kontaktujte na {info}.",
 e_code="Zkontrolujte kód desky, má tvar XXXX-XXXX-XXXX.", e_name="Vyplňte jméno.", e_mail="Zkontrolujte e-mail.",
 e_bot="Potvrďte prosím ověření, že nejste robot.",
 e_fail="Registraci se teď nepodařilo odeslat. Zkuste to prosím později, nebo nám napište na {m} a uveďte kód desky.",
 steps_h="Jak registrace probíhá",
 steps=[
  ("Odešlete kód desky", "Kód je vypálený v čipu desky, proto patří jen jí. Stačí ho odeslat formulářem výše, nebo e-mailem."),
  ("Licenci pošleme e-mailem", "Přijde jako soubor s příponou .licence. Licence je zdarma, bez časového omezení a platí jen pro vaši desku. Posíláme ji do 24 hodin. Pokud nepřijde, podívejte se do nevyžádané pošty, případně nám napište na {info}."),
  ("Načtěte licenci na desce", "Otevřete soubor dvojklikem, nebo ho načtěte v programu Aktualizace programů. Pak můžete nainstalovat balík programů Alidade a později i jeho aktualizace."),
 ],
 alt="Nechcete použít formulář? Pošlete kód desky a své jméno e-mailem na {m}. Licenci vám pošleme stejně.",
 why_h="Proč registrace",
 why="Díky registraci víme, kdo Alidade používá, a můžeme každé desce vydat její licenci. Programy Alidade jsou zdarma, jen bez licence je do desky nelze nainstalovat.",
 priv_link="Zpracování údajů",
 # Zpracování údajů
 p_title="Zpracování osobních údajů – Alidade", p_desc="Jak Alidade nakládá s osobními údaji z registrace desky, hlášení chyb a kontaktu.",
 p_label="Zpracování údajů", p_h1="Zpracování osobních údajů",
 p_lead="Při registraci desky, hlasování a hlášení chyb od vás dostáváme několik údajů. Tady najdete, jaké to jsou, k čemu je používáme a jaká máte práva.",
 p_upd="Naposledy aktualizováno",
 p_sec=[
  ("Kdo údaje zpracovává", ["Jan Filip, autor programů Alidade. Kontakt: {info}."]),
  ("Jaké údaje", ["Jméno, e-mailová adresa a kód desky. Případně i to, co sami napíšete do poznámky.", "Když nahlásíte chybu, také obsah vaší zprávy a přiložené logy z desky.", "Když nám napíšete e-mail, vaši adresu a obsah zprávy."]),
  ("K čemu je používáme", ["Vydání licence pro vaši desku.", "Evidence registrovaných desek.", "Informace k aktualizacím programů Alidade.", "Hledání příčiny nahlášených chyb.", "Odpověď na vaše dotazy."]),
  ("Jak dlouho je uchováváme", ["Dokud nepožádáte o jejich smazání. Stačí napsat na {info}.", "Logy z hlášení chyb smažeme po vyřešení problému, nejpozději do 3 měsíců."]),
  ("Hlasování o dalších zařízeních", ["Při hlasování ukládáme vaše volby a datum. E-mail je nepovinný. Pokud ho vyplníte, použijeme ho jen ke zprávě o stavu podpory a k domluvě o testování nebo zápůjčce, pokud je zaškrtnete.", "Hlasy jsou uložené v databázi Cloudflare v Evropské unii. E-mail smažeme, kdykoli o to požádáte na {info}."], "vote"),
  ("Komu je předáváme", ["Údaje nikomu nepředáváme. Technicky je zpracovávají Cloudflare (provoz webu, ochrana formulářů proti robotům, odeslání formuláře registrace a uložení hlasů) a Seznam (e-mailová schránka)."]),
  ("Web", ["Web nepoužívá cookies ani nástroje pro sledování návštěvnosti. Písma jsou uložená přímo u webu. Formuláře registrace a hlasování chrání Cloudflare Turnstile, který kvůli ověření zpracovává technické údaje o prohlížeči."]),
  ("Vaše práva", ["Máte právo na přístup ke svým údajům, jejich opravu a smazání a právo vznést námitku. Napište nám na {info}.", "Pokud si myslíte, že s údaji nenakládáme správně, můžete se obrátit na Úřad pro ochranu osobních údajů (uoou.gov.cz)."]),
 ],
),
"en": dict(
 title="Board registration – Alidade",
 desc="Register your board for the Alidade programs. Free of charge; we will email you the licence.",
 label="Board registration", h1="Board registration",
 lead="Registration is free. Without it, neither the Alidade programs nor their updates can be installed on the board. Fill in the form and we will email you the licence for your board.",
 f_code="Board code", f_code_hint="You will find the code in the Program updates program under the Registration button. It looks like XXXX-XXXX-XXXX.",
 f_code_from="The code was taken from the link on your board.",
 f_name="Name", f_mail="Email", f_mail_hint="We will send the licence to this address.",
 f_note="Note", f_opt="optional",
 f_priv="By sending the form you acknowledge how we handle your data: {priv}.",
 f_send="Send registration", f_sending="Sending…",
 ok_h="Thank you, we have received your registration", ok_p="We will send the licence to {mail}. If it has not arrived within 24 hours, please check your spam folder, or contact us at {info}.",
 e_code="Please check the board code; it looks like XXXX-XXXX-XXXX.", e_name="Please enter your name.", e_mail="Please check your email address.",
 e_bot="Please complete the check that you are not a robot.",
 e_fail="The registration could not be sent right now. Please try again later, or email us at {m} with your board code.",
 steps_h="How registration works",
 steps=[
  ("Send the board code", "The code is burned into the board's chip, so it belongs to that board only. Just send it with the form above or by email."),
  ("We email you the licence", "It arrives as a file with the .licence extension. The licence is free, does not expire and is valid only for your board. We send it within 24 hours. If it does not arrive, check your spam folder, or write to us at {info}."),
  ("Load the licence on the board", "Open the file with a double-click, or load it in the Program updates program. You can then install the Alidade program package and, later, its updates."),
 ],
 alt="Prefer not to use the form? Email your board code and name to {m}. We will send you the licence just the same.",
 why_h="Why register",
 why="Registration tells us who uses Alidade and lets us issue each board its own licence. The Alidade programs are free; without a licence they just cannot be installed on the board.",
 priv_link="Data processing",
 p_title="Personal data processing – Alidade", p_desc="How Alidade handles personal data from board registration, bug reports and contact.",
 p_label="Data processing", p_h1="Personal data processing",
 p_lead="When you register a board, vote or report a bug, we receive a few details from you. Here is what they are, what we use them for and what your rights are.",
 p_upd="Last updated",
 p_sec=[
  ("Who processes the data", ["Jan Filip, author of the Alidade programs. Contact: {info}."]),
  ("What data", ["Name, email address and board code, plus anything you write in the note.", "When you report a bug, also the content of your message and the logs from your board that you attach.", "When you email us, your address and the content of your message."]),
  ("What we use it for", ["Issuing the licence for your board.", "Keeping a record of registered boards.", "Information about updates to the Alidade programs.", "Finding the cause of reported bugs.", "Replying to your questions."]),
  ("How long we keep it", ["Until you ask us to delete it. Just write to {info}.", "Logs from bug reports are deleted once the problem is solved, within 3 months at the latest."]),
  ("Voting on more devices", ["When you vote, we store your choices and the date. Email is optional. If you enter it, we use it only to update you on support and to arrange testing or a loan if you tick those options.", "Votes are stored in a Cloudflare database in the European Union. We delete your email whenever you ask us to at {info}."], "vote"),
  ("Who we share it with", ["We do not share your data with anyone. Technically it is processed by Cloudflare (website hosting, protecting the forms against bots, sending the registration form and storing votes) and Seznam (email mailbox)."]),
  ("Website", ["The website uses no cookies and no visitor tracking tools. Fonts are hosted on the website itself. The registration and voting forms are protected by Cloudflare Turnstile, which processes technical browser data for the check."]),
  ("Your rights", ["You have the right to access, correct and delete your data and to object to its processing. Write to us at {info}.", "If you believe we are not handling your data correctly, you can contact the Czech data protection authority (Úřad pro ochranu osobních údajů, uoou.gov.cz)."]),
 ],
),
}

ICON_OK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 9.5"/></svg>'
ICON_ERR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5M12 16.5h.01"/></svg>'

def _svg(d): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
STEP_ICONS = [
    _svg('<path d="M21 3L10 14"/><path d="M21 3l-7 18-4-7-7-4z"/>'),                       # odeslat
    _svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),     # e-mail
    _svg('<circle cx="8" cy="12" r="4"/><path d="M12 12h9M18 12v3M15 12v2"/>'),             # licence (klíč)
]

def mail_a(m): return f'<a href="mailto:{m}">{m}</a>'

def register(lang, t):
    priv = f'<a href="/{lang}/privacy/">{t["priv_link"]}</a>'
    steps = "".join(f'<li class="card"><span class="ico">{STEP_ICONS[i-1]}</span><div><p class="num">{i}</p><h3>{h}</h3><p>{p.replace("{info}", mail_a("info@alidade.info"))}</p></div></li>'
                    for i, (h, p) in enumerate(t["steps"], 1))
    msgs = dict(code=t["e_code"], name=t["e_name"], mail=t["e_mail"], bot=t["e_bot"],
                fail=t["e_fail"].replace("{m}", mail_a(MAIL)), sending=t["f_sending"], send=t["f_send"],
                okp=t["ok_p"].replace("{info}", mail_a("info@alidade.info")))
    data = " ".join(f'data-m-{k}="{v.replace(chr(34), "&quot;")}"' for k, v in msgs.items())
    return head(lang, "register", t["title"], t["desc"]) + header(lang, "register") + f'''<main class="page rg">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <form class="card rg-form" id="rg-form" novalidate {data}>
      <div class="rg-field">
        <label for="rg-kod">{t["f_code"]}</label>
        <input id="rg-kod" name="kod" type="text" inputmode="text" autocomplete="off" spellcheck="false" maxlength="14" placeholder="XXXX-XXXX-XXXX" aria-describedby="rg-kod-hint" required>
        <p class="rg-hint" id="rg-kod-hint" data-from="{t["f_code_from"]}">{t["f_code_hint"]}</p>
      </div>
      <div class="rg-field">
        <label for="rg-jmeno">{t["f_name"]}</label>
        <input id="rg-jmeno" name="jmeno" type="text" autocomplete="name" maxlength="100" required>
      </div>
      <div class="rg-field">
        <label for="rg-email">{t["f_mail"]}</label>
        <input id="rg-email" name="email" type="email" autocomplete="email" maxlength="200" aria-describedby="rg-email-hint" required>
        <p class="rg-hint" id="rg-email-hint">{t["f_mail_hint"]}</p>
      </div>
      <div class="rg-field">
        <label for="rg-pozn">{t["f_note"]} <span class="rg-opt">({t["f_opt"]})</span></label>
        <textarea id="rg-pozn" name="poznamka" rows="3" maxlength="1000"></textarea>
      </div>
      <div class="rg-hp" aria-hidden="true"><label for="rg-web">Web</label><input id="rg-web" name="web" type="text" tabindex="-1" autocomplete="off"></div>
      <div class="cf-turnstile" data-sitekey="{SITEKEY}" data-theme="dark" data-language="{lang}" data-size="flexible"></div>
      <p class="rg-priv">{t["f_priv"].replace("{priv}", priv)}</p>
      <p class="rg-err" id="rg-err" role="alert" hidden></p>
      <button class="btn-primary rg-send" type="submit" id="rg-send">{t["f_send"]}</button>
    </form>
    <div class="card card-accent rg-ok" id="rg-ok" role="status" tabindex="-1" hidden>
      <span class="ico">{ICON_OK}</span>
      <div><h2>{t["ok_h"]}</h2><p id="rg-ok-p"></p></div>
    </div>
    <p class="rg-alt">{t["alt"].replace("{m}", mail_a(MAIL))}</p>
  </section>
  <section class="section">
    <h2>{t["steps_h"]}</h2>
    <ol class="dl-steps">{steps}</ol>
  </section>
  <section class="section">
    <h2>{t["why_h"]}</h2>
    <p>{t["why"]}</p>
  </section>
</main>
''' + foot('<script src="/register.js"></script>\n<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>\n')

def privacy(lang, t):
    secs = ""
    for i, (h, ps, *sid) in enumerate(t["p_sec"]):
        if i == 2:                                   # „K čemu je používáme“ jako odrážky
            body = '<ul class="dl-list">' + "".join(f"<li>{p}</li>" for p in ps) + "</ul>"
        else:
            body = "".join(f"<p>{p}</p>" for p in ps)
        idattr = f' id="{sid[0]}"' if sid else ""
        secs += f'<section class="pv-sec"{idattr}><h2>{h}</h2>{body}</section>\n'
    secs = secs.replace("{info}", mail_a("info@alidade.info"))
    return head(lang, "privacy", t["p_title"], t["p_desc"]) + header(lang, "privacy") + f'''<main class="page pv">
  <section class="section">
    <p class="label">{t["p_label"]}</p>
    <h1>{t["p_h1"]}</h1>
    <p class="lead">{t["p_lead"]}</p>
    <p class="dv-upd">{t["p_upd"]}: <time datetime="2026-12-18">{UPDATED[lang]}</time></p>
  </section>
  <section class="section pv-body">
{secs}  </section>
</main>
''' + foot()

if __name__ == "__main__":
    S["cs"] = nbsp(S["cs"])
    for lang, t in S.items():
        write(lang, "register", register(lang, t))
        write(lang, "privacy", privacy(lang, t))
    print("ok")
