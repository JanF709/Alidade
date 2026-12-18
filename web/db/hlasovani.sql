-- Hlasování o dalších zařízeních (Cloudflare D1, jurisdikce EU).
-- Ostrá databáze alidade-hlasovani (302740d0-8546-45a8-ab5a-13b13a911b64),
-- náhled alidade-hlasovani-preview (43814b2c-2462-4bf9-86ca-4064324d5bce). Založeno 18. 12. 2026.
-- montaze / ostreni = klíče oddělené čárkou (zwo-am, celestron, ioptron, jiny / zwo-eaf, myfp2, pegasus, jiny).
CREATE TABLE IF NOT EXISTS hlasy (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  kdy TEXT NOT NULL,
  lang TEXT NOT NULL,
  montaze TEXT NOT NULL DEFAULT '',
  montaz_jina TEXT NOT NULL DEFAULT '',
  ostreni TEXT NOT NULL DEFAULT '',
  ostreni_jine TEXT NOT NULL DEFAULT '',
  email TEXT NOT NULL DEFAULT '',
  zapujcka INTEGER NOT NULL DEFAULT 0,
  testovani INTEGER NOT NULL DEFAULT 0
);
