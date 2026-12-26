// Alidade web — Worker
// Statické soubory jsou ve složce public/ (Cloudflare Workers Static Assets).
// Ostrý web: Worker běží jen pro "/", "/registrace", "/registration" a "/api/*" (run_worker_first).
//  - "/" přesměruje na jazykovou verzi (výchozí angličtina; čeština a slovenština prohlížeče vede na /cs/).
//    Prohlížeč (posílá Accept-Language) dostane 302. Kdo jazyk neposílá (vyhledávače), dostane trvalé 301 na /en/ —
//    s 302 si Google za hlavní adresu vybral kořen, který sám indexovat nejde, a úvod v něm chyběl (26.12.2026).
//  - "/registrace?kod=…" (odkaz z programů na desce — adresa musí platit napořád) přesměruje
//    na /cs/register/ nebo /en/register/ a kód nechá v adrese.
//  - POST /api/registrace: formulář registrace desky → ověření Turnstile → e-mail autorovi
//    (Cloudflare Email Sending, binding EMAIL). Nic se neukládá.
//  - POST /api/hlasovani: hlasování o dalších zařízeních → ověření Turnstile → e-mail autorovi
//    (stejně jako registrace; hlasy si Honza vede v tabulce, web nic neukládá — 18.12.2026).
// Náhled (SITE_ENV = "preview"): Worker běží pro všechny adresy, přidává hlavičku X-Robots-Tag
// a na /robots.txt vrací Disallow: / (ostrý web má statický public/robots.txt se sitemapou).

const PRIJEMCE = "accounts@alidade.info";
const ODESILATEL = { email: "registrace@alidade.info", name: "Alidade – registrace" };
// Hlasování jde ze stejné ověřené adresy (jen jiné jméno), na stejnou schránku.
const ODESILATEL_HLAS = { email: "registrace@alidade.info", name: "Alidade – hlasování" };
const RE_KOD = /^[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}$/;
const RE_MAIL = /^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]+$/;
// Testovací tajný klíč Cloudflaru (vždy projde) — vždy na náhledu; ostrý web bere secret TURNSTILE_SECRET.
const TURNSTILE_TEST_SECRET = "1x0000000000000000000000000000000AA";

function jazyk(request) {
  // Programy na desce posílají jazyk Alidade v odkazu (&lang=cs / en, aktualizátor 0.10.1) — má přednost
  // před jazykem prohlížeče (na desce může být prohlížeč v jiném jazyce než Alidade).
  const q = new URL(request.url).searchParams.get("lang");
  if (q === "cs" || q === "en") return q;
  const l = (request.headers.get("accept-language") || "").toLowerCase();
  return l.startsWith("cs") || l.startsWith("sk") ? "cs" : "en";
}

// Hlasování: povolené volby (klíče musí sedět s formulářem v tools/gen_vote.py); názvy jdou do e-mailu.
const MONTAZE = { "zwo-am": "ZWO AM3 / AM5", "celestron": "Celestron", "ioptron": "iOptron", "jiny": "Jiný výrobce" };
const OSTRENI = { "zwo-eaf": "ZWO EAF", "myfp2": "myFocuserPro2 a podobné", "pegasus": "Pegasus Astro", "jiny": "Jiný výrobce" };

function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });
}

async function overTurnstile(request, env, fd) {
  // Náhled (workers.dev) skutečný widget mít nemůže (Turnstile jen pro alidade.info) → testovací klíč.
  const secret = env.SITE_ENV === "preview" ? TURNSTILE_TEST_SECRET : (env.TURNSTILE_SECRET || "");
  if (!secret) return "turnstile-config";
  const token = String(fd.get("cf-turnstile-response") || "");
  if (!token) return "bot";
  const ov = new FormData();
  ov.append("secret", secret);
  ov.append("response", token);
  const ip = request.headers.get("cf-connecting-ip");
  if (ip) ov.append("remoteip", ip);
  try {
    const v = await (await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body: ov })).json();
    return v.success ? "" : "bot";
  } catch { return "turnstile"; }
}

async function hlasovani(request, env) {
  if (request.method !== "POST") return json({ ok: false }, 405);
  let fd;
  try { fd = await request.formData(); } catch { return json({ ok: false }, 400); }
  const pole = (k, max) => String(fd.get(k) || "").trim().replace(/[\r\n\t]+/g, " ").slice(0, max);
  if (pole("web", 200)) return json({ ok: true });          // past na roboty
  const vyber = (k, povolene) => [...new Set(fd.getAll(k).map(String))].filter(x => x in povolene);
  const montaze = vyber("montaz", MONTAZE), ostreni = vyber("ostreni", OSTRENI);
  const montazJina = montaze.includes("jiny") ? pole("montaz_jina", 120) : "";
  const ostreniJine = ostreni.includes("jiny") ? pole("ostreni_jine", 120) : "";
  const email = pole("email", 200);
  const zapujcka = fd.get("zapujcka") ? 1 : 0, testovani = fd.get("testovani") ? 1 : 0;
  const lang = pole("lang", 5) === "cs" ? "cs" : "en";
  if (!montaze.length && !ostreni.length) return json({ ok: false, field: "vyber" }, 400);
  if (montaze.includes("jiny") && !montazJina) return json({ ok: false, field: "montaz_jina" }, 400);
  if (ostreni.includes("jiny") && !ostreniJine) return json({ ok: false, field: "ostreni_jine" }, 400);
  if (!RE_MAIL.test(email)) return json({ ok: false, field: "email" }, 400);   // e-mail povinný (Honza 18.12.2026)
  const chyba = await overTurnstile(request, env, fd);
  if (chyba === "bot") return json({ ok: false, field: "bot" }, 400);
  if (chyba) return json({ ok: false, error: chyba }, 503);
  if (!env.EMAIL) return json({ ok: false, error: "email-config" }, 503);
  const nahled = env.SITE_ENV === "preview";
  const kdy = new Date().toISOString().replace("T", " ").slice(0, 16) + " UTC";
  const seznam = (vyb, slovnik, jiny) => vyb.length ? vyb.map(k => k === "jiny" ? `${slovnik[k]}: ${jiny}` : slovnik[k]).join(", ") : "—";
  const text = [
    "Nový hlas o dalších zařízeních",
    "",
    `Montáž:     ${seznam(montaze, MONTAZE, montazJina)}`,
    `Ostření:    ${seznam(ostreni, OSTRENI, ostreniJine)}`,
    `E-mail:     ${email}`,
    `Zápůjčka:   ${zapujcka ? "ano" : "ne"}`,
    `Testování:  ${testovani ? "ano" : "ne"}`,
    `Jazyk:      ${lang}`,
    `Odesláno:   ${kdy}${nahled ? " (náhled webu)" : ""}`,
    "",
    "Řádek do tabulky (oddělený tabulátory):",
    [kdy, montaze.filter(k => k !== "jiny").join(", "), montazJina, ostreni.filter(k => k !== "jiny").join(", "), ostreniJine, email, zapujcka ? "ano" : "", testovani ? "ano" : "", lang].join("\t"),
    "",
    "Odpovědí na tento e-mail píšete přímo hlasujícímu (Reply-To).",
  ].join("\n");
  const zprava = { from: ODESILATEL_HLAS, to: PRIJEMCE, replyTo: email, subject: `Hlasování: ${[...montaze, ...ostreni].length} voleb${testovani ? ", testování" : ""}${zapujcka ? ", zápůjčka" : ""}${nahled ? " [náhled]" : ""}`, text };
  try { await env.EMAIL.send(zprava); }
  catch (e) {
    console.log("email error", e && e.code, e && e.message);
    return json({ ok: false, error: "email" }, 503);
  }
  return json({ ok: true });
}

async function registrace(request, env) {
  if (request.method !== "POST") return json({ ok: false }, 405);
  let fd;
  try { fd = await request.formData(); } catch { return json({ ok: false }, 400); }
  const pole = (k, max) => String(fd.get(k) || "").trim().slice(0, max);
  const kod = pole("kod", 20).toUpperCase();
  const jmeno = pole("jmeno", 100).replace(/[\r\n]+/g, " ");
  const email = pole("email", 200);
  const poznamka = pole("poznamka", 1000);
  const lang = pole("lang", 5) === "cs" ? "cs" : "en";
  if (pole("web", 200)) return json({ ok: true });          // past na roboty: tváří se jako úspěch
  if (!RE_KOD.test(kod)) return json({ ok: false, field: "kod" }, 400);
  if (!jmeno) return json({ ok: false, field: "jmeno" }, 400);
  if (!RE_MAIL.test(email)) return json({ ok: false, field: "email" }, 400);

  // Turnstile
  // Náhled (workers.dev) skutečný widget mít nemůže (Turnstile jen pro alidade.info) → testovací klíč.
  const secret = env.SITE_ENV === "preview" ? TURNSTILE_TEST_SECRET : (env.TURNSTILE_SECRET || "");
  if (!secret) return json({ ok: false, error: "turnstile-config" }, 503);
  const token = String(fd.get("cf-turnstile-response") || "");
  if (!token) return json({ ok: false, field: "bot" }, 400);
  const ov = new FormData();
  ov.append("secret", secret);
  ov.append("response", token);
  const ip = request.headers.get("cf-connecting-ip");
  if (ip) ov.append("remoteip", ip);
  let vysl;
  try {
    vysl = await (await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body: ov })).json();
  } catch { return json({ ok: false, error: "turnstile" }, 503); }
  if (!vysl.success) return json({ ok: false, field: "bot" }, 400);

  if (!env.EMAIL) return json({ ok: false, error: "email-config" }, 503);
  const kdy = new Date().toISOString().replace("T", " ").slice(0, 16) + " UTC";
  const text = [
    "Nová registrace desky Alidade",
    "",
    `Kód desky: ${kod}`,
    `Jméno:     ${jmeno}`,
    `E-mail:    ${email}`,
    `Jazyk:     ${lang}`,
    `Odesláno:  ${kdy}${env.SITE_ENV === "preview" ? " (náhled webu)" : ""}`,
    "",
    "Poznámka:",
    poznamka || "—",
    "",
    "Odpovědí na tento e-mail píšete přímo žadateli (Reply-To).",
  ].join("\n");
  try {
    await env.EMAIL.send({
      from: ODESILATEL,
      to: PRIJEMCE,
      replyTo: email,
      subject: `Registrace desky ${kod}${env.SITE_ENV === "preview" ? " [náhled]" : ""}`,
      text,
    });
  } catch (e) {
    console.log("email error", e && e.code, e && e.message);
    return json({ ok: false, error: "email" }, 503);
  }
  return json({ ok: true });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const path = url.pathname.replace(/\/+$/, "") || "/";
    let response;
    if (path === "/") {
      const zna = request.headers.get("accept-language") || url.searchParams.get("lang");
      response = new Response(null, {
        status: zna ? 302 : 301,
        headers: {
          location: url.origin + "/" + jazyk(request) + "/",
          vary: "Accept-Language",
          "cache-control": zna ? "no-store" : "public, max-age=3600",
        },
      });
    } else if (path === "/registrace" || path === "/registration") {
      response = Response.redirect(url.origin + "/" + jazyk(request) + "/register/" + url.search, 302);
    } else if (path === "/robots.txt" && env.SITE_ENV === "preview") {
      // Náhled se nemá indexovat vůbec (ostrý web má statický public/robots.txt se sitemapou).
      response = new Response("User-agent: *\nDisallow: /\n", { headers: { "content-type": "text/plain; charset=utf-8" } });
    } else if (path === "/api/registrace") {
      response = await registrace(request, env);
    } else if (path === "/api/hlasovani") {
      response = await hlasovani(request, env);

    } else {
      response = await env.ASSETS.fetch(request);
    }
    if (env.SITE_ENV === "preview") {
      response = new Response(response.body, response);
      response.headers.set("X-Robots-Tag", "noindex, nofollow");
    }
    return response;
  },
};
