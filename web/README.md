# Alidade — web

Webové stránky sady programů **Alidade** pro řízení astrofotografické sestavy.
Běží na Cloudflare Workers (statické soubory + malý Worker pro přesměrování jazyka).

## Struktura

```
public/            statické soubory webu
  en/index.html    anglická verze (výchozí)
  cs/index.html    česká verze
  404.html         stránka „nenalezeno“
  style.css        vzhled (barvy, písma, rozložení, hvězdy)
  stars.js         třpytící se hvězdy + občasná padající hvězda
  logo.svg         vektorové logo
  fonts/           písma uložená u webu (Montserrat, Inter, JetBrains Mono; SIL OFL)
src/index.js       Worker: "/" přesměruje na /en/ nebo /cs/ podle jazyka prohlížeče
wrangler.jsonc     nastavení pro Cloudflare
```

## Pravidla

- Každá stránka existuje ve **dvou jazycích** se stejnou strukturou: `public/en/...` a `public/cs/...`. Angličtina je výchozí.
- Vzhled se řídí design systémem **„Alidade – vizuální styl webu“** (barvy, písma, rozestupy, logo nad nápisem, pravidla pro hvězdy). Nové barvy ani písma nevymýšlet, brát je z `style.css`.
- Písma se nenačítají z Google Fonts, jsou ve složce `public/fonts/` (GDPR, rychlost).

## Nasazení

- Větev `dev` → náhled https://alidade-preview.jan-filip77.workers.dev
- Větev `main` → ostrý web https://alidade.info
- Obojí nasazuje Cloudflare Workers Builds automaticky po pushi (kořen buildu `web`). Do `main` jen odsouhlasené změny.
- Ručně z počítače (ve složce `web/`): `npx wrangler deploy --env preview` (náhled), `npx wrangler deploy` (ostrý web).
