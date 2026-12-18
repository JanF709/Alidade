// Hlasování o dalších zařízeních: pole „Jiný výrobce“, kontrola formuláře a odeslání na POST /api/hlasovani
// (Worker ověří Turnstile a pošle hlas e-mailem). Texty hlášek jsou v data-m-* formuláře (web/tools/gen_vote.py).
(function () {
  var f = document.getElementById("vt-form");
  if (!f) return;
  // Turnstile: skutečný widget platí jen pro alidade.info; jinde testovací veřejný klíč Cloudflaru.
  var ts = f.querySelector(".cf-turnstile");
  if (ts && !/(^|\.)alidade\.info$/.test(location.hostname)) ts.setAttribute("data-sitekey", "1x00000000000000000000AA");
  var err = document.getElementById("vt-err");
  var btn = document.getElementById("vt-send");
  var em = f.elements.email;
  var need = document.getElementById("vt-need");
  var m = function (k) { return f.getAttribute("data-m-" + k) || ""; };

  // „Jiný výrobce“ zobrazí povinné textové pole
  Array.prototype.forEach.call(f.querySelectorAll("[data-other]"), function (cb) {
    var inp = document.getElementById(cb.getAttribute("data-other"));
    cb.addEventListener("change", function () {
      inp.hidden = !cb.checked;
      if (cb.checked) inp.focus(); else inp.value = "";
    });
  });
  // Zápůjčka / testování → upozornění, že je potřeba e-mail
  function needMail() { return f.elements.zapujcka.checked || f.elements.testovani.checked; }
  function upd() { need.hidden = !(needMail() && !em.value.trim()); }
  f.elements.zapujcka.addEventListener("change", upd);
  f.elements.testovani.addEventListener("change", upd);
  em.addEventListener("input", upd);

  function showErr(text, field) {
    err.innerHTML = text; err.hidden = false;
    if (field) { field.setAttribute("aria-invalid", "true"); field.focus(); }
  }

  f.addEventListener("submit", function (e) {
    e.preventDefault();
    err.hidden = true;
    Array.prototype.forEach.call(f.querySelectorAll("[aria-invalid]"), function (x) { x.removeAttribute("aria-invalid"); });
    var picked = f.querySelectorAll("input[name=montaz]:checked, input[name=ostreni]:checked").length;
    if (!picked) return showErr(m("pick"), f.querySelector("input[name=montaz]"));
    var others = f.querySelectorAll("[data-other]:checked");
    for (var i = 0; i < others.length; i++) {
      var inp = document.getElementById(others[i].getAttribute("data-other"));
      if (!inp.value.trim()) return showErr(m("other"), inp);
    }
    var mail = em.value.trim();
    if (mail && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mail)) return showErr(m("mail"), em);
    if (needMail() && !mail) return showErr(m("needmail"), em);
    var fd = new FormData(f);
    if (!fd.get("cf-turnstile-response")) return showErr(m("bot"));
    btn.disabled = true; btn.textContent = m("sending");
    fd.append("lang", document.documentElement.lang);
    fetch("/api/hlasovani", { method: "POST", body: fd })
      .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
      .then(function (res) {
        if (res && res.ok) {
          f.hidden = true;
          var ok = document.getElementById("vt-ok");
          ok.hidden = false; ok.focus();
          return;
        }
        var fld = res && res.field;
        if (fld === "vyber") showErr(m("pick"));
        else if (fld === "montaz_jina" || fld === "ostreni_jine") showErr(m("other"), document.getElementById("vt-" + fld));
        else if (fld === "email") showErr(needMail() && !mail ? m("needmail") : m("mail"), em);
        else if (fld === "bot") showErr(m("bot"));
        else showErr(m("fail"));
        if (window.turnstile) try { window.turnstile.reset(); } catch (x) {}
      })
      .catch(function () { showErr(m("fail")); })
      .then(function () { btn.disabled = false; btn.textContent = m("send"); });
  });
})();
