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
