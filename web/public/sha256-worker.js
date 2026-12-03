/* Alidade — výpočet SHA-256 souboru přímo v prohlížeči (Web Worker, stránka Ke stažení).
   Soubor se čte po částech a nikam se neodesílá. Vlastní implementace podle FIPS 180-4,
   bez cizích knihoven. Zprávy: in {file} → out {p: 0..1} průběžně, {hash: "hex"} nebo {error}. */
"use strict";
var K = new Int32Array([
  0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
  0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
  0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
  0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
  0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
  0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
  0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
  0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2]);
var W = new Int32Array(64), H, buf = new Uint8Array(64), bufLen, total;

function init() {
  H = new Int32Array([0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]);
  bufLen = 0; total = 0;
}

function block(d, o) {
  var i, x, y, t1, t2;
  for (i = 0; i < 16; i++, o += 4) W[i] = (d[o] << 24) | (d[o + 1] << 16) | (d[o + 2] << 8) | d[o + 3];
  for (i = 16; i < 64; i++) {
    x = W[i - 15]; y = W[i - 2];
    W[i] = (W[i - 16] + (((x >>> 7) | (x << 25)) ^ ((x >>> 18) | (x << 14)) ^ (x >>> 3)) + W[i - 7] +
            (((y >>> 17) | (y << 15)) ^ ((y >>> 19) | (y << 13)) ^ (y >>> 10))) | 0;
  }
  var a = H[0], b = H[1], c = H[2], d_ = H[3], e = H[4], f = H[5], g = H[6], h = H[7];
  for (i = 0; i < 64; i++) {
    t1 = (h + (((e >>> 6) | (e << 26)) ^ ((e >>> 11) | (e << 21)) ^ ((e >>> 25) | (e << 7))) +
          ((e & f) ^ (~e & g)) + K[i] + W[i]) | 0;
    t2 = ((((a >>> 2) | (a << 30)) ^ ((a >>> 13) | (a << 19)) ^ ((a >>> 22) | (a << 10))) +
          ((a & b) ^ (a & c) ^ (b & c))) | 0;
    h = g; g = f; f = e; e = (d_ + t1) | 0; d_ = c; c = b; b = a; a = (t1 + t2) | 0;
  }
  H[0] = (H[0] + a) | 0; H[1] = (H[1] + b) | 0; H[2] = (H[2] + c) | 0; H[3] = (H[3] + d_) | 0;
  H[4] = (H[4] + e) | 0; H[5] = (H[5] + f) | 0; H[6] = (H[6] + g) | 0; H[7] = (H[7] + h) | 0;
}

function update(data) {
  var i = 0, n = data.length;
  total += n;
  if (bufLen) {
    var take = Math.min(64 - bufLen, n);
    buf.set(data.subarray(0, take), bufLen); bufLen += take; i = take;
    if (bufLen < 64) return;
    block(buf, 0); bufLen = 0;
  }
  for (; i + 64 <= n; i += 64) block(data, i);
  if (i < n) { buf.set(data.subarray(i), 0); bufLen = n - i; }
}

function finish() {
  var bits = total * 8, len = (bufLen < 56 ? 56 - bufLen : 120 - bufLen) + 8;
  var pad = new Uint8Array(len), hi = Math.floor(bits / 4294967296), lo = bits >>> 0;
  pad[0] = 0x80;
  pad[len - 8] = hi >>> 24; pad[len - 7] = (hi >>> 16) & 255; pad[len - 6] = (hi >>> 8) & 255; pad[len - 5] = hi & 255;
  pad[len - 4] = lo >>> 24; pad[len - 3] = (lo >>> 16) & 255; pad[len - 2] = (lo >>> 8) & 255; pad[len - 1] = lo & 255;
  update(pad);
  var s = "";
  for (var i = 0; i < 8; i++) s += ("00000000" + (H[i] >>> 0).toString(16)).slice(-8);
  return s;
}

var CHUNK = 8 * 1024 * 1024;
function readChunk(blob) {
  if (blob.arrayBuffer) return blob.arrayBuffer();
  return new Promise(function (ok, err) {
    var r = new FileReader(); r.onload = function () { ok(r.result); }; r.onerror = function () { err(r.error); };
    r.readAsArrayBuffer(blob);
  });
}

async function hashFile(file) {
  init();
  var last = 0;
  for (var pos = 0; pos < file.size; pos += CHUNK) {
    update(new Uint8Array(await readChunk(file.slice(pos, pos + CHUNK))));
    var now = Date.now();
    if (now - last > 150) { last = now; self.postMessage({ p: Math.min(pos + CHUNK, file.size) / file.size }); }
  }
  return finish();
}

if (typeof self !== "undefined" && typeof self.postMessage === "function" && typeof window === "undefined") {
  self.onmessage = function (ev) {
    hashFile(ev.data.file).then(function (h) { self.postMessage({ p: 1, hash: h }); },
                                function (e) { self.postMessage({ error: String(e) }); });
  };
}
if (typeof module !== "undefined") module.exports = { init: init, update: update, finish: finish };   // test (Node)
