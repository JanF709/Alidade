"""Stránka Hlasování / Vote (public/{en,cs}/vote/) — hlasování o dalších montážích a ostřeních.
    python3 web/tools/gen_vote.py
Formulář odesílá /vote.js na POST /api/hlasovani (src/index.js): ověří Turnstile a pošle hlas e-mailem
na accounts@alidade.info (stejně jako registrace). Web nic neukládá, tabulku vede Honza (18.12.2026).
Klíče voleb (MONTAZE, OSTRENI) musí sedět s MONTAZE / OSTRENI v src/index.js.
Fakta (Honza 18.12.2026): podpora jen Sky-Watcher přes EQMod a ostření s protokolem Moonlite; další
zařízení přes INDI; nejdřív ostření, autofokus a najetí na cíl, rozšíření potom; při více hlasech se tím
budeme zabývat; e-mail nepovinný (zpráva o stavu), zápůjčka a testování vyžadují e-mail. Bez termínů."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import head, header, foot, nbsp, write
from gen_register import SITEKEY, ICON_OK, mail_a

# (klíč, název) — klíč „jiny“ otevře povinné textové pole
MONTAZE = [("zwo-am", "ZWO AM3 / AM5"), ("celestron", "Celestron"), ("ioptron", "iOptron")]
OSTRENI = [("zwo-eaf", "ZWO EAF"), ("myfp2", None), ("pegasus", "Pegasus Astro")]

S = {
"cs": dict(
 title="Hlasování o dalších zařízeních – Alidade",
 desc="Alidade podporuje montáže Sky-Watcher (EQMod) a ostření s protokolem Moonlite. Hlasujte, jaká další zařízení přidat.",
 label="Hlasování", h1="Hlasujte o dalších zařízeních",
 lead="Alidade dnes podporuje montáže Sky-Watcher přes ovladač EQMod a motorové ostření s protokolem Moonlite. Používáte jiné? Dejte nám hlas.",
 myfp2="myFocuserPro2 a podobné (např. Gemini)",
 g_mount="Montáž", g_focus="Ostření", other="Jiný výrobce", other_ph="Napište výrobce a model",
 f_mail="E-mail", f_opt="nepovinné", f_mail_hint="Napíšeme vám, jak to s podporou vypadá.",
 f_lend="Zařízení vám můžu zapůjčit k vyzkoušení.",
 f_test="Jsem ochoten pomoci s testováním.",
 f_test_hint="Zařízení, která nemáme, bez vás nevyzkoušíme. Složitého nastavování se bát nemusíte: dostanete od nás plnou podporu a ke každému kroku přesné vysvětlení, co a proč udělat. Nejdřív zařízení jen bezpečně prověří náš program a zjistí, jak s ním komunikovat. V tomto kroku nedojde k žádnému pohybu či přepsání nastavení. O dalších krocích vás budeme informovat. Výsledky nám pošlete jedním souborem. Ozveme se, až se do vašeho zařízení pustíme.",
 f_need_mail="Pro zápůjčku a testování vyplňte e-mail, jinak se vám nemůžeme ozvat.",
 f_priv="E-mail použijeme jen ke zprávě o stavu podpory a k domluvě o testování nebo zápůjčce. Na požádání ho smažeme. Více ve {priv}.",
 priv_link="Zpracování údajů",
 f_send="Odeslat hlas", f_sending="Odesílám…",
 ok_h="Děkujeme za hlas", ok_p="Hlas jsme přijali. Pokud jste vyplnili e-mail, ozveme se vám se zprávou o stavu podpory.",
 e_pick="Vyberte aspoň jednu montáž nebo ostření.", e_other="Napište prosím výrobce a model.",
 e_mail="Zkontrolujte e-mail.", e_need_mail="Pro zápůjčku a testování vyplňte e-mail.",
 e_bot="Potvrďte prosím ověření, že nejste robot.",
 e_fail="Hlas se teď nepodařilo odeslat. Zkuste to prosím později, nebo nám napište na {m}.",
 why_h="Proč podporujeme jen tato zařízení",
 why=["Každé zařízení nejdřív sami vyzkoušíme na vlastní sestavě, často pod oblohou. Podporujeme jen to, co máme ověřené.",
      "Další montáže a ostření chceme připojit přes INDI, které pro většinu zařízení ovladače má. I tak to znamená hodně práce a zkoušení.",
      "Teď dokončujeme ostření, autofokus a najetí na cíl. Rozšíření přijde potom."],
 need_h="Proč potřebujeme váš hlas",
 need="Bez zpětné vazby nevíme, co opravdu používáte. Když se u nějakého zařízení sejde víc hlasů, budeme se jím zabývat.",
),
"en": dict(
 title="Vote for more devices – Alidade",
 desc="Alidade supports Sky-Watcher mounts (EQMod) and focusers using the Moonlite protocol. Vote for the devices we should add next.",
 label="Vote", h1="Vote for more devices",
 lead="Today Alidade supports Sky-Watcher mounts through the EQMod driver and motorised focusers using the Moonlite protocol. Using something else? Give us your vote.",
 myfp2="myFocuserPro2 and similar (e.g. Gemini)",
 g_mount="Mount", g_focus="Focuser", other="Another manufacturer", other_ph="Enter the manufacturer and model",
 f_mail="Email", f_opt="optional", f_mail_hint="We will let you know how support is coming along.",
 f_lend="I can lend you the device for testing.",
 f_test="I am willing to help with testing.",
 f_test_hint="We cannot try devices we do not have without your help. There is no need to worry about complicated setup: you get our full support and a clear explanation of what to do at each step and why. First our program only checks the device safely and works out how to communicate with it. Nothing moves and no settings are changed in this step. We will keep you informed about the next steps. You send us the results in a single file. We will get in touch once we start on your device.",
 f_need_mail="To lend a device or help with testing, please enter your email, otherwise we cannot contact you.",
 f_priv="We use your email only to update you on support and to arrange testing or a loan. We delete it on request. More in {priv}.",
 priv_link="Data processing",
 f_send="Send vote", f_sending="Sending…",
 ok_h="Thank you for your vote", ok_p="We have received your vote. If you entered your email, we will send you an update on support.",
 e_pick="Choose at least one mount or focuser.", e_other="Please enter the manufacturer and model.",
 e_mail="Please check your email address.", e_need_mail="To lend a device or help with testing, please enter your email.",
 e_bot="Please confirm that you are not a robot.",
 e_fail="Your vote could not be sent right now. Please try again later, or write to us at {m}.",
 why_h="Why we support only these devices",
 why=["We first test every device ourselves on our own rig, often under the sky. We only support what we have verified.",
      "We want to connect more mounts and focusers through INDI, which has drivers for most devices. Even so, it means a lot of work and testing.",
      "Right now we are finishing focusing, autofocus and going to a target. Wider support comes after that."],
 need_h="Why we need your vote",
 need="Without feedback we do not know what you actually use. When a device gets more votes, we will look into it.",
),
}

ICON_VOTE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h9"/></svg>'

def group(name, title, items, t, other_id):
    opts = "".join(f'<label class="vt-opt"><input type="checkbox" name="{name}" value="{k}"><span>{v or t["myfp2"]}</span></label>' for k, v in items)
    opts += (f'<label class="vt-opt"><input type="checkbox" name="{name}" value="jiny" data-other="{other_id}"><span>{t["other"]}</span></label>'
             f'<input class="vt-other" id="{other_id}" name="{other_id.replace("vt-", "")}" type="text" maxlength="120" placeholder="{t["other_ph"]}" aria-label="{t["other_ph"]}" hidden>')
    return f'<fieldset class="vt-group"><legend>{title}</legend>{opts}</fieldset>'

def page(lang, t):
    priv = f'<a href="/{lang}/privacy/#vote">{t["priv_link"]}</a>'
    msgs = dict(pick=t["e_pick"], other=t["e_other"], mail=t["e_mail"], needmail=t["e_need_mail"], bot=t["e_bot"],
                fail=t["e_fail"].replace("{m}", mail_a("info@alidade.info")), sending=t["f_sending"], send=t["f_send"])
    data = " ".join(f'data-m-{k}="{v.replace(chr(34), "&quot;")}"' for k, v in msgs.items())
    why = "".join(f"<li>{p}</li>" for p in t["why"])
    return head(lang, "vote", t["title"], t["desc"]) + header(lang, "vote") + f'''<main class="page vt">
  <section class="section">
    <p class="label">{t["label"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <form class="card vt-form" id="vt-form" novalidate {data}>
      <div class="vt-groups">
        {group("montaz", t["g_mount"], MONTAZE, t, "vt-montaz_jina")}
        {group("ostreni", t["g_focus"], [(k, v) for k, v in OSTRENI], t, "vt-ostreni_jine")}
      </div>
      <div class="rg-field">
        <label for="vt-email">{t["f_mail"]} <span class="rg-opt">({t["f_opt"]})</span></label>
        <input id="vt-email" name="email" type="email" autocomplete="email" maxlength="200" aria-describedby="vt-email-hint">
        <p class="rg-hint" id="vt-email-hint">{t["f_mail_hint"]}</p>
      </div>
      <div class="vt-checks">
        <label class="vt-opt"><input type="checkbox" name="zapujcka" value="1"><span>{t["f_lend"]}</span></label>
        <label class="vt-opt vt-test"><input type="checkbox" name="testovani" value="1" aria-describedby="vt-test-hint"><span><b>{t["f_test"]}</b><br><span class="rg-hint" id="vt-test-hint">{t["f_test_hint"]}</span></span></label>
        <p class="rg-hint vt-need" id="vt-need" hidden>{t["f_need_mail"]}</p>
      </div>
      <div class="rg-hp" aria-hidden="true"><label for="vt-web">Web</label><input id="vt-web" name="web" type="text" tabindex="-1" autocomplete="off"></div>
      <div class="cf-turnstile" data-sitekey="{SITEKEY}" data-theme="dark" data-language="{lang}" data-size="flexible"></div>
      <p class="rg-priv">{t["f_priv"].replace("{priv}", priv)}</p>
      <p class="rg-err" id="vt-err" role="alert" hidden></p>
      <button class="btn-primary rg-send" type="submit" id="vt-send">{t["f_send"]}</button>
    </form>
    <div class="card card-accent rg-ok" id="vt-ok" role="status" tabindex="-1" hidden>
      <span class="ico">{ICON_OK}</span>
      <div><h2>{t["ok_h"]}</h2><p>{t["ok_p"]}</p></div>
    </div>
  </section>
  <section class="section">
    <h2>{t["why_h"]}</h2>
    <ul class="dl-list">{why}</ul>
  </section>
  <section class="section">
    <div class="card card-accent vt-need-card"><span class="ico">{ICON_VOTE}</span><div><h2>{t["need_h"]}</h2><p>{t["need"]}</p></div></div>
  </section>
</main>
''' + foot('<script src="/vote.js"></script>\n<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>\n')

if __name__ == "__main__":
    S["cs"] = nbsp(S["cs"])
    for lang, t in S.items():
        write(lang, "vote", page(lang, t))
    print("ok")
