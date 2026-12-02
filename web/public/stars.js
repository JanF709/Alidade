/* Hvězdné pozadí Alidade: velmi pomalý „let“ hvězdami (hvězdy se rozjíždějí od středu ke krajům),
   třpytění a padající hvězda jednou za 6–16 s. Nové hvězdy vznikají rozházeně, nikdy přímo ve středu.
   Při prefers-reduced-motion hvězdy stojí a padající hvězda se nezobrazuje. */
(function () {
  var host = document.getElementById('sky'); if (!host) return;
  var cv = document.createElement('canvas'); cv.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;display:block';
  host.appendChild(cv);
  var cx = cv.getContext('2d'); if (!cx) return;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var SPEED = 0.035 * 0.3;              // podíl hloubky za sekundu (odsouhlaseno 0,3×)
  var dimHero = !!document.querySelector('.hero'); // na úvodu pod textem žádné jasné hvězdy
  var R = Math.random, TAU = 6.2832, W, H, DPR, stars = [], meteor = null, nextMet = 0, last = 0;

  function spawn(s, fresh) {
    var x, y; do { x = R() * 2 - 1; y = R() * 2 - 1; } while (Math.sqrt(x * x + y * y) < 0.18);
    s.x = x; s.y = y; s.z = fresh ? 0.25 + R() * 0.75 : 0.55 + R() * 0.45;
    s.age = fresh ? 99 : 0; s.ph = R() * TAU; s.tw = 0.4 + R() * 1.2; s.b = R() < 0.08;
  }
  function resize() {
    DPR = Math.min(2, window.devicePixelRatio || 1); W = innerWidth; H = innerHeight;
    cv.width = Math.round(W * DPR); cv.height = Math.round(H * DPR); cx.setTransform(DPR, 0, 0, DPR, 0, 0);
    var n = Math.min(450, Math.round(W * H / 5000));
    while (stars.length < n) { var s = {}; spawn(s, true); stars.push(s); }
    stars.length = n;
    if (reduce) draw(0, 0);
  }
  function dim(px, py) {
    if (!dimHero) return 1;
    var dx = (px - W / 2) / Math.min(300, W * 0.45), dy = (py - H / 2) / Math.min(260, H * 0.36), r = dx * dx + dy * dy;
    return r < 1 ? 0.25 + 0.75 * r : 1;
  }
  function draw(t, dt) {
    cx.clearRect(0, 0, W, H);
    var sc = Math.max(W, H) * 0.3;
    for (var i = 0; i < stars.length; i++) {
      var s = stars[i];
      if (!reduce) { s.z -= SPEED * dt; s.age += dt; }
      var px = W / 2 + s.x / s.z * sc, py = H / 2 + s.y / s.z * sc;
      if (s.z < 0.08 || px < -20 || px > W + 20 || py < -20 || py > H + 20) { spawn(s, false); continue; }
      var near = 1 - s.z;
      var a = (0.25 + 0.75 * near) * (reduce ? 0.85 : 0.7 + 0.3 * Math.sin(t / 1000 * s.tw + s.ph));
      a *= Math.min(1, s.age / 1.5) * dim(px, py);
      var r = (s.b ? 1.1 : 0.6) + near * 1.2;
      cx.globalAlpha = a; cx.fillStyle = '#eef2f9'; cx.beginPath(); cx.arc(px, py, r, 0, TAU); cx.fill();
      if (s.b) { cx.globalAlpha = a * 0.25; cx.beginPath(); cx.arc(px, py, r * 3, 0, TAU); cx.fill(); }
    }
    if (reduce) return;
    if (!meteor && t > nextMet) {
      var left = R() < 0.5, ang = (left ? 18 + R() * 20 : 142 + R() * 20) * Math.PI / 180;
      meteor = { x: W * (left ? 0.1 + R() * 0.45 : 0.45 + R() * 0.45), y: H * (0.05 + R() * 0.4), ang: ang, len: 260 + R() * 260, dur: 0.8 + R() * 0.6, t: 0 };
    }
    if (meteor) {
      meteor.t += dt; var p = meteor.t / meteor.dur;
      if (p >= 1) { meteor = null; nextMet = t + 6000 + R() * 10000; }
      else {
        var d = meteor.len * p, c = Math.cos(meteor.ang), sn = Math.sin(meteor.ang);
        var hx = meteor.x + c * d, hy = meteor.y + sn * d, tl = Math.min(d, 140);
        var al = p < 0.15 ? p / 0.15 : 1 - (p - 0.15) / 0.85;
        var g = cx.createLinearGradient(hx, hy, hx - c * tl, hy - sn * tl);
        g.addColorStop(0, 'rgba(238,242,249,' + (0.9 * al).toFixed(3) + ')'); g.addColorStop(1, 'rgba(238,242,249,0)');
        cx.globalAlpha = 1; cx.strokeStyle = g; cx.lineWidth = 1.4; cx.beginPath(); cx.moveTo(hx, hy); cx.lineTo(hx - c * tl, hy - sn * tl); cx.stroke();
      }
    }
  }
  function frame(t) {
    var dt = Math.min(0.05, (t - last) / 1000); last = t;
    draw(t, dt); requestAnimationFrame(frame);
  }
  addEventListener('resize', resize); resize();
  if (!reduce) requestAnimationFrame(function (t) { last = t; nextMet = t + 2500 + R() * 3500; frame(t); });
})();
