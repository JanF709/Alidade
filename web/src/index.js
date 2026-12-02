// Alidade web — Worker
// Statické soubory jsou ve složce public/ (Cloudflare Workers Static Assets).
// Tento kód běží jen pro kořenovou adresu "/" a přesměruje návštěvníka na jazykovou verzi.
// Výchozí jazyk je angličtina; čeština (a slovenština) prohlížeče vede na /cs/.
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/") {
      const lang = (request.headers.get("accept-language") || "").toLowerCase();
      const target = lang.startsWith("cs") || lang.startsWith("sk") ? "/cs/" : "/en/";
      return Response.redirect(url.origin + target, 302);
    }
    return env.ASSETS.fetch(request);
  },
};
