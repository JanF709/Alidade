/* Tlačítka Kopírovat (stránka Podpora: číslo účtu, IBAN, BIC). Bez JavaScriptu zůstávají skrytá. */
(function () {
  function zaloha(text) {              // starší prohlížeče / stránka bez https
    var t = document.createElement("textarea");
    t.value = text; t.setAttribute("readonly", ""); t.style.position = "fixed"; t.style.opacity = "0";
    document.body.appendChild(t); t.select();
    var ok = false;
    try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
    t.remove();
    return ok;
  }
  document.querySelectorAll("button[data-copy]").forEach(function (b) {
    var stav = b.querySelector(".cp-t"), puvodni = stav.textContent, cas;
    b.hidden = false;
    b.addEventListener("click", function () {
      function hotovo(ok) {
        stav.textContent = ok ? b.dataset.ok : b.dataset.err;
        b.classList.toggle("is-ok", ok);
        clearTimeout(cas);
        cas = setTimeout(function () { stav.textContent = puvodni; b.classList.remove("is-ok"); }, 2500);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(b.dataset.copy).then(function () { hotovo(true); },
          function () { hotovo(zaloha(b.dataset.copy)); b.focus(); });
      } else { hotovo(zaloha(b.dataset.copy)); b.focus(); }
    });
  });
})();
