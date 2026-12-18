// Alidade web — Worker
// Statické soubory jsou ve složce public/ (Cloudflare Workers Static Assets).
// Ostrý web: Worker běží jen pro "/", "/registrace", "/registration" a "/api/*" (run_worker_first).
//  - "/" přesměruje na jazykovou verzi (výchozí angličtina; čeština a slovenština prohlížeče vede na /cs/).
//  - "/registrace?kod=…" (odkaz z programů na desce — adresa musí platit napořád) přesměruje
//    na /cs/register/ nebo /en/register/ a kód nechá v adrese.
//  - POST /api/registrace: formulář registrace desky → ověření Turnstile → e-mail autorovi
//    (Cloudflare Email Sending, binding EMAIL). Nic se neukládá.
//  - POST /api/hlasovani: hlasování o dalších zařízeních → ověření Turnstile → řádek v D1 (binding DB).
//  - /hlasovani-vysledky: souhrn hlasů pro autora; na ostrém webu chráněný heslem (Basic, secret
//    VOTE_ADMIN — dokud není nastavený, stránka nejde otevřít), na náhledu bez hesla (jen testovací data).
// Náhled (SITE_ENV = "preview"): Worker běží pro všechny adresy, přidává hlavičku X-Robots-Tag
// a na /robots.txt vrací Disallow: / (ostrý web má statický public/robots.txt se sitemapou).

const PRIJEMCE = "accounts@alidade.info";
const ODESILATEL = { email: "registrace@alidade.info", name: "Alidade – registrace" };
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

// Hlasování: povolené volby (klíče musí sedět s formulářem v tools/gen_vote.py).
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
  if (email && !RE_MAIL.test(email)) return json({ ok: false, field: "email" }, 400);
  if ((zapujcka || testovani) && !email) return json({ ok: false, field: "email" }, 400);
  const chyba = await overTurnstile(request, env, fd);
  if (chyba === "bot") return json({ ok: false, field: "bot" }, 400);
  if (chyba) return json({ ok: false, error: chyba }, 503);
  if (!env.DB) return json({ ok: false, error: "db-config" }, 503);
  try {
    await env.DB.prepare(
      "INSERT INTO hlasy (kdy, lang, montaze, montaz_jina, ostreni, ostreni_jine, email, zapujcka, testovani) VALUES (?,?,?,?,?,?,?,?,?)"
    ).bind(new Date().toISOString(), lang, montaze.join(","), montazJina, ostreni.join(","), ostreniJine, email, zapujcka, testovani).run();
  } catch (e) {
    console.log("db error", e && e.message);
    return json({ ok: false, error: "db" }, 503);
  }
  return json({ ok: true });
}

const esc = (x) => String(x).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

async function vysledky(request, env) {
  // Ostrý web: heslo (uživatel libovolný) = secret VOTE_ADMIN. Bez něj se výsledky neukážou vůbec.
  if (env.SITE_ENV !== "preview") {
    const heslo = env.VOTE_ADMIN || "";
    if (!heslo) return new Response("Výsledky nejsou zapnuté: chybí secret VOTE_ADMIN.", { status: 503, headers: { "content-type": "text/plain; charset=utf-8" } });
    const auth = request.headers.get("authorization") || "";
    let ok = false;
    if (auth.startsWith("Basic ")) {
      try { ok = atob(auth.slice(6)).split(":").slice(1).join(":") === heslo; } catch { ok = false; }
    }
    if (!ok) return new Response("Přihlaste se.", { status: 401, headers: { "www-authenticate": 'Basic realm="Alidade hlasovani", charset="UTF-8"', "content-type": "text/plain; charset=utf-8" } });
  }
  if (!env.DB) return new Response("Chybí databáze.", { status: 503 });
  let results;
  try { ({ results } = await env.DB.prepare("SELECT * FROM hlasy ORDER BY id DESC").all()); }
  catch (e) { console.log("db error", e && e.message); return new Response("Databázi se nepodařilo přečíst.", { status: 503, headers: { "content-type": "text/plain; charset=utf-8" } }); }
  const pocet = (pole, slovnik) => {
    const c = Object.fromEntries(Object.keys(slovnik).map(k => [k, 0]));
    for (const h of results) for (const k of (h[pole] || "").split(",")) if (k in c) c[k]++;
    return Object.entries(c).sort((a, b) => b[1] - a[1]).map(([k, n]) => `<tr><td>${esc(slovnik[k])}</td><td class="n">${n}</td></tr>`).join("");
  };
  const jine = (pole) => results.filter(h => h[pole]).map(h => `<li>${esc(h[pole])} <small>${esc(h.kdy.slice(0, 10))}</small></li>`).join("") || "<li>—</li>";
  const kontakty = results.filter(h => h.email).map(h => `<tr><td>${esc(h.email)}</td><td>${esc(h.lang)}</td><td>${h.testovani ? "ano" : ""}</td><td>${h.zapujcka ? "ano" : ""}</td>` +
    `<td>${esc([h.montaze, h.montaz_jina].filter(Boolean).join(" · "))}</td><td>${esc([h.ostreni, h.ostreni_jine].filter(Boolean).join(" · "))}</td><td>${esc(h.kdy.slice(0, 10))}</td></tr>`).join("");
  const html = `<!DOCTYPE html><html lang="cs"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Výsledky hlasování – Alidade</title>
<style>body{font:15px/1.5 system-ui,sans-serif;background:#0a0f1e;color:#eef2f9;margin:0;padding:24px;max-width:1100px}
h1{font-size:26px}h2{font-size:19px;margin-top:28px}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #2a3555;padding:6px 8px;text-align:left;vertical-align:top}
th{color:#a7b0c4;font-weight:600}.n{text-align:right;font-weight:600;width:80px}small{color:#a7b0c4}.wrap{overflow-x:auto}</style></head><body>
<h1>Výsledky hlasování${env.SITE_ENV === "preview" ? " (náhled, testovací data)" : ""}</h1>
<p>Hlasů celkem: <b>${results.length}</b></p>
<h2>Montáže</h2><table>${pocet("montaze", MONTAZE)}</table><h2>Jiná montáž</h2><ul>${jine("montaz_jina")}</ul>
<h2>Ostření</h2><table>${pocet("ostreni", OSTRENI)}</table><h2>Jiné ostření</h2><ul>${jine("ostreni_jine")}</ul>
<h2>Kontakty (chtějí zprávu o stavu)</h2><div class="wrap"><table><tr><th>E-mail</th><th>Jazyk</th><th>Testování</th><th>Zápůjčka</th><th>Montáž</th><th>Ostření</th><th>Datum</th></tr>${kontakty || '<tr><td colspan="7">—</td></tr>'}</table></div>
</body></html>`;
  return new Response(html, { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex, nofollow" } });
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
      response = Response.redirect(url.origin + "/" + jazyk(request) + "/", 302);
    } else if (path === "/registrace" || path === "/registration") {
      response = Response.redirect(url.origin + "/" + jazyk(request) + "/register/" + url.search, 302);
    } else if (path === "/robots.txt" && env.SITE_ENV === "preview") {
      // Náhled se nemá indexovat vůbec (ostrý web má statický public/robots.txt se sitemapou).
      response = new Response("User-agent: *\nDisallow: /\n", { headers: { "content-type": "text/plain; charset=utf-8" } });
    } else if (path === "/api/registrace") {
      response = await registrace(request, env);
    } else if (path === "/api/hlasovani") {
      response = await hlasovani(request, env);
    } else if (path === "/hlasovani-vysledky") {
      response = await vysledky(request, env);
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
