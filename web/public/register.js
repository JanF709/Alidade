// Registrace desky: předvyplnění kódu z adresy (?kod=XXXX-XXXX-XXXX), kontrola polí a odeslání
// na POST /api/registrace (Worker ověří Turnstile a pošle e-mail autorovi). Texty hlášek jsou
// v atributech data-m-* formuláře (generuje web/tools/gen_register.py).
(function () {
  var f = document.getElementById("rg-form");
  if (!f) return;
  // Turnstile: skutečný widget platí jen pro alidade.info; jinde (náhled workers.dev, místní test)
  // testovací veřejný klíč Cloudflaru. Musí proběhnout před načtením api.js (ten je async).
  var ts = f.querySelector(".cf-turnstile");
  if (ts && !/(^|\.)alidade\.info$/.test(location.hostname)) ts.setAttribute("data-sitekey", "1x00000000000000000000AA");
  var RE_KOD = /^[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}$/;
  var kod = document.getElementById("rg-kod");
  var err = document.getElementById("rg-err");
  var btn = document.getElementById("rg-send");
  var m = function (k) { return f.getAttribute("data-m-" + k) || ""; };

  function norm(v) {
    v = (v || "").toUpperCase().replace(/[^0-9A-F]/g, "").slice(0, 12);
    return v.replace(/(.{4})(?=.)/g, "$1-");
  }
  var q = new URLSearchParams(location.search).get("kod");
  if (q && RE_KOD.test(norm(q))) {
    kod.value = norm(q);
    kod.readOnly = true;
    var hint = document.getElementById("rg-kod-hint");
    hint.textContent = hint.getAttribute("data-from");
  }
  kod.addEventListener("input", function () {
    var pos = kod.value.length === kod.selectionStart;
    kod.value = norm(kod.value);
    if (pos) kod.selectionStart = kod.selectionEnd = kod.value.length;
  });

  function showErr(html, field) {
    err.innerHTML = html; err.hidden = false;
    if (field) { field.setAttribute("aria-invalid", "true"); field.focus(); }
  }

  f.addEventListener("submit", function (e) {
    e.preventDefault();
    err.hidden = true;
    Array.prototype.forEach.call(f.querySelectorAll("[aria-invalid]"), function (x) { x.removeAttribute("aria-invalid"); });
    var jm = f.elements.jmeno, em = f.elements.email;
    if (!RE_KOD.test(kod.value)) return showErr(m("code"), kod);
    if (!jm.value.trim()) return showErr(m("name"), jm);
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em.value.trim())) return showErr(m("mail"), em);
    var fd = new FormData(f);
    if (!fd.get("cf-turnstile-response")) return showErr(m("bot"));
    btn.disabled = true; btn.textContent = m("sending");
    fd.append("lang", document.documentElement.lang);
    fetch("/api/registrace", { method: "POST", body: fd })
      .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
      .then(function (res) {
        if (res && res.ok) {
          f.hidden = true;
          var ok = document.getElementById("rg-ok");
          var a = document.createElement("strong"); a.textContent = em.value.trim();
          var p = document.getElementById("rg-ok-p");
          var parts = m("okp").split("{mail}");
          // text je z naší stránky (data-m-okp, může obsahovat odkaz na kontakt), e-mail žadatele jen jako text
          p.innerHTML = parts[0]; p.appendChild(a); p.insertAdjacentHTML("beforeend", parts[1] || "");
          ok.hidden = false; ok.focus();
          return;
        }
        var field = res && res.field === "kod" ? kod : res && res.field === "email" ? em : res && res.field === "jmeno" ? jm : null;
        var key = res && res.field === "kod" ? "code" : res && res.field === "email" ? "mail" : res && res.field === "jmeno" ? "name" : res && res.field === "bot" ? "bot" : "fail";
        showErr(m(key), field);
        if (window.turnstile) try { window.turnstile.reset(); } catch (x) {}
      })
      .catch(function () { showErr(m("fail")); })
      .then(function () { btn.disabled = false; btn.textContent = m("send"); });
  });
})();
