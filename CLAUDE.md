# Alidade — instrukce pro Clauda

Repozitář `JanF709/Alidade` je společné místo pro **vše, co se týká Alidade** (sada programů pro řízení astrofotografické sestavy na Rock Pi 4 / Raspberry Pi, Armbian, INDI). Nové části patří do vlastní složky v kořeni (např. `web/`, později další) a doplní se do tabulky v `README.md`.

Komunikace s Honzou: česky, tykat, stručně. Práci s kódem dělat pořádně.

## Web (`web/`)

Statický web na Cloudflare Workers (Static Assets) + malý Worker `web/src/index.js`, který jen přesměruje `/` na `/en/` nebo `/cs/` podle jazyka prohlížeče.

```
web/public/en/…      anglické stránky (výchozí jazyk)
web/public/cs/…      české stránky (stejná struktura jako en)
web/public/404.html  stránka „nenalezeno“ (dvojjazyčná)
web/public/style.css barvy, písma (@font-face), rozložení, hvězdy
web/public/stars.js  třpytivé hvězdy + občasná padající hvězda
web/public/logo.svg  vektorové logo (znak), barva #eef2f9 — pro velké velikosti (úvodní stránka); kružnice je skutečný `<circle>` s obrysem 18 jednotek (~1,8 px při 160 px), ne obkreslená cesta — tenčí (~1 px) se na monitorech 1× rozmazávala vyhlazením (4.12.2026)
web/public/logo-small.svg  tučnější znak pro malé velikosti (hlavička 36 px)
web/public/favicon.svg     ikona záložky: znak na tmavém kruhu (čitelná na světlé i tmavé liště) + favicon-32.png, apple-touch-icon.png
web/public/page.css  rozložení a komponenty vnitřních stránek (hlavička, sekce, karty, schémata)
web/public/fonts/    písma uložená u webu (Montserrat 500/600, Inter 400/600, JetBrains Mono 400; latin + latin-ext; SIL OFL)
web/wrangler.jsonc   nastavení Cloudflare (ostrý web + prostředí preview)
web/tools/           generátory stránek (např. gen_why.py → public/{en,cs}/why/)
```

### Pravidla obsahu
- Každá stránka existuje **v obou jazycích** se stejnou strukturou: `public/en/<stránka>/index.html` a `public/cs/<stránka>/index.html`. Odkazy mezi jazyky přes přepínač EN/CZ vpravo nahoře (`aria-current="page"` u aktivního). Nastavit `lang`, `<link rel="alternate" hreflang=…>`.
- Angličtina je výchozí. Texty věcné, krátké, bez emoji, nadpisy velkým písmenem jen na začátku (kromě wordmarku ALIDADE).
- Čeština: čtenáři **vykat** (malé „vy“), kde to jde přirozeně, použít neosobní tvar. Autoři mluví v 1. os. množ. („připravujeme“). Přednost českým výrazům (montáž, motorové ostření, pointace); zavedené pojmy (plate solving, dithering, binning) nechat v originále a při prvním výskytu krátce vysvětlit.
- Čeština typograficky: za jednopísmennými předložkami a spojkami (v, s, k, z, o, u, a, i) nezlomitelná mezera (U+00A0), ať nezůstávají na konci řádku. Nadpisy mají `text-wrap: balance`, odstavce `text-wrap: pretty` (v `page.css`).
- Názvy programů a zařízení přesně (INDI, PHD2, EQMod, Rock Pi 4A, Armbian).

### Stránky a jejich stav
| Stránka | Soubory | Stav |
|---|---|---|
| Úvod | `public/{en,cs}/index.html` (ručně, ne generátorem; hlavička `.home-head` jen s přepínačem EN/CZ — menu z úvodu odstraněno (Honza 3.12.2026), bez malého loga, tlačítko „Začít tady“ plné modré `.btn-primary` → Proč Alidade; dole patička `.home-foot` „Kontakt / Contact: info@alidade.info“ (mailto, Honza 4.12.2026)) | ostrý web |
| Proč Alidade | `public/{en,cs}/why/`, texty a schéma v `web/tools/gen_why.py` | ostrý web (2.12.2026), z úvodu přes menu a tlačítko „Začít tady“ |
| Funkce | `public/{en,cs}/features/`, texty v `web/tools/gen_features.py`, obrázky `public/img/features/<klíč>.png` (chybí-li, karta ukáže ikonu), OLED `web/tools/gen_oled.py`; Aktualizace programů = snímek aktualizátoru v0.10.0 od Honzy s upravenými texty (přetažení, smyšlený kód desky 4F2A-91C3-7B0D, klidný log; 4.12.2026) | ostrý web (2.12.2026); snímky oken skutečné od Honzy nebo vyfocené z balíku pod Xvfb (`~/shots`, snímač s podstrčeným fotoaparátem a jeho fotkami M31 / pole), obrázky mají v adrese `?v=<otisk>` |
| Hardware | `public/{en,cs}/hardware/`, texty a schéma zapojení v `web/tools/gen_hardware.py`; obrázky v kartách jsou schematické vektorové ilustrace ve stylu webu `web/tools/hw_illus.py` (desky i zařízení, třídy `.ill` v `page.css`; fotky zamítnuty pro nízkou kvalitu a nejednotný vzhled, 3.12.2026). Vlastní fotka `public/img/hardware/<klíč>.jpg|png` by se použila jen u karty bez ilustrace | ostrý web (3.12.2026); závěrečný blok „Stránka je v přípravě“ odstraněn 3.12.2026 |
| Ke stažení | `public/{en,cs}/download/`, texty v `web/tools/gen_download.py` (názvy, velikosti a SHA-256 obrazů v `OBRAZY`, jen podle Release `OS_Armbian`); ilustrace desek a SD karty z `hw_illus.py`, třídy `.dl-*` v `page.css`. Pole „Ověřte stažený obraz“: `public/download.js` + `public/sha256-worker.js` (vlastní SHA-256 ve Web Workeru, bez cizích knihoven, soubor se nikam neodesílá; známé otisky bere z `OBRAZY`). Cizí online ověřovače neodkazovat (hiplot.cn zamítnut, Honza 3.12.2026) | ostrý web (3.12.2026); v menu, tlačítko „Ke stažení“ na úvodu zatím ne. System Setup a balík „připravujeme“ (budou ve vlastním Release, ne v `OS_Armbian`), pod aplikacemi věta s odkazem na Registraci desky (od 4.12.2026), licence Alidade jen „Alidade má svoji licenci“ |
| Instalace | `public/{en,cs}/install/`, texty v `web/tools/gen_install.py` (odkazy v textech jako značky `{dl}` `{hw}` `{feat}`, doplní se až po `nbsp()`); ilustrace desek a přenosu SD → eMMC (`emmc`) z `hw_illus.py`, třídy `.in-*` v `page.css`. Fakta jen z 02-INST a 03-SS; System Setup a balík „připravujeme“, nic o tom, kde a jak se stáhnou. Jazyk a klávesnici si uživatel nastaví sám (bez názvů položek menu) | ostrý web (3.12.2026), v menu za Ke stažení; z Ke stažení odkazy u Rock Pi a v Zápisu na kartu. Kontrola `lsblk` po přenosu na eMMC vypuštěna (Honza 3.12.2026) |
| Stav vývoje | `public/{en,cs}/status/`, texty v `web/tools/gen_status.py` (ikony sdílené z `gen_features.py` a `gen_hardware.py` + vlastní; odkazy jako značky `{feat}` `{hw}` `{dl}` `{inst}`). Tři oddíly: Funguje (`.card-accent` + štítek `.avail` „Ověřeno“, jedna mřížka — pod oblohou i u stolu dohromady, Honza 3.12.2026), Ladíme (`.dev` „Ve vývoji“), Chystáme (`.dev` „Připravujeme“); třídy `.dv-*` v `page.css` (pozor: `.st` je třída hvězd ve `style.css`). Fakta z 99-DALSI-KROKY, 15-TEST, 07-MON, 08-FOTO, 10-OST; bez termínů, bez čísel přesnosti (RMS apod. — záleží na montáži), z NAP jen ostření NEMA17. Při změně obsahu přepsat datum `UPDATED`. Kontakt / sledování novinek doplnit později | ostrý web (3.12.2026), v menu za Instalací |
| Hlášení chyb | `public/{en,cs}/bugs/`, texty v `web/tools/gen_bugs.py`, třídy `.bg-*` v `page.css`. Jen návod a e-mail (Honza 4.12.2026, formulář s nahráváním případně později): tlačítko „Napsat e-mail“ = `mailto:support@alidade.info` s předmětem a osnovou (kód desky, deska a systém, co se stalo, kdy, co jste zkoušeli, připomínka přiložit ZIP); návod: Správce logů (menu Alidade → Systém) → ZIP ve složce `Logy-k-odeslani`, nad 20 MB vybrat méně nocí; co logy obsahují (bez hesel, může být poloha stanoviště a názvy WiFi), smazání po vyřešení, nejpozději do 3 měsíců — doplněno i ve Zpracování údajů | náhled (4.12.2026), skupina Vývoj |
| Registrace desky | `public/{en,cs}/register/` a `public/{en,cs}/privacy/` (Zpracování údajů), texty v `web/tools/gen_register.py`, skript `public/register.js`, třídy `.rg-*` / `.pv-*` v `page.css`. Programy na desce odkazují na `https://alidade.info/registrace?kod=XXXX-XXXX-XXXX` (aktualizátor 0.10.0) — adresa platí napořád, Worker ji přesměruje podle jazyka na `/…/register/` i s kódem. Formulář → `POST /api/registrace` ve `src/index.js`: Turnstile (widget „Registrace desky“ jen pro hostname alidade.info; veřejný klíč `SITEKEY` v generátoru, tajný jako secret `TURNSTILE_SECRET` jen u Workeru `alidade`; náhled na workers.dev používá vždy testovací klíče Cloudflaru — přepíná `register.js` podle hostname a Worker podle `SITE_ENV`) → e-mail na accounts@alidade.info od registrace@alidade.info, Reply-To žadatel (binding `EMAIL`, Cloudflare Email Sending na alidade.info, záznamy jen na `cf-bounce`, pošta Seznamu beze změny). Web nic neukládá. Licence zdarma, bez časového omezení, vázaná na desku; údaje: jméno, e-mail, kód; do žádosti o smazání; nepředávají se (technicky Cloudflare, Seznam) — Honza 4.12.2026. Odkaz na Zpracování údajů v patičce úvodu. Tlačítko „Registrace desky / Register board“ `.reg-btn` (plné modré, výška jako EN/CZ) vpravo v hlavičce vnitřních stránek (na úvodu ne — odstraněno, Honza 4.12.2026); pod 1100 px místo něj první položka menu `.nav-reg` (generuje `common.header`). Mezi 1100–1199 px užší odsazení položek menu, ať se EN hlavička vejde | ostrý web (4.12.2026), mimo `PAGES` |

Plánované stránky (zatím nezačaté): Podpora.

Navigace (odsouhlasený návrh, zapnout až s druhou hotovou stránkou): úvod max. 3 tlačítka (Ke stažení plné modré, ostatní obrysová `.btn-ghost`); vnitřní stránky menu v hlavičce, pod ~1100 px tlačítko „Menu“ s rozbalovací kartou, stejně vysoké jako tlačítka EN/CZ. Na vnitřních stránkách je **vždy vlevo logo ALIDADE** a Menu hned za ním; jen na úvodu (bez malého loga) je Menu úplně vlevo. Návrh úvodu do budoucna: hlavička (menu, „Registrace desky“, EN/CZ) → pruh novinky (jen když je co hlásit) → úvodní blok → karta s výzvou k registraci → patička (kontakt, zpracování údajů, GitHub). Pod štítkem „Ve vývoji“ na úvodu zatím jen tlačítko „Začít tady“ (plné modré, `.btn-primary` ve `style.css`). Úvod menu nemá (odstraněno 3.12.2026, cesta dál je tlačítko „Začít tady“); nová stránka se přidá jen do `PAGES`. Rozhoduje šířka okna, ne detekce zařízení. Nové stránky stavět po jedné, s vlastním kódem; na úvod je neodkazovat, dokud je Honza neodsouhlasí.

**Menu ve skupinách a cesta (Honza 4.12.2026, celé menu se do hlavičky nevešlo):** `common.GROUPS` — „Alidade“ (Proč Alidade, Funkce), „Začínáme / Get started“ (Hardware, Ke stažení, Instalace) a „Vývoj / Development“ (Stav vývoje, Hlášení chyb; později Hledáme testery); na širokém okně tlačítka se šipkou a rozbalovací kartou (najetí, klik i klávesnice; otevírání řídí jen `menu.js`, vždy jen jedna otevřená skupina — dřív se přes CSS :hover/:focus-within překrývaly dvě, 4.12.2026), skupina aktuální stránky podtržená, skupiny vystředěné mezi logem a tlačítkem Registrace desky (4.12.2026); pod 1100 px v kartě Menu všechny skupiny pod sebou s nadpisem. Nová stránka = do `PAGES` **i** do jedné skupiny. `common.JOURNEY` (Proč Alidade → Funkce → Hardware → Ke stažení → Instalace): na konci stránky karty Předchozí / Další `.jnav` (lišta postupu `.journey` pod hlavičkou odstraněna — působila rušivě, Honza 4.12.2026; `journey_bar` v kódu zůstává nepoužitá); vkládá je `common.write()`, takže stránky mimo cestu (Stav vývoje, Registrace, Zpracování údajů) je nemají. Všechny generátory zapisují přes `write()` (i `gen_why.py`).

Stránky generované skriptem se upravují **v generátoru** (texty CS/EN v jednom slovníku), pak `python3 web/tools/gen_<stránka>.py`. Ruční úpravy vygenerovaného HTML by se přepsaly. Hlava, hlavička s menu a patička jsou společné ve `web/tools/common.py`; nová hotová stránka se přidá do `PAGES` (pořadí = menu) a znovu se vygenerují všechny stránky. Menu v hlavičce vnitřních stránek je zapnuté (od druhé stránky), skript `public/menu.js` (menu + šipky galerií).

### Úprava textů (postup)
Když Honza dodá nebo chce upravit text stránky, postupuj jako zkušený editor webových textů o astrofotografii, vždy ve 3 krocích:
1. **Tři koncepty (jen ukázky):** 3 různé směry (např. technicky přesný, čtivě-inspirativní, svižný pro rychlé čtení). U každého hlavní myšlenka, tón a ukázka úvodu (max. 2–3 věty). Celý text zatím nepsat.
2. **Kritické porovnání:** silné a slabé stránky každé varianty – komu sedí, kde hrozí ztráta pozornosti nebo zahlcení žargonem.
3. **Výběr a finální verze:** vybrat nejlepší (nebo zkombinovat dvě), krátce zdůvodnit a teprve pak napsat kompletní text připravený k publikaci – v obou jazycích stejně kvalitně a přirozeně.

Pravidla: zachovat všechna fakta a parametry, nic nevymýšlet (co nevíš jistě, dej Honzovi k potvrzení); struktura pro web (krátké odstavce, odrážky, mezititulky); česká terminologie a vykání podle pravidel výše. Drobné opravy, které Honza napíše přímo, se jen zapracují bez 3 kroků (tykání v jeho návrhu převést na vykání a upozornit na to).

### Vizuální styl (závazný)
Zdroj pravdy je design systém **„Alidade – vizuální styl webu“**: https://claude.ai/artifact/25oeM6NGYopX9bJ9KpUdKd (README + tokens.json). Před větší změnou vzhledu ho přečti. Shrnutí:
- Tmavé téma „Night“: pozadí `#0a0f1e` (radiální přechod `#121a2e` → `#05070f`), text `#eef2f9`, vedlejší text `#a7b0c4`, akcent `#6aa6ff`, hlavní tlačítko `#2563eb`, okraje ovládacích prvků `#5f6d96`, oddělovače `#2a3555`, stav „ve vývoji“ `#f5b544`. Porovnání „před / s Alidade“: problém cihlová `#e0876f` (`--dusk`), řešení zelená `#6dd4a8` (`--aurora`) — jen pro tento typ srovnání. Barvy jsou jako CSS proměnné v `style.css` — používat je, nevymýšlet nové.
- Písma: nadpisy a wordmark Montserrat, text Inter, kód JetBrains Mono. **Nikdy nenačítat z Google Fonts** (GDPR), jen `/fonts/`. Nová váha/písmo = přidat soubory woff2 (latin + latin-ext) a `@font-face` do `style.css`.
- Velikosti: H1 44 / H2 30 / H3 21 px, text 16 px, úvodní odstavec 20 px; mobil (< 640 px) H1 32, H2 24. Řádek textu max. 68ch.
- Logo: na úvodní stránce znak **nad** nápisem ALIDADE (vystředěno); v hlavičce vnitřních stránek tučnější znak `logo-small.svg` 36 px vlevo + wordmark vedle. Wordmark se sází textem (Montserrat 500, verzálky, prostrkání .18em).
- Karty (`.card`): plocha `#121a2e`, okraj 1,5 px `#2a3555`, zaoblení 12 px, bez stínů. Zvýrazněná karta pro běžný obsah: `.card.card-accent` (modrý okraj, nádech a ikona). Srovnání před/po: `.cell.prob` (cihlová) / `.cell.ans` (zelená). Kritické upozornění (jen výjimečně, např. WiFi modul na stránce Hardware): `.card.card-warn` a ve schématu `.ln-w` / `.box-w` (cihlová `--dusk`, odsouhlaseno Honzou 2.12.2026). Tlačítka 44 px, zaoblení 6 px. Štítky zaoblené do pilulky.
- Hvězdy (`stars.js`, canvas): velmi pomalý „let“ – hvězdy se rozjíždějí od středu ke krajům (rychlost 0,3× pokusu, `SPEED = 0.035 * 0.3`), nové vznikají rozházeně, nikdy přímo ve středu; k tomu třpytění + padající hvězda jednou za 6–16 s. Při `prefers-reduced-motion` hvězdy stojí. Na úvodu pod textem žádné jasné hvězdy.
- Kontrast textu min. 4,5:1, viditelný fokus (2 px `#6aa6ff`).

### Vývoj a nasazení
- **Větev `dev` → náhled** https://alidade-preview.jan-filip77.workers.dev (Cloudflare Workers Builds, `npx wrangler deploy --env preview`, kořen `/web`).
- **Větev `main` → ostrý web** https://alidade.info (Worker `alidade`, `npx wrangler deploy`).
- Postup: změny dělat a pushovat do `dev`, Honza si je prohlédne na náhledu. **Do `main` slučovat jen po jeho výslovném odsouhlasení.**
- Před pushem ověřit: `cd web && npx wrangler deploy --dry-run --env preview` projde; stránku vyrenderovat (např. `python3 -m http.server` ve `web/public` + headless Chrome) a podívat se na desktop i mobil (390 px) v obou jazycích.
- Stav sestavení lze zkontrolovat přes Cloudflare API (Workers Builds) nebo na náhledu.

## Obrazy systému
Velké soubory nepatří do gitu. Ověřené obrazy OS jsou ve **Releases** (tag `OS_Armbian`): Armbian Xfce pro Rock Pi 4 a Raspberry Pi OS Trixie pro Raspberry Pi 5 (od 3.12.2026), `SHA256SUMS.txt` (oba obrazy), `PUVOD-A-LICENCE.txt` (CS) a `ORIGIN-AND-LICENSE.txt` (EN, stejný obsah). Ověření: `sha256sum -c --ignore-missing SHA256SUMS.txt`. Při novém obrazu aktualizovat `SHA256SUMS.txt`, oba soubory o původu a `OBRAZY` v `web/tools/gen_download.py`. Přílohy do Release nahrává Honza ručně (z prostředí Clauda upload příloh nejde). System Setup a balík Alidade budou ve vlastním Release, ne v `OS_Armbian`.
