"""sitemap.xml pro vyhledávače (obě jazykové verze s hreflang).
    python3 web/tools/gen_sitemap.py
Spustit po přidání stránky do common.PAGES (nebo nové stránky mimo menu — doplnit EXTRA)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import PAGES, SITE

EXTRA = ["register", "privacy", "licence"]           # stránky mimo menu
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public", "sitemap.xml")

def main():
    paths = [""] + [k + "/" for k, *_ in PAGES] + [k + "/" for k in EXTRA]
    rows = []
    for p in paths:
        # x-default = anglická verze i u úvodu (kořen jen přesměrovává, Google ho nesmí brát jako stránku; 26.12.2026)
        alt = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>'
                      for h, u in (("en", f"{SITE}/en/{p}"), ("cs", f"{SITE}/cs/{p}"),
                                   ("x-default", f"{SITE}/en/{p}")))
        for lang in ("en", "cs"):
            rows.append(f'  <url>\n    <loc>{SITE}/{lang}/{p}</loc>{alt}\n  </url>')
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "\n".join(rows) + "\n</urlset>\n")
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(xml)
    print("ok", len(rows), "adres")

if __name__ == "__main__":
    main()
