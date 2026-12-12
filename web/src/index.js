// Alidade web — Worker
// Statické soubory jsou ve složce public/ (Cloudflare Workers Static Assets).
// Ostrý web: Worker běží jen pro "/", "/registrace", "/registration" a "/api/*" (run_worker_first).
//  - "/" přesměruje na jazykovou verzi (výchozí angličtina; čeština a slovenština prohlížeče vede na /cs/).
//  - "/registrace?kod=…" (odkaz z programů na desce — adresa musí platit napořád) přesměruje
//    na /cs/register/ nebo /en/register/ a kód nechá v adrese.
//  - POST /api/registrace: formulář registrace desky → ověření Turnstile → e-mail autorovi
//    (Cloudflare Email Sending, binding EMAIL). Nic se neukládá.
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

function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });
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
