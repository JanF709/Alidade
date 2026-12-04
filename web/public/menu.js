/* Hlavní menu vnitřních stránek: na úzkém okně (< 1100 px) se rozbaluje tlačítkem „Menu“ vlevo.
   Galerie (.gallery) na stránkách: šipky posouvají o jednu kartu, skryjí se, když není kam. */
(function () {
  var h = document.querySelector('.site-head'), b = h && h.querySelector('.menu-btn');
  if (b) {
    function set(o) { h.classList.toggle('open', o); b.setAttribute('aria-expanded', o ? 'true' : 'false'); }
    b.addEventListener('click', function (e) { e.stopPropagation(); set(!h.classList.contains('open')); });
    document.addEventListener('click', function (e) { if (!h.contains(e.target)) set(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { set(false); } });
  }
  /* Skupiny menu (široké okno): klik na „Alidade ▾“ / „Začínáme ▾“ rozbalí kartu, Esc / klik mimo ji zavře. */
  var gs = document.querySelectorAll('.nav-grp');
  function closeAll(ex) { gs.forEach(function (g) { if (g !== ex) { g.classList.remove('open'); var t = g.querySelector('.nav-top'); if (t) t.setAttribute('aria-expanded', 'false'); } }); }
  document.documentElement.classList.add('js');
  var wide = window.matchMedia('(min-width:1100px)');
  function openG(g, o) { if (o) closeAll(g); g.classList.toggle('open', o); var t = g.querySelector('.nav-top'); if (t) t.setAttribute('aria-expanded', o ? 'true' : 'false'); }
  gs.forEach(function (g) {
    var t = g.querySelector('.nav-top'), tm; if (!t) return;
    // klik: skupinu otevřenou právě najetím myši nechá otevřenou (jinak by ji klik hned zavřel), jinak přepne
    t.addEventListener('click', function (e) {
      e.stopPropagation();
      if (g.hov) { g.hov = false; openG(g, true); } else openG(g, !g.classList.contains('open'));
    });
    // najetí myší otevře jen tuto skupinu (ostatní zavře), odjetí zavře s malým zpožděním
    g.addEventListener('mouseenter', function () { if (!wide.matches) return; clearTimeout(tm); g.hov = !g.classList.contains('open'); openG(g, true); });
    g.addEventListener('mouseleave', function () { if (!wide.matches) return; tm = setTimeout(function () { openG(g, false); }, 200); });
    // klávesnice: fokus na odkazu ve skupině ji otevře, odchod fokusem mimo ji zavře
    g.addEventListener('focusin', function (e) { if (wide.matches && e.target !== t) openG(g, true); });
    g.addEventListener('focusout', function (e) { if (!g.contains(e.relatedTarget)) openG(g, false); });
  });
  if (gs.length) {
    document.addEventListener('click', function (e) { if (!e.target.closest || !e.target.closest('.nav-grp')) closeAll(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(); });
  }
  document.querySelectorAll('.gallery').forEach(function (g) {
    var t = g.querySelector('.track'), p = g.querySelector('.g-prev'), n = g.querySelector('.g-next');
    if (!t || !p || !n) return;
    function step() { var c = t.querySelector('.fcard'); return c ? c.getBoundingClientRect().width + 24 : 300; }
    function upd() {
      var max = t.scrollWidth - t.clientWidth - 2;
      g.classList.toggle('no-scroll', max <= 0);
      p.disabled = t.scrollLeft <= 2; n.disabled = t.scrollLeft >= max;
    }
    p.addEventListener('click', function () { t.scrollBy({ left: -step(), behavior: 'smooth' }); });
    n.addEventListener('click', function () { t.scrollBy({ left: step(), behavior: 'smooth' }); });
    t.addEventListener('scroll', upd, { passive: true }); addEventListener('resize', upd); upd();
  });
})();
/* Zvětšení snímku okna (karty na stránce Funkce): klik otevře snímek přes celou obrazovku, Esc / klik zavře. */
(function () {
  var links = document.querySelectorAll('a.zoom'); if (!links.length || !window.HTMLDialogElement) return;
  var d = document.createElement('dialog'); d.className = 'lb'; d.innerHTML = '<img alt="">';
  document.body.appendChild(d); var im = d.querySelector('img');
  links.forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault(); im.src = a.getAttribute('href'); im.alt = (a.querySelector('img') || {}).alt || ''; d.showModal();
    });
  });
  d.addEventListener('click', function () { d.close(); });
})();
