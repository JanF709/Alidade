// Alidade web — Worker
// Statické soubory jsou ve složce public/ (Cloudflare Workers Static Assets).
// Ostrý web: Worker běží jen pro "/" a přesměruje na jazykovou verzi
// (výchozí angličtina; čeština a slovenština prohlížeče vede na /cs/).
// Náhled (SITE_ENV = "preview"): Worker běží pro všechny adresy a přidává
// hlavičku X-Robots-Tag, aby vyhledávače náhled neindexovaly.
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    let response;
    if (url.pathname === "/") {
      const lang = (request.headers.get("accept-language") || "").toLowerCase();
      const target = lang.startsWith("cs") || lang.startsWith("sk") ? "/cs/" : "/en/";
      response = Response.redirect(url.origin + target, 302);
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
