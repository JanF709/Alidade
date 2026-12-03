/* Alidade — stránka Ke stažení: ověření staženého obrazu v prohlížeči.
   Otisk SHA-256 počítá sha256-worker.js, soubor se nikam neodesílá.
   Známé otisky a texty jsou v data-known / data-msg u #chk (generuje tools/gen_download.py). */
(function () {
  "use strict";
  var box = document.getElementById("chk");
  if (!box) return;
  var known = JSON.parse(box.dataset.known), msg = JSON.parse(box.dataset.msg);
  var input = document.getElementById("chk-file"), out = box.querySelector(".chk-out"),
      bar = out.querySelector(".bar span"), text = out.querySelector(".chk-msg"), hashEl = out.querySelector(".chk-hash code");
  var worker = null;

  function show(state, m, hash) {
    out.hidden = false;
    box.classList.remove("is-ok", "is-bad", "is-run");
    if (state) box.classList.add("is-" + state);
    text.textContent = m;
    hashEl.textContent = hash || "";
  }

  if (!window.Worker || !window.Blob || !Blob.prototype.slice) { show("bad", msg.chk_old); input.disabled = true; return; }

  function check(file) {
    if (!file) return;
    if (worker) worker.terminate();
    worker = new Worker("/sha256-worker.js");
    bar.style.width = "0%";
    show("run", msg.chk_run + " 0 %");
    worker.onmessage = function (ev) {
      var d = ev.data;
      if (d.error) { show("bad", msg.chk_err); return; }
      var pct = Math.floor(d.p * 100);
      bar.style.width = pct + "%";
      if (!d.hash) { text.textContent = msg.chk_run + " " + pct + " %"; return; }
      if (known[d.hash]) show("ok", msg.chk_ok + " " + known[d.hash], "SHA-256 " + d.hash);
      else show("bad", msg.chk_bad, "SHA-256 " + d.hash + " · " + file.name);
      worker.terminate(); worker = null;
    };
    worker.onerror = function () { show("bad", msg.chk_err); };
    worker.postMessage({ file: file });
  }

  input.addEventListener("change", function () { check(input.files[0]); });
  ["dragenter", "dragover"].forEach(function (t) {
    box.addEventListener(t, function (e) { e.preventDefault(); box.classList.add("drag"); });
  });
  ["dragleave", "drop"].forEach(function (t) {
    box.addEventListener(t, function (e) { e.preventDefault(); if (t === "drop" || !box.contains(e.relatedTarget)) box.classList.remove("drag"); });
  });
  box.addEventListener("drop", function (e) { if (e.dataTransfer.files.length) check(e.dataTransfer.files[0]); });
})();
