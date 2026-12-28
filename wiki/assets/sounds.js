// The sound viewer: any soundtrack as a spectrogram, a wave, or rows of pixels, alone or beside another. Everything on show is in the address.
// viewer/sounds.py says where each piece of sound lies in the video files, and makes the pictures used for stretches over LIVE seconds. Shorter ones are drawn here, from the sound.
'use strict';
for (const root of document.querySelectorAll('.sounds')) (async () => {
  document.getElementById('main')?.prepend(root);   // the viewer first, and the article about it below
  const shared = document.createElement('script'); shared.src = '/3d/shared.js';   // what the viewers have in common; its styles are read by sounds.css
  await new Promise(done => { shared.onload = shared.onerror = done; document.head.append(shared); });
  const named = (e, n) => { e.setAttribute('aria-label', n); return e; };
  const load = async (url, range) => { const r = await fetch(url, range && { headers: { Range: `bytes=${range[0]}-${range[1] - 1}` } }); if (!r.ok || range && r.status !== 206) throw Error(`${r.status} ${url}`); return r.arrayBuffer(); };
  let list;
  try { Shared; list = JSON.parse(new TextDecoder().decode(await load(root.dataset.list))); } catch { root.textContent = "The sound viewer didn't load. Reload the page to try again."; return; }
  const LIVE = 200, ROWS_MOST = 300, STEP = .1, WIDE = 1024, HIGH = 320, FLOOR = 120;   // seconds, seconds, seconds to a column, columns and rows of a made picture, and its darkest level in dB
  const rowOf = f => f < 4000 ? f / 25 : f < 8000 ? 160 + (f - 4000) / 62.5 : 224 + (f - 8000) / (16000 / 96);
  const clock = (t, fine = 0) => { const n = t < 0 ? '−' : ''; t = fine ? Math.round(Math.abs(t) * 10 ** fine) / 10 ** fine : Math.floor(Math.abs(t) + .02); const h = Math.floor(t / 3600), m = Math.floor(t / 60) % 60, s = (t % 60).toFixed(fine).padStart(fine ? 3 + fine : 2, '0'); return n + (h ? `${h}:${String(m).padStart(2, '0')}` : m) + ':' + s; };
  const unclock = s => { const p = s.trim().split(':').map(Number); return /\d/.test(s) && p.every(v => v >= 0) ? p.reduce((a, b) => a * 60 + b, 0) : NaN; };
  const COLOURS = (() => { const stops = [[0, 0, 0], [28, 16, 68], [92, 24, 110], [160, 46, 98], [222, 82, 60], [250, 152, 40], [252, 222, 130], [255, 255, 245]], out = new Uint32Array(256), b = new Uint8Array(out.buffer); for (let i = 0; i < 256; i++) { const x = i / 255 * 7, k = Math.min(6, Math.floor(x)); for (let c = 0; c < 3; c++) b[i * 4 + c] = stops[k][c] + (stops[k + 1][c] - stops[k][c]) * (x - k); b[i * 4 + 3] = 255; } return out; })();
  const SIDES = { b: 'Both sides', l: 'Left only', r: 'Right only', d: 'Left minus right' };

  // ---- a soundtrack: its pieces, fetched and decoded when needed
  const decode = (buf, rate, ch) => new OfflineAudioContext(ch, 1, rate).decodeAudioData(buf);
  class Track {
    static open(item) { return Track.all.get(item.id) ?? (async () => { const t = new Track(item); await t.begin(); return t; })().then(t => { if (Track.all.size > 5) Track.all.delete(Track.all.keys().next().value); Track.all.set(item.id, t); return t; }); }
    constructor(item) { this.item = item; this.pieces = new Map(); this.pics = new Map(); }
    async begin() {
      const { json, src } = this.item;
      if (json) { this.info = JSON.parse(new TextDecoder().decode(await load(json))); if (this.info.head) this.head = Uint8Array.from(atob(this.info.head), c => c.charCodeAt(0)); if (atob(this.info.head ?? '').includes('A_OPUS')) this.info.pieces[0][2] = 24; }   // browsers round Opus's first silence up to a whole millisecond
      else {   // a short clip: the whole file at once
        const b = await decode(await load(src), 44100, 2), chs = Array.from({ length: b.numberOfChannels }, (_, i) => b.getChannelData(i));
        this.info = { rate: b.sampleRate, ch: chs.length, n: b.length, same: +(chs.length > 1 && chs[0].every((v, i) => Math.abs(v - chs[1][i]) < 1e-3)), pieces: [[0, 0, 0, 0]] }; this.pieces.set(0, { chs, at: 0, from: 0, to: b.length });
      }
      for (const p of this.info.pieces) p[3] -= Math.round(Math.min(.4 * (p[3] - p[2]), .2 * this.info.rate));   // take over from the piece before a little early: it can end a block of sound short, and this one has settled by then
      this.rate = this.info.rate; this.n = this.info.n; this.long = this.n / this.rate; this.stereo = this.info.ch > 1 && !this.info.same; this.most = Math.max(7, Math.min(18, Math.ceil(400 / (this.long / this.info.pieces.length))));
    }
    at(sample) { const p = this.info.pieces; let a = 0, b = p.length - 1; while (a < b) { const m = (a + b + 1) >> 1; if (p[m][3] <= sample) a = m; else b = m - 1; } return a; }
    async piece(i) {
      let p = this.pieces.get(i);
      if (!p) {
        p = (async () => {
          const [from, to, at, start, pk, count] = this.info.pieces[i], media = new Uint8Array(await load(this.item.src, [from, to])); let data;
          if (this.head) { data = new Uint8Array(this.head.length + media.length); data.set(this.head); data.set(media, this.head.length); }
          else {   // packets of AAC, each with the short label that makes them a stream
            const [profile, rate, ch] = this.info.aac, t = new DataView(await site.table(await load(this.item.bin, [pk, pk + this.info.pieces[i][6]]))); let size = 0, o = 0; for (let k = 0; k < count; k++) size += t.getUint16(k * 6 + 4, true) + 7; data = new Uint8Array(size);
            for (let k = 0; k < count; k++) { const a = t.getUint32(k * 6, true), len = t.getUint16(k * 6 + 4, true), n = len + 7; data.set([0xff, 0xf1, profile << 6 | rate << 2 | ch >> 2, (ch & 3) << 6 | n >> 11, n >> 3 & 255, (n & 7) << 5 | 31, 0xfc], o); data.set(media.subarray(a, a + len), o + 7); o += n; }
          }
          const b = await decode(data.buffer, this.rate, this.info.ch);
          return { chs: Array.from({ length: b.numberOfChannels }, (_, c) => b.getChannelData(c)), at, from: start, to: Math.min(this.info.pieces[i + 1]?.[3] ?? this.n, at + b.length) };
        })();
        this.pieces.set(i, p); p.then(v => { if (this.pieces.get(i) === p) this.pieces.set(i, v); }, () => this.pieces.delete(i));
      } else { this.pieces.delete(i); this.pieces.set(i, p); }   // the last used goes to the back of the queue
      if (this.item.json) while (this.pieces.size > this.most) this.pieces.delete(this.pieces.keys().next().value);
      return p;
    }
    async ready(s0, s1) {   // the pieces that hold these samples, three at a time
      const a = this.at(Math.max(0, s0)), b = this.at(clamp(s1 - 1, 0, this.n - 1)), out = []; let i = a;
      await Promise.all([0, 1, 2].map(async () => { while (i <= b) { const k = i++; out[k - a] = await this.piece(k); } })); return out;
    }
    have(s0, s1) { for (let i = this.at(Math.max(0, s0)), b = this.at(clamp(s1 - 1, 0, this.n - 1)); i <= b; i++) if (!this.pieces.get(i)?.chs) return false; return true; }
    // one picture made in advance: { env: lowest and highest of each column, grey: rows from the top, or null for silence }
    picture(side, l, i) {
      const [from, sizes] = this.info.pics[side], key = side + l + '.' + i; if (!(sizes[l]?.[i] > 0)) return null;
      if (!this.pics.has(key)) {
        let a = from; for (let k = 0; k < l; k++) for (const v of sizes[k]) a += v; for (let k = 0; k < i; k++) a += sizes[l][k];
        const p = load(this.item.bin, [a, a + sizes[l][i]]).then(async raw => {
          const b = await site.picture(raw), env = new Int8Array(b, 0, WIDE * 2); let grey = null;
          if (b.byteLength > WIDE * 2) { const im = await createImageBitmap(new Blob([b.slice(WIDE * 2)], { type: new Uint8Array(b)[WIDE * 2] ? 'image/webp' : 'image/avif' })), c = make('canvas', { width: WIDE, height: HIGH }), g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0); const d = g.getImageData(0, 0, WIDE, HIGH).data; grey = new Uint8Array(WIDE * HIGH); for (let k = 0; k < grey.length; k++) grey[k] = d[k * 4]; }
          return { env, grey };
        });
        this.pics.set(key, p); p.then(v => this.pics.set(key, v), () => this.pics.delete(key)); if (this.pics.size > 60) this.pics.delete(this.pics.keys().next().value);
      }
      return this.pics.get(key);
    }
  }
  Track.all = new Map();

  // ---- measuring the sound. pieces: from ready(). side: b l r d, or 0 and 1 for one channel
  const mixer = (chs, side) => chs.length < 2 || side === 'l' || side === 0 ? [chs[0], null, 0] : side === 'r' || side === 1 ? [chs[1], null, 0] : [chs[0], chs[1], side === 'd' ? -1 : 1];
  function bins(pieces, side, start, step, count) {   // the lowest, highest and mean of each run of step samples
    const lo = new Float32Array(count).fill(NaN), hi = new Float32Array(count).fill(NaN), sum = new Float64Array(count), n = new Uint32Array(count);
    for (const p of pieces) {
      const [a, b, sg] = mixer(p.chs, side); let i = Math.max(0, Math.floor((p.from - start) / step)); const last = Math.min(count - 1, Math.floor((p.to - 1 - start) / step));
      for (; i <= last; i++) {
        const u = Math.max(p.from, Math.ceil(start + i * step)), v = Math.min(p.to, Math.max(Math.ceil(start + (i + 1) * step), step < 1 ? u : 0)); let l = lo[i] === lo[i] ? lo[i] : Infinity, h = hi[i] === hi[i] ? hi[i] : -Infinity, s = 0;
        for (let k = u - p.at, e = v - p.at; k < e; k++) { const x = b ? (a[k] + sg * b[k]) / 2 : a[k]; if (x < l) l = x; if (x > h) h = x; s += x; }
        if (v > u) { lo[i] = l; hi[i] = h; sum[i] += s; n[i] += v - u; }
      }
    }
    return { lo, hi, mean: Float32Array.from(sum, (s, i) => n[i] ? s / n[i] : NaN) };
  }
  function samples(pieces, side, start, out) {   // out.length samples from start; silence outside the soundtrack
    out.fill(0);
    for (const p of pieces) { const u = Math.max(p.from, start), v = Math.min(p.to, start + out.length); if (v <= u) continue; const [a, b, sg] = mixer(p.chs, side); for (let k = u; k < v; k++) out[k - start] = b ? (a[k - p.at] + sg * b[k - p.at]) / 2 : a[k - p.at]; }
    return out;
  }
  const plans = new Map(), plan = N => { if (!plans.has(N)) { const bits = Math.log2(N), rev = new Uint32Array(N), cos = new Float32Array(N / 2), sin = new Float32Array(N / 2), win = new Float32Array(N); for (let i = 0; i < N; i++) { let r = 0; for (let b = 0; b < bits; b++) r |= (i >> b & 1) << bits - 1 - b; rev[i] = r; win[i] = .5 - .5 * Math.cos(2 * Math.PI * i / (N - 1)); } for (let i = 0; i < N / 2; i++) { cos[i] = Math.cos(2 * Math.PI * i / N); sin[i] = Math.sin(2 * Math.PI * i / N); } plans.set(N, { rev, cos, sin, win }); } return plans.get(N); };
  function fft(re, im, N, { rev, cos, sin }) {
    for (let i = 0; i < N; i++) { const j = rev[i]; if (j > i) { let t = re[i]; re[i] = re[j]; re[j] = t; t = im[i]; im[i] = im[j]; im[j] = t; } }
    for (let len = 2; len <= N; len <<= 1) { const h = len >> 1, st = N / len; for (let i = 0; i < N; i += len) for (let k = 0, w = 0; k < h; k++, w += st) { const a = i + k, b = a + h, x = re[b] * cos[w] + im[b] * sin[w], y = im[b] * cos[w] - re[b] * sin[w]; re[b] = re[a] - x; im[b] = im[a] - y; re[a] += x; im[a] += y; } }
  }
  const rest = () => new Promise(r => { const c = new MessageChannel(); c.port1.onmessage = () => { c.port1.close(); r(); }; c.port2.postMessage(0); });
  // W × H levels in dB, from the sound itself. Two real transforms are done as one: two times of one side, or one time of both
  async function measure(pieces, rate, side, t, span, f0, f1, W, H, detail, stale) {
    const tp = span / W, fp = (f1 - f0) / H, N = 2 ** clamp(Math.round(Math.log2(rate * 2.5 * detail * Math.sqrt(tp / fp))), 7, 15), P = plan(N), gain = 20 * Math.log10(2 / (N / 2)), out = new Float32Array(W * H).fill(-200);
    const both = side === 'b' && pieces[0]?.chs.length > 1, per = clamp(Math.ceil(tp * rate / N * 1.5), 1, 6), re = new Float32Array(N), im = new Float32Array(N), at = (x, k) => Math.round((t + (x + (k + .5) / per) * tp) * rate) - N / 2;
    const lows = new Float32Array(H + 1); for (let y = 0; y <= H; y++) lows[y] = (f1 - y * fp) * N / rate;
    let since = performance.now(); const col = new Float32Array(N / 2 + 1), next = new Float32Array(N / 2 + 1);
    const paint = (x, p) => { for (let y = 0; y < H; y++) { const b = lows[y], a = lows[y + 1]; if (a > N / 2) continue; let v = 0; if (b - a >= 1) for (let k = Math.max(0, Math.ceil(a)), e = Math.min(N / 2, Math.floor(b)); k <= e; k++) { if (p[k] > v) v = p[k]; } else { const m = Math.min((a + b) / 2, N / 2), k = Math.floor(m), g = m - k; v = p[k] * (1 - g) + p[Math.min(N / 2, k + 1)] * g; } out[y * W + x] = v > 1e-20 ? 10 * Math.log10(v) + gain : -200; } };
    for (let x = 0; x < W; x += both ? 1 : 2) {
      col.fill(0); next.fill(0);
      for (let k = 0; k < per; k++) {
        if (both) { samples(pieces, 0, at(x, k), re); samples(pieces, 1, at(x, k), im); } else { samples(pieces, side, at(x, k), re); samples(pieces, side, at(x + 1, k), im); }
        for (let i = 0; i < N; i++) { re[i] *= P.win[i]; im[i] *= P.win[i]; }
        fft(re, im, N, P);
        for (let i = 0; i <= N / 2; i++) { const j = N - i & N - 1, a = (re[i] + re[j]) / 2, b = (im[i] - im[j]) / 2, c = (im[i] + im[j]) / 2, d = (re[j] - re[i]) / 2, p = a * a + b * b, q = c * c + d * d; if (both) col[i] += Math.max(p, q) / per; else { col[i] += p / per; next[i] += q / per; } }
      }
      paint(x, col); if (!both && x + 1 < W) paint(x + 1, next);
      if (performance.now() - since > 14) { await rest(); if (stale()) return null; since = performance.now(); }
    }
    return out;
  }

  // ---- playing. The sound is worked out here for every speed and direction, so that all buffers run at the usual rate and join to the exact sample
  let volume = -12, muted = false, guard = true; const contexts = new Map(), dB = v => 10 ** (v / 20);
  function levels() {   // The limiter follows the volume, so a loud passage after a quiet one that was turned up stays bearable. Browsers raise a compressor's output by .6 of what it takes off the loudest sound: that is undone here
    for (const { c, g, l, out } of contexts.values()) { const at = guard ? -24 : -3; l.threshold.value = at; out.gain.value = dB(at * .95 * .6); g.gain.setTargetAtTime(muted ? 0 : dB(volume), c.currentTime, .015); }
  }
  function speaker(rate) {   // one for each sample rate, so that nothing is resampled on the way
    if (!contexts.has(rate)) {
      if (navigator.audioSession) navigator.audioSession.type = 'playback';   // iPhones: play although the ring switch is off, as a video does
      const c = new AudioContext({ sampleRate: rate }), g = c.createGain(), l = c.createDynamicsCompressor(), out = c.createGain(); g.gain.value = muted ? 0 : dB(volume); l.knee.value = 0; l.ratio.value = 20; l.attack.value = .002; l.release.value = .2; g.connect(l).connect(out).connect(c.destination); contexts.set(rate, { c, g, l, out }); levels();
    }
    return contexts.get(rate);
  }
  // A course p runs through the samples of a track: from p.from for p.first samples, up or down, and then round p.lo to p.hi for ever if p.loop. take() gives n samples of it from place u
  async function take(p, u, n) {
    const out = p.sides.map(() => new Float32Array(n));
    const run = async (top, count) => { const a = p.back ? top - count : top, pieces = await p.track.ready(a, a + count); return p.sides.map(c => { const x = samples(pieces, c, a, new Float32Array(count)); return p.back ? x.reverse() : x; }); };
    for (let i = Math.max(0, -u); i < n;) {
      const q = u + i; let part, from = 0, count;
      if (q < p.first) { count = Math.min(n - i, p.first - q); part = await run(p.back ? p.from - q : p.from + q, count); }
      else if (!p.loop) break;
      else {
        const at = (q - p.first) % p.loop; count = Math.min(n - i, p.loop - at);
        if (p.loop < p.track.rate * 10) { part = p.ring ??= await run(p.back ? p.hi : p.lo, p.loop); from = at; } else part = await run(p.back ? p.hi - at : p.lo + at, count);
      }
      part.forEach((x, c) => out[c].set(x.subarray(from, from + count), i)); i += count;
    }
    return out;
  }
  const PHASES = 64;
  function filter(p) {   // a windowed sinc for this speed: nothing above what the output can hold is folded down
    const cut = Math.min(1, 1 / p.speed) * .97, half = Math.ceil(14 / cut), sets = []; p.half = half;
    return ph => sets[ph] ??= (() => { const f = new Float32Array(half * 2); let sum = 0; for (let i = 0; i < f.length; i++) { const x = i - half + 1 - ph / PHASES, w = Math.abs(x) < half ? .5 + .5 * Math.cos(Math.PI * x / half) : 0, y = Math.PI * x * cut; f[i] = w * (Math.abs(y) < 1e-6 ? 1 : Math.sin(y) / y); sum += f[i]; } return f.map(v => v / sum); })();
  }
  async function render(p, n) {   // the next n samples to be heard
    if (p.speed === 1) return take(p, p.out, n);
    if (!p.keep) {
      p.taps ??= filter(p); const base = Math.floor(p.out * p.speed) - p.half, src = await take(p, base, Math.ceil(n * p.speed) + p.half * 2 + 3);
      return src.map(x => { const y = new Float32Array(n); for (let j = 0; j < n; j++) { const pos = (p.out + j) * p.speed; let i = Math.floor(pos), ph = Math.round((pos - i) * PHASES); if (ph === PHASES) { ph = 0; i++; } const f = p.taps(ph), o = i - base - p.half + 1; let v = 0; for (let k = 0; k < f.length; k++) v += f[k] * x[o + k]; y[j] = v; } return y; });
    }
    // The same pitch at another speed: slices of a fiftieth of a second, each begun where it best continues the slice before, and faded into it
    const hop = p.hop, slack = hop >> 1, m0 = p.out / hop, count = Math.ceil(n / hop), goal = m => Math.round(m * hop * p.speed), lo = Math.min(goal(m0) - slack, p.was + hop), src = await take(p, lo, goal(m0 + count - 1) + slack + hop * 2 - lo + 1), out = src.map(() => new Float32Array(count * hop));
    const mono = src.length < 2 ? src[0] : src[0].map((v, i) => v + src[1][i]);
    for (let q = 0; q < count; q++) {
      const g = goal(m0 + q), next = p.was + hop - lo; let best = g - lo, most = -Infinity;
      if (m0 + q) for (let d = -slack; d <= slack; d += 2) { const a = g + d - lo; let xy = 0, yy = 1e-9; for (let i = 0; i < hop; i += 3) { const y = mono[a + i]; xy += mono[next + i] * y; yy += y * y; } const s = xy / Math.sqrt(yy); if (s > most) { most = s; best = a; } }
      src.forEach((x, c) => { for (let i = 0; i < hop; i++) { const w = m0 + q ? .5 - .5 * Math.cos(Math.PI * (i + .5) / hop) : 1; out[c][q * hop + i] = x[best + i] * w + (w < 1 ? x[next + i] * (1 - w) : 0); } }); p.was = best + lo;
    }
    return out;
  }
  const keep = (blob, name) => { const href = URL.createObjectURL(blob); make('a', { href, download: name }).click(); setTimeout(() => URL.revokeObjectURL(href), 20000); };

  // ---- one side of the viewer
  const FRESH = { t: 0, s: 1e9, f0: 0, f1: 8000, ch: 'b', level: null, view: 'spec', px: 128, w: 256, read: 'peak', mirror: false, invert: false, slide: 0, detail: 1, range: 72, speed: 1, keep: false, back: false, repeat: false, from: null, to: null, head: 0 };
  const SPEEDS = [[.0625, '1/16'], [.125, '⅛'], [.25, '¼'], [.5, '½'], [.75, '¾'], [1, '1'], [1.5, '1½'], [2, '2'], [4, '4'], [8, '8'], [16, '16'], [32, '32']], TOPS = [[500, '500 Hz'], [1000, '1 kHz'], [2000, '2 kHz'], [4000, '4 kHz'], [8000, '8 kHz'], [24000, '24 kHz']];
  const lower = s => s.toLowerCase().replace(/[♐⊕\uFE0E]/g, '').trim();
  class Side {
    constructor(name, id) {
      this.v = { ...FRESH }; this.fitted = true; this.turn = 0; this.job = 0;
      const button = (textContent, onclick, label) => { const b = make('button', { textContent, onclick, type: 'button' }); if (label) named(b, label); return b; };
      const choice = (label, entries, onchange) => { const s = make('select', { onchange: () => onchange(s.value) }); s.append(...entries.map(([v, t]) => make('option', { value: v, textContent: t }))); return [make('label', {}, label, s), s]; };
      const head = make('div', { className: 'combo' });
      this.list = Shared.chooser(head, { id, name: 'Sounds', unit: 'sounds, places and series', groups: this.groups(), now: () => this.key_ ?? '', label: () => this.item && sign(this.item.title), go: x => { jump = true; x.go(); this.stage.focus({ preventScroll: true }); }, also: typed => this.numbers(typed),
        nothing: ['Nothing fits. A clip of the first channel or of Twitter is found by its whole number.'] });
      this.before = button('Previous', () => this.step(-1)); this.after = button('Next', () => this.step(1));
      this.bands = [0, 1, 2].map(() => make('i', { className: 's-sel', hidden: true })); this.spec = make('canvas', { className: 's-spec' }); this.over = make('canvas', { className: 's-over' }); this.times = make('canvas', { className: 's-times' }); this.line = make('i', { className: 's-head' }); this.tip = make('span', { className: 's-tip', hidden: true });
      this.stage = named(make('div', { className: 's-stage', tabIndex: 0 }, this.spec, this.over, this.bands[0], this.line, this.tip), 'Sound as a picture. Press to play from that point, drag to select. Space plays and stops, the arrow keys move, plus and minus zoom, 0 shows everything, I and O set the start and the end of a selection, Escape clears it'); this.stage.setAttribute('role', 'application');
      this.wave = make('canvas', { className: 's-wave' }); this.waveNote = make('span', { className: 's-tip' }); this.waveLine = make('i', { className: 's-head' }); this.waveBox = make('div', { className: 's-wavebox' }, this.wave, this.bands[1], this.waveLine, this.waveNote);
      this.whole = make('canvas'); this.box_ = make('i'); this.strip = make('div', { className: 's-strip', tabIndex: 0 }, this.whole, this.bands[2], this.box_); named(this.strip, 'The whole soundtrack. Press or drag to move the view'); this.strip.setAttribute('role', 'slider'); this.strip.setAttribute('aria-valuemin', 0);
      this.go = button('', () => this.toggle()); this.go.className = 'v-sign'; this.sign(false); this.long = make('span');
      this.bar = named(make('input', { type: 'range', className: 'v-seek', min: 0, step: 'any', value: 0, oninput: () => { if (!this.track) return; if (this.sliding === undefined) { this.sliding = !!this.playing; this.stop(); } this.head(+this.bar.value); this.reveal(this.v.head); }, onchange: () => { const on = this.sliding; this.sliding = undefined; if (on) this.play(this.v.head); } }), 'Place in the sound');
      this.mute = button('', () => { muted = !muted; levels(); loudness(); }); this.mute.className = 'v-sign'; this.loud = named(make('input', { type: 'range', className: 'v-loud', min: -40, max: 40, step: 1, oninput: () => { volume = +this.loud.value; muted = false; levels(); loudness(); } }), 'Volume in decibels');
      this.time = named(make('input', { className: 'v-when', autocomplete: 'off', onchange: () => { const t = unclock(this.time.value); if (t >= 0 && t <= this.track?.long) { this.head(t); this.reveal(t); } this.tick(); } }), 'Position, as minutes:seconds or hours:minutes:seconds');
      [this.chBox, this.ch] = choice('Channel ', Object.entries(SIDES), v => this.set({ ch: v })); [this.topBox, this.top] = choice('Pitch up to ', [['fit', 'as high as the sound'], ...TOPS, ['', 'as zoomed']], v => { if (v === 'fit') { this.v.f0 = 0; this.v.f1 = 8000; this.fitted = true; this.need = 0; this.controls(); this.draw(); remember(); } else if (v) { this.fitted = false; this.frame(this.v.t, this.v.s, 0, +v); } }); this.top.lastChild.hidden = true;
      [this.detailBox, this.detail] = choice('Sharper in ', [[1, 'both'], [.25, 'time'], [4, 'pitch']], v => this.set({ detail: +v })); this.detailBox.title = 'A short measurement places a sound exactly in time, a long one exactly in pitch'; [this.rangeBox, this.range] = choice('Contrast ', [[96, 'low'], [72, 'normal'], [36, 'high']], v => { this.v.range = +v; this.paint(); remember(); }); [this.speedBox, this.speed] = choice('Speed ', SPEEDS, v => this.set({ speed: +v }));
      this.level = named(make('input', { type: 'range', min: -110, max: 0, step: 1, oninput: () => { this.v.level = -110 - +this.level.value; this.auto.checked = false; this.paint(); remember(); } }), 'Level drawn brightest'); this.auto = make('input', { type: 'checkbox', checked: true, onchange: () => { this.v.level = this.auto.checked ? null : Math.round(this.peak ?? -20); this.paint(); remember(); } });
      this.levelBox = make('span', { className: 's-level' }, 'Brightness', this.level, make('label', {}, this.auto, 'Auto'));
      this.key = make('p', { className: 'dim s-key' }, make('span'), make('i'), make('span')); this.key.children[1].style.background = `linear-gradient(90deg, ${Array.from({ length: 8 }, (_, i) => { const c = COLOURS[Math.round(i * 255 / 7)]; return `rgb(${c & 255} ${c >> 8 & 255} ${c >> 16 & 255})`; })})`;
      this.kinds = [['spec', 'Spectrogram'], ['rows', 'Rows']].map(([k, t]) => { const b = button(t, () => { if (k === 'rows' && this.v.s > ROWS_MOST) this.frame(this.v.t, 60); this.set({ view: k }); }); b.dataset.k = k; b.title = k === 'rows' ? 'The sound laid out as a picture, in rows of a fixed length, like a composite' : 'Time from left to right, pitch from bottom to top'; return b; });
      const num = (k, label, step, min) => { const i = make('input', { type: 'number', step, min, onchange: () => { const v = +i.value; if (Number.isFinite(v) && (min === undefined || v >= min)) this.set({ [k]: v }); else i.value = this.v[k]; } }); i.dataset.k = k; return make('label', {}, label, i); }, tick = (k, label) => { const i = make('input', { type: 'checkbox', onchange: () => this.set({ [k]: i.checked }) }); i.dataset.k = k; return make('label', { className: 's-tick' }, i, label); };
      this.slider = named(make('input', { type: 'range', min: 8, max: 600, step: 1, oninput: () => this.set({ w: +this.slider.value }) }), 'Pixels in a row'); [this.readBox, this.read] = choice('Shade shows the ', [['peak', 'highest sample'], ['mean', 'average']], v => this.set({ read: v }));
      this.found = make('span', { className: 'dim' }); this.found.setAttribute('role', 'status');
      this.rowsBox = make('div', { className: 's-tools s-rows' }, num('px', 'Samples to a pixel ', 'any', 1), num('w', 'Pixels in a row ', 'any', 2), this.slider, this.readBox, num('slide', 'Move sideways ', 1), tick('mirror', 'Mirror'), tick('invert', 'High is dark'), button('Calculate the row length', () => this.guess()), this.found);
      this.ticks = [['keep', 'Keep the pitch'], ['back', 'Backward'], ['repeat', 'Repeat']].map(([k, t]) => tick(k, t)); this.keepBox = this.ticks[0];
      const deck = make('div', { className: 'v-deck' }, this.bar,
        make('div', { className: 'v-line' }, this.go, make('span', { className: 'v-time' }, this.time, this.long), this.mute, this.loud, ...(document.fullscreenEnabled ? [Object.assign(named(button('', () => document.fullscreenElement ? document.exitFullscreen() : viewer.requestFullscreen()), 'Full screen'), { className: 'v-sign', innerHTML: Shared.signs.full, title: 'Full screen' })] : [])),
        make('div', { className: 'v-line' }, make('span', { className: 's-word', textContent: 'Zoom' }), Object.assign(button('−', () => this.zoom(2), 'Zoom out in time'), { className: 'v-sign' }), Object.assign(button('+', () => this.zoom(.5), 'Zoom in in time'), { className: 'v-sign' }), button('Whole', () => this.frame(0, 1e9), 'Show the whole soundtrack'), make('div', { className: 'v-seg v-end' }, ...this.kinds)));
      const guarded = make('input', { type: 'checkbox', checked: true, onchange: () => { guard = guarded.checked; for (const x of document.querySelectorAll('.s-guard input')) x.checked = guard; levels(); } });
      this.compare = button('Compare with a second sound', () => { setMode('side'); B.box.scrollIntoView({ block: matchMedia('(max-width: 1060px)').matches ? 'start' : 'nearest' }); }); this.changed = make('span', { textContent: ' (changed)', hidden: true });
      const edge = (k, label) => { const i = make('input', { autocomplete: 'off', className: 's-time', onchange: () => { const t = unclock(i.value); if (Number.isFinite(t)) this.select(k === 'from' ? t : this.v.from, k === 'to' ? t : this.v.to); else this.controls(); } }); i.dataset.k = k; return make('label', {}, label, i); };
      this.span = make('span', { className: 'dim' }); this.selBox = make('div', { className: 's-tools s-chosen', hidden: true }, make('b', { textContent: 'Selection' }), edge('from', 'from '), edge('to', 'to '), this.span, button('Zoom to it', () => { const { from, to } = this.v, r = to - from; this.frame(from - r * .05, r * 1.1); }), button('Clear', () => this.select(null, null)));
      this.wav = button('Save WAV', () => this.save()); this.wav.title = 'The selection, or the part on show, as a sound file'; this.saved = make('span', { className: 'dim' }); this.saved.setAttribute('role', 'status'); const png = button('Save PNG', () => this.picture()); png.title = 'The picture as shown';
      this.words = make('p', { className: 'dim' }); this.said = make('p', { hidden: true }); this.clipSaid = make('p', { hidden: true }); this.same = make('p', { className: 'dim', hidden: true }); this.ways = make('ul', { className: 'v-links' }); this.places = make('ul', { className: 's-places' }); this.placesBox = make('div', {}, make('h2', { textContent: 'Notable places' }), this.places); this.lostNote = make('p', { hidden: true }); this.lostNote.setAttribute('role', 'alert');
      this.more = make('details', { className: 'v-more' }, make('summary', {}, make('span', {}, 'More: compare, channel, speed, colors, saving', this.changed)),
        make('div', { className: 's-tools' }, this.compare, this.chBox, this.speedBox, ...this.ticks, make('label', { className: 's-tick s-guard', title: 'Holds everything above about −24 dB down to that level' }, guarded, 'Limit loud sounds')),
        make('div', { className: 's-tools' }, this.topBox, this.levelBox, this.rangeBox, this.detailBox), this.key, make('div', { className: 's-tools' }, png, this.wav, this.saved));
      this.box = named(make('section', { className: 'viewer s-side' }, make('div', { className: 'v-head' }, make('label', { className: 'unseen', htmlFor: id }, 'Sound'), head, this.before, this.after),
        make('div', { className: 's-main' }, make('div', { className: 'v-panel' }, this.stage, this.times, this.waveBox, this.strip, deck, this.selBox, this.rowsBox), make('p', { className: 'dim s-loud', textContent: 'A press on the picture plays from there. Some soundtracks are loud and harsh; the volume starts low.' }), this.more),
        make('div', { className: 'v-facts' }, this.lostNote, this.clipSaid, this.said, this.words, this.same, this.ways, this.placesBox)), name);
      this.gestures(); new ResizeObserver(() => { if (this.stage.clientWidth) { this.draw(); this.drawWhole(); } }).observe(this.stage);
    }
    get W() { return Math.max(1, Math.round(this.stage.clientWidth * Math.min(devicePixelRatio, 1.5))); } get H() { return Math.max(1, Math.round(this.stage.clientHeight * Math.min(devicePixelRatio, 1.5))); }

    sign(on) { this.go.innerHTML = Shared.signs[on ? 'pause' : 'play']; this.go.title = on ? 'Stop (space bar)' : 'Play (space bar)'; named(this.go, on ? 'Stop' : 'Play'); }

    // the list: the soundtracks by channel, the notable places, the sounds in the articles; and, once a number is typed, the clips with that number
    groups() {
      const by = new Map(), of = (s, items) => items.map(i => ({ key: i.k, title: sign(i.t), more: i.pt ? `in the article “${sign(i.pt)}”` : '', words: () => `${s.title} ${(Shared.page(i.k) ?? [])[1] ?? ''}`, go: () => this.open(i.k) }));
      for (const s of list) {
        if (s.id === 'articles') continue; if (!by.has(s.group)) by.set(s.group, []); const put = by.get(s.group), title = sign(s.title);
        if (s.clips) put.push({ key: `clip/${s.id}/`, title, more: `${s.clips.reduce((n, c) => n + c[2], 0).toLocaleString('en')} clips`, go: () => this.pick(s.id), ...(s.clips.length > 1 ? { of: s.clips.map((c, p) => ({ key: `clip/${s.id}/${p}`, title: `${title}, ${c[0][0].toLowerCase()}${c[0].slice(1)}`, more: `${c[2].toLocaleString('en')} clips`, go: () => this.clip(p, 0, s) })), ofName: `${title}: ${s.clips.length} parts` } : {}) });
        else if (s.items.length > 1) put.push({ title, of: of(s, s.items), ofName: `${title}, ${s.items.length} videos` }); else put.push(...of(s, s.items));
      }
      const groups = [...by].map(([name, items]) => ({ name, items })), places = list.flatMap(s => (s.places ?? []).map((p, i) => ({ key: `place/${s.id}/${i}`, title: sign(p.name.includes(s.title) ? p.name : `${s.title}, ${p.name}`), more: sign(p.say), words: () => `${s.title} ${p.title}`, go: () => this.address(p.at) }))), heard = list.find(s => s.id === 'articles');
      groups.push({ name: 'Notable places', items: [{ title: 'Notable places', of: places, ofName: `${places.length} notable places in the sounds` }] }); if (heard) groups.push({ name: 'Made by this project', items: [{ title: sign(heard.title), of: of(heard, heard.items), ofName: `${heard.items.length} sounds from the articles` }] });
      return groups;
    }
    numbers(typed) {
      const m = /^(.*?)\s*(\d{1,6})$/.exec(lower(typed)), from = m ? list.filter(s => s.clips && lower(s.title).includes(m[1])) : []; if (!from.length) return null; const n = +m[2], hits = [];
      return Promise.all(from.map(async s => { try { (await Promise.all(s.clips.map((_, p) => this.lists(s, p)))).forEach((l, p) => l.n.forEach((v, i) => { if (v === n) hits.push({ key: `number/${s.id}/${p}.${i}`, title: sign(`${l.title}${l.title === '♐' ? '' : ' '}${n}`), more: `a clip of ${sign(s.title)}${s.clips.length > 1 ? `, ${s.clips[p][0].toLowerCase()}` : ''}`, go: () => this.open(`clip/${s.id}/${n}${s.clips.length > 1 ? `@${p}.${i}` : ''}`) }); })); } catch (e) { console.error(e); } })).then(() => ({ name: 'Clips', items: hits.slice(0, 20) }));
    }
    beside(by) { const all = this.s.id === 'articles' ? this.s.items : list.flatMap(s => s.id === 'articles' ? [] : s.items ?? []); return all[(all.findIndex(i => i.k === this.item.k) + by + all.length) % all.length]; }
    step(by) { if (!this.item) return; jump = true; return this.at ? this.clip(this.at[0], this.at[1] + by) : this.open(this.beside(by).k); }
    look() { const b = this.stage.getBoundingClientRect(); if (b.top < 0 || b.top > innerHeight * .6) this.box.scrollIntoView({ block: 'start' }); }

    // choosing: a page of the menu, then one of its videos, or one clip out of thousands
    pick(id) { const s = list.find(s => s.id === id); return s.places?.[0]?.at.startsWith(s.items ? '' : 'clip/') && !s.items ? this.address(s.places[0].at) : this.open(s.items ? s.items[0].k : `clip/${s.id}/`); }
    async lists(s, p) { s.parts ??= []; return s.parts[p] ??= load(s.clips[p][1]).then(b => JSON.parse(new TextDecoder().decode(b))).catch(e => { s.parts[p] = null; throw e; }); }
    async clip(p, i, s = this.s) {   // step on to the next part at the end of one
      const mine = ++this.turn, n = s.clips.length;
      try {
        if (i < 0) { p = (p + n - 1) % n; i = (await this.lists(s, p)).n.length - 1; } else if (i >= (await this.lists(s, p)).n.length) { p = (p + 1) % n; i = 0; }
        const l = await this.lists(s, p); if (mine === this.turn) return this.open(`clip/${s.id}/${l.n[i]}${n > 1 ? `@${p}.${i}` : ''}`);   // unless something else was chosen meanwhile
      } catch (e) { console.error(e); if (mine === this.turn) this.note("The list of clips didn't load. Try again."); }
    }
    async resolve(key) {
      if (!key.startsWith('clip/')) { for (const s of list) { const it = s.items?.find(i => i.k === key); if (it) return { s, item: { id: it.h, k: key, title: it.t, json: it.j, bin: it.b, src: it.src, shared: it.same, page: it.page, pt: it.pt } }; } return null; }
      const [, name, what = ''] = key.split('/'), s = list.find(s => s.id === name && s.clips); if (!s) return null;
      let [n, place] = what.split('@'), p = 0, i = 0;
      if (place) [p, i] = place.split('.').map(Number); else if (n) { const all = await Promise.all(s.clips.map((_, q) => this.lists(s, q))); p = all.findIndex(l => l.n.includes(+n)); if (p < 0) return null; i = all[p].n.indexOf(+n); }
      if (!s.clips[p]) return null; const l = await this.lists(s, p); if (!(i in l.n)) return null; const say = l.say?.[i] ?? ' ', kind = l.kinds?.[say.charCodeAt(0) - 97] ?? (say.trim() && `the voice says ${say}`);
      return { s, at: [p, i], item: { id: `${name} ${p}.${i}`, k: `clip/${name}/${l.n[i]}${s.clips.length > 1 ? `@${p}.${i}` : ''}`, title: `${l.title}${l.title === '♐' ? '' : ' '}${l.n[i]}`, src: l.base + (l.counted ? i : l.n[i]) + l.end, say: kind } };
    }
    async open(key, v = {}) {
      const mine = ++this.turn; this.stop(); this.note('Loading…');
      let f, track; try { f = await this.resolve(key); this.lost = f ? '' : key; f ??= await this.resolve(root.dataset.first); if (mine !== this.turn) return; this.menu(f); this.track = null; clearTimeout(this.wait); this.job++; track = await Track.open(f.item); } catch (e) { console.error(e); if (mine === this.turn) this.long.textContent = '', this.note("This sound didn't load, or this browser can't decode it. Choose it again to retry."); return; }
      if (mine !== this.turn) return;
      this.track = track; this.last = this.lastWave = null; this.need = 0; if ('f1' in v) this.fitted = false; const same = { f0: this.fitted ? 0 : this.v.f0, f1: this.fitted ? 8000 : this.v.f1, speed: this.v.speed, keep: this.v.keep, back: this.v.back, repeat: this.v.repeat, detail: this.v.detail, range: this.v.range };
      this.v = { ...FRESH, ...same, ...v }; if (!track.stereo) this.v.ch = 'b'; this.saved.textContent = ''; this.select(this.v.from, this.v.to, false); if (!('head' in v)) this.v.head = Math.max(0, this.v.t); this.fit(); this.note(''); this.about(); this.controls(); this.draw(); this.drawWhole(); this.tick(); remember();
    }
    menu({ s, item, at }) {
      this.s = s; this.item = item; this.at = at; this.key_ = !at ? item.k : `clip/${s.id}/${s.clips.length > 1 ? at[0] : ''}`; this.list.say();
      for (const [b, by, word] of [[this.before, -1, 'Previous'], [this.after, 1, 'Next']]) b.title = at ? `${word} clip` : `${word}: ${sign(this.beside(by).t)}`;
      this.places.replaceChildren(...(s.places ?? []).map(p => { const b = make('button', { type: 'button', textContent: sign(p.name), onclick: () => { jump = true; this.address(p.at); this.look(); } }); b.dataset.at = p.at; return make('li', {}, b, make('span', {}, sign(p.say), ' ', make('a', { href: '/wiki/' + p.page, textContent: p.title }))); })); this.placesBox.hidden = !s.places?.length;
      const own = item.k.split('@')[0]; this.marks = (s.places ?? []).filter(p => p.at.split('&')[0] === own).flatMap(p => { const m = /(?:^|, )(\d+:[\d:.]+)(?:, |$)(.*)/.exec(p.name); return m ? [{ t: unclock(m[1]), name: sign(m[2]) }] : []; });
    }
    about() {
      const { track: k, item: i, s } = this, sides = k.info.ch < 2 ? 'One channel' : k.info.same ? 'Left and right are the same' : 'Left and right';
      const own = /^(clip|file)\//.test(i.k), key = !own ? i.k : this.at ? [`clips/${s.clips[this.at[0]][0].toLowerCase().replace(' ', '-')}`, `clips/${s.id}`].find(k => Shared.page(k)) ?? '' : '', about = s.page && s.id !== 'articles' ? [s.page, s.title] : i.page ? [i.page, i.pt] : null;
      this.lostNote.hidden = !this.lost; this.lostNote.textContent = this.lost ? `The address names a sound that is not here (${this.lost.slice(0, 60)}). ${sign(i.title)} is shown instead.` : ''; Shared.describe(this.said, key);
      const known = this.at && s.places?.find(p => p.at.split('&')[0].split('@')[0] === i.k.split('@')[0]); this.clipSaid.hidden = !known; this.clipSaid.textContent = known ? sign(`${known.name}. ${known.say}`) : ''; if (this.at && !this.said.hidden) this.said.prepend('About the series: ');
      this.words.textContent = `${i.say ? `${i.say[0].toUpperCase()}${i.say.slice(1)}. ` : ''}${sides}${i.json ? `, ${k.rate.toLocaleString('en')} samples a second` : ''}.`; this.sameAs(i.shared); this.long.textContent = ` / ${clock(k.long, k.long < 60 ? 1 : 0)}`;
      Shared.links(this.ways, [about && ['/wiki/' + about[0], `Read about ${sign(about[1])}`], own ? [i.src, this.at ? 'Open the video file' : 'Open the sound file'] : [`/viewer#${i.k}`, 'Play the video from this moment'], !own && [`/3d#${i.k}`, 'View its colors in 3D'], !own && [`/viewer#composites/${i.k}`, 'Open in the composite maker'], ['/wiki/what-is-this', 'What Unfavorable Semicircle is']]);
      if (!own) { const video = this.ways.querySelector('a[href*="viewer.html#"]'); video.onpointerdown = video.onfocus = video.onclick = () => { video.href = `/viewer#${i.k}@${Math.max(.01, this.now()).toFixed(2)}`; }; }
    }

    sameAs(title) { const twin = title && list.flatMap(s => s.items ?? []).find(x => x.t === title); this.same.hidden = !title; if (title) this.same.replaceChildren('The same soundtrack as ', twin ? make('a', { href: `/wiki/sound-viewer#${twin.k}`, textContent: sign(title) }) : sign(title), '.'); }

    // changing the view
    fit() { const v = this.v, long = this.track.long, most = Math.max(long, together() ? other(this).track?.long ?? 0 : 0); v.s = clamp(v.s, Math.min(.002, long), most); if (v.view === 'rows') v.s = Math.min(v.s, ROWS_MOST); v.t = clamp(v.t, Math.min(0, long - v.s), Math.max(0, long - v.s)); if (v.f1 - v.f0 < 100) v.f1 = v.f0 + 100; v.f1 = clamp(v.f1, 100, 24000); v.f0 = clamp(v.f0, 0, v.f1 - 100); }
    frame(t, s, f0 = this.v.f0, f1 = this.v.f1, echo = true) {
      if (!this.track) return; const v = this.v, was = v.t; if (f0 !== v.f0 || f1 !== v.f1) this.fitted = false; Object.assign(v, { t, s, f0, f1 }); this.fit(); this.controls(); this.draw(); this.mark();
      if (echo && together()) { const o = other(this); if (o.track) o.frame(o.v.t + v.t - was, v.s, v.f0, v.f1, false); } remember();
    }
    zoom(by, a = clamp((this.v.head - this.v.t) / this.v.s, 0, 1)) { const v = this.v, s = clamp(v.s * by, .002, 1e6), real = Math.min(s, v.view === 'rows' ? ROWS_MOST : Math.max(this.track?.long ?? 0, together() ? other(this).track?.long ?? 0 : 0)); this.frame(v.t + a * (v.s - real), real); }
    pitch(by, a = 0) { const v = this.v, r = v.f1 - v.f0, n = clamp(r * by, 100, 24000), f0 = clamp(v.f0 + a * (r - n), 0, 24000 - n); this.frame(v.t, v.s, f0, f0 + n); }
    set(c) { Object.assign(this.v, c); if (this.track) this.fit(); this.controls(); if (['ch', 'speed', 'keep', 'back'].some(k => k in c)) { if (this.playing) this.play(this.now()); } this.last = 'view' in c || 'ch' in c ? null : this.last; if (!['speed', 'keep', 'back', 'repeat'].some(k => k in c)) this.draw(); if ('ch' in c) this.drawWhole(); if (together() && !('ch' in c)) { const o = other(this); if (o.track && ['detail', 'speed', 'keep', 'back', 'repeat'].some(k => k in c)) { Object.assign(o.v, c); o.controls(); if ('detail' in c) o.draw(); } } remember(); }
    controls() {
      const v = this.v, rows = v.view === 'rows'; this.box.dataset.view = v.view; this.changed.hidden = v.ch === 'b' && v.speed === 1 && !v.back && !v.repeat && (rows || this.fitted && v.level === null && v.range === 72 && v.detail === 1); this.chBox.hidden = !this.track?.stereo; this.ch.value = v.ch; this.top.value = this.fitted ? 'fit' : !v.f0 && TOPS.some(([f]) => f === v.f1) ? v.f1 : ''; this.detail.value = v.detail; this.range.value = v.range; if (!SPEEDS.some(([x]) => x === v.speed) && ![...this.speed.options].some(o => +o.value === v.speed)) this.speed.append(make('option', { value: v.speed, textContent: v.speed })); this.speed.value = v.speed; this.keepBox.hidden = v.speed === 1; this.auto.checked = v.level === null;
      for (const b of this.kinds) b.setAttribute('aria-pressed', b.dataset.k === v.view); this.topBox.hidden = this.levelBox.hidden = this.rangeBox.hidden = this.detailBox.hidden = this.waveBox.hidden = this.times.hidden = this.key.hidden = rows; this.rowsBox.hidden = !rows; this.read.value = v.read; this.slider.value = v.w;
      this.selBox.hidden = v.from === null; if (v.from !== null) { const r = v.to - v.from, fine = r < .1 ? 5 : r < 10 ? 3 : 2; for (const i of this.selBox.querySelectorAll('input')) i.value = clock(v[i.dataset.k], fine); this.span.textContent = r < 1 ? `${+(r * 1000).toFixed(2)} ms${r < .1 ? `, one turn of ${+(1 / r).toFixed(1)} Hz` : ''}` : r < 60 ? `${r.toFixed(2)} s` : clock(r); }
      for (const i of this.box.querySelectorAll('.s-tools:not(.s-chosen) [data-k]')) if (i.tagName !== 'INPUT') continue; else if (i.type === 'checkbox') i.checked = v[i.dataset.k]; else i.value = v[i.dataset.k];
    }
    select(from, to, echo = true) {   // a stretch of the sound, or null for none
      if (!this.track) return; const v = this.v, L = this.track.long; if (from === null || to === null) from = to = null; else { [from, to] = [clamp(Math.min(from, to), 0, L), clamp(Math.max(from, to), 0, L)]; if (to - from < 2 / this.track.rate) from = to = null; }
      v.from = from; v.to = to; if (!echo) return; this.controls(); this.mark(); if (together()) { const o = other(this), by = o.v.t - v.t; if (o.track) { o.select(from === null ? null : from + by, from === null ? null : to + by, false); o.controls(); o.mark(); } } remember();
    }
    note(t) { this.stage.querySelector('.g-note')?.remove(); if (t) { const p = make('p', { className: 'g-note', textContent: t }); p.setAttribute('role', 'status'); this.stage.append(p); } }
    mark() { const v = this.v, L = this.track?.long; if (!L) return; this.bands.forEach((b, i) => { const [t, s] = i < 2 ? [v.t, v.s] : [0, L], a = clamp((v.from - t) / s, 0, 1), z = clamp((v.to - t) / s, 0, 1); b.hidden = v.from === null || i < 2 && (v.to < t || v.from > t + s) || v.view === 'rows' && i < 2; Object.assign(b.style, { left: a * 100 + '%', width: (z - a) * 100 + '%' }); }); Object.assign(this.box_.style, { left: clamp(v.t / L, 0, 1) * 100 + '%', width: Math.max(.3, clamp(v.s / L, 0, 1) * 100) + '%' }); this.strip.setAttribute('aria-valuemax', Math.round(L)); this.strip.setAttribute('aria-valuenow', Math.round(v.t)); this.strip.setAttribute('aria-valuetext', `${clock(v.t)} to ${clock(v.t + v.s)}`); }

    // drawing
    draw() {
      if (!this.track || !this.stage.clientWidth) return; this.mark(); this.stage.classList.toggle('rows', this.v.view === 'rows');
      if (this.v.view === 'spec') { this.stretch(); this.axes(); } this.tick();
      clearTimeout(this.wait); this.wait = setTimeout(() => this.work(), this.last ? 60 : 0);
    }
    async work() {
      const mine = ++this.job, stale = () => mine !== this.job, k = this.track, v = { ...this.v }, W = this.W, H = this.H; let slow;
      try {
        const s0 = Math.floor(v.t * k.rate) - 16384, s1 = Math.ceil((v.t + v.s) * k.rate) + 16384;
        if (v.view === 'spec' && k.info.pics && (v.s > LIVE || !k.have(s0, s1))) { if (!await this.fromPictures(k, v, W, H, stale) || stale()) return; }
        if (v.view === 'rows' || v.s <= LIVE || !k.info.pics) {
          slow = setTimeout(() => { if (!stale()) this.note('Fetching the sound…'); }, 400); const pieces = await k.ready(s0, s1); clearTimeout(slow); if (stale()) return; this.note('');
          if (v.view === 'rows') this.rows(pieces, v);
          else {
            const lanes = this.lanes(v).map(c => bins(pieces, c, v.t * k.rate, v.s * k.rate / W, W)); this.lastWave = { lanes, t: v.t, s: v.s, dots: v.s * k.rate / W < 1 ? this.lanes(v).map(c => samples(pieces, c, Math.floor(v.t * k.rate), new Float32Array(Math.ceil(v.s * k.rate) + 2))) : null }; this.drawWave();
            const db = await measure(pieces, k.rate, v.ch, v.t, v.s, v.f0, v.f1, W, H, v.detail, stale); if (db && !stale()) this.show(db, v, W, H);
          }
        } else this.note('');
      } catch (e) { clearTimeout(slow); if (stale()) return; console.error(e); this.note("This part of the sound didn't load. Move the view to try again."); }
    }
    lanes(v) { return v.ch === 'b' && this.track.stereo ? ['l', 'r'] : [v.ch]; }
    async fromPictures(k, v, W, H, stale) {
      const tp = v.s / W, sides = k.info.pics.m ? ['m'] : v.ch === 'b' ? ['l', 'r'] : [v.ch], most = k.info.pics[sides[0]][1].length - 1, l = clamp(Math.floor(Math.log(tp * 1.3 / STEP) / Math.log(4)), 0, most), sec = STEP * 4 ** l, a = Math.max(0, Math.floor(v.t / sec / WIDE)), b = Math.floor((v.t + v.s) / sec / WIDE);
      const got = await Promise.all(sides.map(s => Promise.all(Array.from({ length: b - a + 1 }, (_, i) => k.picture(s, l, a + i))))); if (stale()) return false;
      const db = new Float32Array(W * H).fill(-200), rows = new Int32Array(H + 1); for (let y = 0; y <= H; y++) rows[y] = HIGH - 1 - Math.floor(rowOf(Math.max(0, v.f1 - y * (v.f1 - v.f0) / H - .01)));
      const lanes = sides.map(() => ({ lo: new Float32Array(W).fill(NaN), hi: new Float32Array(W).fill(NaN) }));
      for (let x = 0; x < W; x++) { const c0 = Math.floor((v.t + x * tp) / sec), c1 = Math.max(c0 + 1, Math.floor((v.t + (x + 1) * tp) / sec));
        for (let c = Math.max(0, c0); c < c1; c++) if (c * sec < k.long) got.forEach((g, i) => { const p = g[Math.floor(c / WIDE) - a], q = c % WIDE, L = lanes[i]; if (!p) return; const lo = p.env[q * 2] / 127, hi = p.env[q * 2 + 1] / 127; if (!(L.lo[x] <= lo)) L.lo[x] = lo; if (!(L.hi[x] >= hi)) L.hi[x] = hi;
          if (p.grey) for (let y = 0; y < H; y++) for (let r = Math.max(0, rows[y]), e = Math.min(HIGH, Math.max(rows[y] + 1, rows[y + 1])); r < e; r++) { const d = p.grey[r * WIDE + q]; if (d) { const u = d * FLOOR / 255 - FLOOR; if (u > db[y * W + x]) db[y * W + x] = u; } } }); }
      const loud = x => lanes.some(l => l.hi[x] - l.lo[x] > .01), least = Math.round(W / 220);   // a sound of seconds within hours of silence: drawn wide enough to be seen
      for (let x = 0; x < W; x++) if (loud(x)) { let e = x; while (e < W && loud(e)) e++; const to = Math.min(W, x + least); for (let q = e; q < to && !loud(q); q++) { for (const l of lanes) { l.lo[q] = l.lo[e - 1]; l.hi[q] = l.hi[e - 1]; } for (let y = 0; y < H; y++) db[y * W + q] = Math.max(db[y * W + q], db[y * W + e - 1]); } x = Math.max(e, to); }
      this.lastWave = { lanes, t: v.t, s: v.s }; this.drawWave(); this.show(db, v, W, H); return true;
    }
    show(db, v, W, H) {
      this.last = { db, W, H, t: v.t, s: v.s, f0: v.f0, f1: v.f1 }; const some = []; for (let i = 0; i < db.length; i += 7) if (db[i] > -FLOOR) some.push(db[i]); some.sort((a, b) => a - b); this.peak = some.length ? clamp(some[Math.floor(some.length * .998)] + 2, -110, 0) : -20; this.quiet = !some.length;
      this.paint(); if (this.fitted && !this.need && !this.quiet) this.height(db, W, H, v.f1);
    }
    height(db, W, H, f1) {   // once for each sound: a lower top where the upper part of the picture would be empty
      const seen = this.peak - .6 * this.v.range, full = new Uint8Array(W), rows = new Uint32Array(H); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (db[y * W + x] > seen) { rows[y]++; full[x] = 1; }
      const few = Math.max(2, full.reduce((a, b) => a + b, 0) / 100), y = rows.findIndex(n => n >= few), high = y < 0 ? f1 : f1 * (1 - y / H) * 1.15, need = this.need = Math.min(8000, TOPS.find(([f]) => f >= high)?.[0] ?? 8000);
      const o = other(this), pair = together() && o.fitted ? [this, o] : [this], top = Math.max(...pair.map(s => s.need || 0)); for (const s of pair) if (s.track && s.need && s.v.f1 !== top) { s.v.f0 = 0; s.v.f1 = top; s.controls(); s.draw(); }
    }
    paint() {   // levels to colours
      const L = this.last; if (!L?.db) return; const { range } = this.v, top = this.v.level ?? this.peak, im = new ImageData(L.W, L.H), out = new Uint32Array(im.data.buffer); if (this.v.level === null) this.level.value = -110 - top; else this.level.value = -110 - this.v.level; this.key.firstChild.textContent = `Colors: ${Math.round(top - range)} dB`.replace('-', '−'); this.key.lastChild.textContent = `${Math.round(top)} dB (0 dB is the loudest possible)`.replace('-', '−');
      for (let i = 0; i < out.length; i++) out[i] = COLOURS[clamp((L.db[i] - top) * 255 / range + 255, 0, 255) | 0];
      L.canvas ??= make('canvas', { width: L.W, height: L.H }); L.canvas.getContext('2d').putImageData(im, 0, 0); this.stretch(); if (this.quiet) this.note('This stretch is silent.'); else if (this.stage.querySelector('.g-note')?.textContent.startsWith('This stretch')) this.note('');
    }
    stretch() {   // the last picture, moved to where it belongs in the present view, until a new one is ready
      const c = this.spec, L = this.last, v = this.v, g = c.getContext('2d'), W = this.W, H = this.H; if (c.width !== W || c.height !== H || v.view !== 'spec') { c.width = W; c.height = H; } Object.assign(c.style, { left: 0, top: 0, width: '100%', height: '100%' }); g.fillStyle = '#000'; g.fillRect(0, 0, W, H); if (!L?.canvas) return;
      const r = v.f1 - v.f0; g.imageSmoothingEnabled = L.s !== v.s || L.f1 - L.f0 !== r; g.drawImage(L.canvas, (L.t - v.t) / v.s * W, (v.f1 - L.f1) / r * H, L.s / v.s * W, (L.f1 - L.f0) / r * H);
    }
    axes() {
      const c = this.over, k = Math.min(devicePixelRatio, 2), w = this.stage.clientWidth, h = this.stage.clientHeight, v = this.v, g = c.getContext('2d'); c.width = w * k; c.height = h * k; g.scale(k, k); g.font = '13px system-ui,sans-serif'; g.textBaseline = 'middle';
      const text = (t, x, y) => { g.lineWidth = 3; g.strokeStyle = '#000c'; g.strokeText(t, x, y); g.fillStyle = '#f3f3f1'; g.fillText(t, x, y); }, step = (range, n, steps) => steps.find(s => range / s <= n) ?? steps.at(-1);
      const fs = step(v.f1 - v.f0, h / 46, [10, 20, 50, 100, 200, 500, 1000, 2000, 4000]); for (let f = Math.ceil(v.f0 / fs) * fs; f <= v.f1; f += fs) { const y = (v.f1 - f) / (v.f1 - v.f0) * h; if (y < 24 || y > h - 8) continue; g.fillStyle = '#fff5'; g.fillRect(0, y, 6, 1); text(f >= 1000 && fs >= 100 ? `${+(f / 1000).toFixed(1)} kHz` : `${f} Hz`, 10, y); }
      const ts = step(v.s, w / 90, [.0005, .001, .002, .005, .01, .02, .05, .1, .2, .5, 1, 2, 5, 10, 15, 30, 60, 120, 300, 600, 900, 1800, 3600, 7200]), fine = ts < 1 ? Math.ceil(-Math.log10(ts)) : 0; 
      const tc = this.times, tg = tc.getContext('2d'), th = tc.clientHeight; tc.width = w * k; tc.height = th * k; tg.scale(k, k); tg.font = g.font; tg.textBaseline = 'middle'; tg.textAlign = 'center'; tg.fillStyle = '#c9c9c4';
      for (let i = Math.ceil(v.t / ts); i * ts <= v.t + v.s; i++) { const x = (i * ts - v.t) / v.s * w; if (x < 24 || x > w - 28) continue; tg.fillRect(x, 0, 1, 5); tg.fillText(clock(i * ts, fine), x, 14); }
      let free = 0; for (const m of [...this.marks ?? []].sort((a, b) => a.t - b.t)) { const x = (m.t - v.t) / v.s * w; if (x < 0 || x > w) continue; g.fillStyle = '#7fd4ff'; g.fillRect(x, 0, 2, 7); const wide = g.measureText(m.name).width; if (x >= free && x + wide + 8 < w - 8) { text(m.name, x + 4, 14); free = x + wide + 16; } }   // the notable places
    }
    drawWave() {
      const c = this.wave, L = this.lastWave, v = this.v, g = c.getContext('2d'), W = this.W, H = Math.round(this.waveBox.clientHeight * Math.min(devicePixelRatio, 1.5)); if (!L || !H) return; c.width = W; c.height = H;
      let top = 0; for (const l of L.lanes) for (let i = 0; i < l.lo.length; i++) if (l.lo[i] === l.lo[i]) top = Math.max(top, -l.lo[i], l.hi[i]); const k = top > .0005 ? 1 / top : 1, h = H / L.lanes.length; g.fillStyle = '#d8d8d4';
      L.lanes.forEach((l, i) => { const mid = h * (i + .5), a = h * .46 * k; g.fillStyle = '#343437'; g.fillRect(0, mid, W, 1); g.fillStyle = '#d8d8d4';
        if (L.dots) { const d = L.dots[i], r = this.track.rate, s0 = Math.floor(v.t * r), px = W / (v.s * r); g.strokeStyle = '#d8d8d4'; g.beginPath(); for (let n = 0; n < d.length; n++) { const x = (s0 + n - v.t * r) * px, y = mid - d[n] * a; n ? g.lineTo(x, y) : g.moveTo(x, y); if (px > 6) g.fillRect(x - 2, y - 2, 4, 4); } g.stroke(); }
        else for (let x = 0; x < l.lo.length; x++) if (l.lo[x] === l.lo[x]) g.fillRect(x, mid - l.hi[x] * a, 1, Math.max(1, (l.hi[x] - l.lo[x]) * a)); });
      this.waveNote.textContent = (L.lanes.length > 1 ? 'Wave, left above right' : v.ch === 'b' ? 'Wave' : `Wave, ${SIDES[v.ch].toLowerCase()}`) + (k > 1.5 ? `, drawn ${k < 10 ? k.toFixed(1) : Math.round(k)} times as high` : top > .97 ? ', reaches full volume' : '');
    }
    async drawWhole() {   // the strip: the outline of the whole soundtrack
      const k = this.track, c = this.whole, W = this.strip.clientWidth, H = this.strip.clientHeight; if (!k || !W) return; const g = c.getContext('2d'); let l, hi;
      try { if (k.info.pics) { const m = k.info.pics.m ? 'm' : this.v.ch === 'r' || this.v.ch === 'd' ? this.v.ch : 'l', n = k.info.pics[m][1].length - 1, all = await Promise.all(k.info.pics[m][1][n].map((_, i) => k.picture(m, n, i))), sec = STEP * 4 ** n; l = new Float32Array(W); hi = new Float32Array(W); for (let i = 0; i * sec < k.long; i++) { const x = Math.floor(i * sec / k.long * W), p = all[Math.floor(i / WIDE)], w = Math.max(1, sec / k.long * W); if (p) for (let q = x; q < x + w && q < W; q++) { l[q] = Math.min(l[q], p.env[i % WIDE * 2] / 127); hi[q] = Math.max(hi[q], p.env[i % WIDE * 2 + 1] / 127); } } } else { const b = bins(await k.ready(0, k.n), this.v.ch, 0, k.n / W, W); l = b.lo; hi = b.hi; } } catch { return; }
      if (k !== this.track) return; c.width = W; c.height = H; const top = Math.max(.001, ...hi.map(v => v || 0), ...l.map(v => -v || 0)); g.fillStyle = '#8a8a87'; for (let x = 0; x < W; x++) g.fillRect(x, H / 2 - hi[x] / top * H * .45, 1, Math.max(1, (hi[x] - l[x]) / top * H * .45));
    }
    rows(pieces, v) {   // peaks or averages laid in rows, like a composite. Row y starts at pixel y × w, which can be a fraction
      const k = this.track, count = Math.floor(v.s * k.rate / v.px), b = bins(pieces, v.ch, v.t * k.rate, v.px, count), p = v.read === 'peak' ? b.hi : b.mean, W = Math.max(2, Math.ceil(v.w)), H = Math.max(1, Math.ceil(count / v.w)); this.pix = p;
      if (Math.max(W, H) > 65535) { this.spec.width = this.spec.height = 1; this.shape = this.last = null; this.found.textContent = 'Too many rows to draw. Raise the samples to a pixel or the pixels in a row.'; return; }   // more than a canvas can have
     
      const some = Array.from(p.filter((x, i) => x === x && !(i % Math.ceil(count / 60000)))).sort((a, b) => a - b), lo = some[Math.floor(some.length * .01)] ?? 0, hi = some[Math.floor(some.length * .99)] ?? 1, im = new ImageData(W, H), out = new Uint32Array(im.data.buffer).fill(0xff000000);
      for (let y = 0; y < H; y++) { const a = Math.round(y * v.w); for (let x = 0; x < W; x++) { const i = a + x; if (i >= count || p[i] !== p[i]) continue; let d = clamp((p[i] - lo) / (hi - lo || 1), 0, 1) * 255 | 0; if (v.invert) d = 255 - d; let q = (x + v.slide) % W; if (q < 0) q += W; if (v.mirror) q = W - 1 - q; out[y * W + q] = 0xff000000 | d * 0x10101; } }
      const c = this.spec; c.width = W; c.height = H; c.getContext('2d').putImageData(im, 0, 0); this.over.width = 1; const w = this.stage.clientWidth, h = this.stage.clientHeight, f = Math.min(w / W, h / H); Object.assign(c.style, { width: W * f + 'px', height: H * f + 'px', left: (w - W * f) / 2 + 'px', top: (h - H * f) / 2 + 'px' }); this.shape = { W, H, f, x: (w - W * f) / 2, y: (h - H * f) / 2, count }; this.last = null;
      this.found.textContent = `${H.toLocaleString('en')} rows of ${(v.w * v.px / k.rate).toFixed(3)} s`; this.tick();
    }
    guess() {   // the row length, up to 600 pixels, at which neighbouring rows are most alike
      const p = this.pix; if (!p) return; const n = Math.min(p.length, 60000), a = p.subarray(0, n).map(v => v === v ? v : 0), all = []; for (let w = 8; w <= Math.min(600, n >> 1); w++) { let sx = 0, sy = 0, xx = 0, yy = 0, xy = 0; const m = n - w; for (let i = 0; i < m; i++) { const x = a[i], y = a[i + w]; sx += x; sy += y; xx += x * x; yy += y * y; xy += x * y; } all.push([(xy - sx * sy / m) / Math.sqrt((xx - sx * sx / m) * (yy - sy * sy / m) || 1), w]); }
      const top = Math.max(...all.map(x => x[0])), best = all.find(x => x[0] >= top - .01); if (!best || !(top > 0)) { this.found.textContent = 'No row length found'; return; }   // the shortest of those that tie: twice the length fits as well
      const [score, w] = best, usual = all.map(x => x[0]).sort((a, b) => a - b)[all.length >> 1]; this.v.w = w; this.set({}); setTimeout(() => { this.found.textContent = `${w} pixels: neighboring rows score ${score.toFixed(2)}, where 1 is identical; the usual score for other lengths is ${usual.toFixed(2)}`; }, 200);
    }

    // the playhead, and playing
    now() {
      const p = this.playing; if (!p) return this.v.head; const u = Math.min(Math.max(0, p.c.currentTime - p.at) * p.track.rate, p.out) * p.speed, at = u < p.first || !p.loop ? p.from + (p.back ? -1 : 1) * Math.min(u, p.first) : p.back ? p.hi - (u - p.first) % p.loop : p.lo + (u - p.first) % p.loop;
      return clamp(at / p.track.rate, 0, p.track.long);
    }
    bounds() { const v = this.v, k = this.track, r = v.from !== null ? [v.from, v.to] : v.repeat ? [v.t, v.t + v.s] : null; return r && [clamp(Math.round(r[0] * k.rate), 0, k.n - 2), clamp(Math.round(r[1] * k.rate), 2, k.n)]; }   // what is played: the selection, or what is on show when repeating
    toggle() { this.playing || this.playId ? this.stop() : this.play(this.v.head); }
    head(t) { this.v.head = clamp(t, 0, this.track.long); this.tick(); remember(); }
    reveal(t) { const v = this.v; if (t < v.t || t > v.t + v.s) this.frame(t - v.s * .1, v.s); }
    tick() {
      if (!this.track) return; const t = this.now(), v = this.v, x = (t - v.t) / v.s; if (this.sliding === undefined) { this.bar.max = this.track.long; this.bar.value = t; } Shared.knob(this.bar); if (document.activeElement !== this.time) this.time.value = clock(t, v.s < 20 ? 2 : v.s < 300 ? 1 : 0);
      this.line.hidden = this.waveLine.hidden = !(x >= 0 && x <= 1); this.line.classList.toggle('dot', v.view === 'rows');
      if (v.view === 'rows') { const s = this.shape; if (!s) { this.line.hidden = true; return; } const i = Math.floor((t - v.t) * this.track.rate / v.px), y = Math.floor(i / v.w); let q = (i - Math.round(y * v.w) + v.slide) % s.W; if (q < 0) q += s.W; if (v.mirror) q = s.W - 1 - q; Object.assign(this.line.style, { left: s.x + (q + .5) * s.f + 'px', top: s.y + (y + .5) * s.f + 'px' }); }
      else { this.line.style.left = this.waveLine.style.left = x * 100 + '%'; this.line.style.top = ''; }
    }
    async play(from, alone = true) {
      if (!this.track) return; this.stop(); if (alone) other(this).stop(); const mine = this.playId = {}, k = this.track, v = this.v, { c, g } = speaker(k.rate), back = v.back, range = this.bounds(), [lo, hi] = range ?? [0, k.n];
      let s = clamp(Math.round(from * k.rate), 0, k.n); if (back ? s > hi || s <= lo + 64 : s < lo || s >= hi - 64) { const edge = Math.round(back ? Math.min(k.long, v.t + v.s) * k.rate : Math.max(0, v.t) * k.rate); s = range ? back ? hi : lo : back ? edge || hi : edge < hi - 64 ? edge : lo; }
      const loop = v.repeat ? hi - lo : 0, first = back ? s - lo : hi - s, two = v.ch === 'b' && k.info.ch > 1, fade = c.createGain(); fade.connect(g); fade.gain.setValueAtTime(0, c.currentTime);
      const p = { c, fade, track: k, from: s, lo, hi, first, loop, back, sides: two ? [0, 1] : [v.ch], speed: v.speed, keep: v.keep, hop: Math.round(k.rate / 50), was: 0, out: 0, at: Infinity, nodes: new Set(), key: `${range} ${v.repeat}`, total: loop ? Infinity : Math.ceil(first / v.speed) };
      this.sign(true); v.head = s / k.rate;
      const failed = e => { console.error(e); if (this.playId === mine) { this.stop(); this.note("The sound didn't load. Press play to try again."); } };
      const slow = setTimeout(() => { if (this.playId === mine) this.note('Fetching the sound…'); }, 500);
      const more = async () => {   // keep about 6 seconds ahead
        while (this.playId === mine && p.out < p.total && (p.at === Infinity || p.at + p.out / k.rate - c.currentTime < 6)) {
          const many = Math.max(1, Math.round((p.out ? .4 : .2) * k.rate / p.hop)) * p.hop, data = await render(p, many); if (this.playId !== mine) return;
          const n = Math.min(many, p.total - p.out), b = c.createBuffer(data.length, n, k.rate); data.forEach((x, q) => b.copyToChannel(x.subarray(0, n), q));
          if (p.at === Infinity) { p.at = c.currentTime + .06; fade.gain.setValueAtTime(0, p.at); fade.gain.linearRampToValueAtTime(1, p.at + .012); }
          let when = p.at + p.out / k.rate; if (when < c.currentTime) { p.at += c.currentTime + .03 - when; when = c.currentTime + .03; }   // the sound came late: wait for it, and leave nothing out
          const node = c.createBufferSource(); node.buffer = b; node.connect(fade); node.start(when); p.nodes.add(node); node.onended = () => p.nodes.delete(node); p.out += n; await rest();
        }
      };
      try { await c.resume(); if (this.playId !== mine) return; await more(); } catch (e) { clearTimeout(slow); return failed(e); } clearTimeout(slow); if (this.playId !== mine) return; if (this.stage.querySelector('.g-note')?.textContent.startsWith('Fetching')) this.note('');
      this.playing = p; let busy = false, seen = p.key, since = 0; const step = () => {
        if (this.playId !== mine) return; const t = this.now(), v = this.v, now = performance.now(), key = `${this.bounds()} ${v.repeat}`;
        if (!busy) { busy = true; more().then(() => { busy = false; }, failed); }
        if (key !== seen) { seen = key; since = now; } if (key !== p.key && !this.held && now - since > 200) return this.play(t, false);   // another selection, or another view to repeat
        if (!p.loop && (c.currentTime - p.at) * k.rate >= p.total) { this.stop(); this.head((back ? p.lo : p.hi) / k.rate); return; }
        if (!this.held && !v.repeat) { if (!back && t > v.t + v.s) this.frame(v.t + v.s, v.s); else if (back && t < v.t) this.frame(v.t - v.s, v.s); } this.tick(); requestAnimationFrame(step);
      }; step();
    }
    stop() { const p = this.playing; if (p) { this.v.head = this.now(); const t = p.c.currentTime; p.fade.gain.cancelScheduledValues(t); p.fade.gain.setTargetAtTime(0, t, .004); for (const n of p.nodes) { n.onended = null; n.stop(t + .03); } } this.playing = this.playId = null; this.sign(false); if (p) { this.tick(); remember(); } }

    // saving: the selection, or what is on show
    async save() {
      const k = this.track, v = this.v; if (!k) { this.saved.textContent = 'The sound is still loading. It can be saved afterward.'; return; } const [a, z] = v.from !== null ? [v.from, v.to] : [Math.max(0, v.t), Math.min(k.long, v.t + v.s)], s0 = Math.round(a * k.rate), n = Math.min(k.n, Math.round(z * k.rate)) - s0, ch = v.ch, file = this.name(a, z) + '.wav'; if (n <= 0) return;
      if (n / k.rate > 1200) { this.saved.textContent = 'At most 20 minutes can be saved at once. Select a shorter stretch.'; return; }
      const sides = v.ch === 'b' && k.info.ch > 1 ? [0, 1] : [v.ch], C = sides.length, parts = [], h = new DataView(new ArrayBuffer(44)), word = (o, t) => [...t].forEach((c, i) => h.setUint8(o + i, c.charCodeAt(0)));
      word(0, 'RIFF'); h.setUint32(4, 36 + n * C * 2, true); word(8, 'WAVEfmt '); h.setUint32(16, 16, true); h.setUint16(20, 1, true); h.setUint16(22, C, true); h.setUint32(24, k.rate, true); h.setUint32(28, k.rate * C * 2, true); h.setUint16(32, C * 2, true); h.setUint16(34, 16, true); word(36, 'data'); h.setUint32(40, n * C * 2, true); parts.push(h.buffer); this.wav.disabled = true;
      try { for (let i = 0, step = k.rate * 10; i < n; i += step) { const m = Math.min(step, n - i), pieces = await k.ready(s0 + i, s0 + i + m), out = new Int16Array(m * C); sides.forEach((c, q) => { const x = samples(pieces, c, s0 + i, new Float32Array(m)); for (let j = 0; j < m; j++) out[j * C + q] = clamp(Math.round(x[j] * 32768), -32768, 32767); }); parts.push(out.buffer); this.saved.textContent = `${Math.round((i + m) / n * 100)}%`; } }
      catch (e) { console.error(e); this.saved.textContent = "The sound didn't load. Nothing was saved."; return; } finally { this.wav.disabled = false; }
      keep(new Blob(parts, { type: 'audio/wav' }), file); this.saved.textContent = `Saved ${(n / k.rate).toFixed(n / k.rate < 10 ? 3 : 1)} s at the usual speed and volume, ${C > 1 ? 'both channels' : ch === 'b' ? 'one channel' : SIDES[ch].toLowerCase()}.`;
    }
    name(a, z) { const v = this.v; return `${this.item.k.replace(/^file\/(.*\/)?/, '').replace(/@.*/, '').replace(/[^\w.-]+/g, '-')}-${a.toFixed(3)}s-to-${z.toFixed(3)}s${v.ch === 'b' ? '' : { l: '-left', r: '-right', d: '-left-minus-right' }[v.ch]}`; }
    picture() {
      if (!this.track) return; const v = this.v, rows = v.view === 'rows', W = this.spec.width, H = this.spec.height, w = this.wave.height, a = Math.round(this.times.height * W / this.times.width), c = make('canvas', { width: W, height: rows ? H : H + a + w }), g = c.getContext('2d'); g.fillRect(0, 0, c.width, c.height); g.drawImage(this.spec, 0, 0); if (!rows) { g.drawImage(this.over, 0, 0, W, H); g.drawImage(this.times, 0, H, W, a); g.drawImage(this.wave, 0, H + a); }
      c.toBlob(b => { keep(b, this.name(Math.max(0, v.t), Math.min(this.track.long, v.t + v.s)) + (rows ? '-rows' : '') + '.png'); this.saved.textContent = `Saved ${c.width} by ${c.height} pixels.`; });
    }

    gestures() {
      const st = this.stage, T = new Map(), part = e => { const b = st.getBoundingClientRect(); return [clamp((e.clientX - b.left) / b.width, 0, 1), clamp((e.clientY - b.top) / b.height, 0, 1), e.clientX - b.left, e.clientY - b.top]; };
      const time = e => { const v = this.v, [x, , px, py] = part(e); if (v.view !== 'rows') return v.t + x * v.s; const s = this.shape; if (!s) return v.t; let q = clamp(Math.floor((px - s.x) / s.f), 0, s.W - 1); const y = clamp(Math.floor((py - s.y) / s.f), 0, s.H - 1); if (v.mirror) q = s.W - 1 - q; q = (q - v.slide) % s.W; if (q < 0) q += s.W; return v.t + Math.min(s.count, Math.round(y * v.w) + q) * v.px / this.track.rate; };
      let moving = null, anchor = 0, begun = 0;
      const near = e => { const v = this.v; if (v.from === null || v.view === 'rows') return null; const w = st.clientWidth, x = part(e)[0] * w, reach = e.pointerType === 'mouse' ? 6 : 22, [a, z] = [v.from, v.to].map(t => Math.abs((t - v.t) / v.s * w - x)); return Math.min(a, z) > reach ? null : a < z ? 'from' : 'to'; };
      const down = e => { if (!this.track || e.button) return; e.currentTarget.setPointerCapture(e.pointerId); T.set(e.pointerId, [e.clientX, e.clientY]); if (T.size === 2) { moving = 'pinch'; this.held = false; } else { moving = e.shiftKey ? 'pan' : 'head'; begun = e.clientX; const by = near(e); anchor = by ? this.v[by === 'from' ? 'to' : 'from'] : time(e); if (by && !e.shiftKey) moving = 'edge'; } };   // a press plays from there, a drag selects. A finger may only be scrolling the page, so nothing happens before it moves sideways or lifts
      const move = e => {
        if (!this.track) return; const p = T.get(e.pointerId);
        if (e.currentTarget === st && e.pointerType === 'mouse') { const v = this.v, [, y] = part(e), t = time(e); let words = clock(clamp(t, 0, this.track.long), v.s < 5 ? 4 : v.s < 300 ? 2 : 0); if (v.view === 'spec') { const f = v.f1 - y * (v.f1 - v.f0), L = this.last, [x] = part(e); words += `, ${Math.round(f).toLocaleString('en')} Hz`; if (L?.db) { const d = L.db[Math.min(L.H - 1, Math.floor(y * L.H)) * L.W + Math.min(L.W - 1, Math.floor(x * L.W))]; if (d > -FLOOR) words += `, ${Math.round(d)} dB`; } } this.tip.textContent = words; this.tip.hidden = false; if (!p) st.style.cursor = this.waveBox.style.cursor = near(e) ? 'ew-resize' : ''; }
        if (!p) return; const w = st.clientWidth, v = this.v;
        if (moving === 'pinch' && T.size === 2) { const o = [...T].find(([i]) => i !== e.pointerId)[1], gap = x => Math.max(20, Math.abs(x - o[0])), by = gap(p[0]) / gap(e.clientX), b = st.getBoundingClientRect(), a = clamp(((e.clientX + o[0]) / 2 - b.left) / w, 0, 1), s = clamp(v.s * by, .002, this.track.long); this.frame(v.t + a * (v.s - s) - (e.clientX - p[0]) / 2 / w * s, s); }
        else if (moving === 'pan') this.frame(v.t - (e.clientX - p[0]) / w * v.s, v.s); else if (moving === 'head' || moving === 'edge') { if (!this.held) { if (Math.abs(e.clientX - begun) < 5) return; this.held = true; this.resume = !!this.playing; this.stop(); } if (v.view === 'rows') this.head(time(e)); else this.select(anchor, time(e)); }
        T.set(e.pointerId, [e.clientX, e.clientY]);
      };
      const up = e => {
        if (!T.delete(e.pointerId)) return; const dragged = this.held, v = this.v; this.held = false;
        if ((moving === 'head' || moving === 'edge') && e.type === 'pointerup') {
          if (dragged && v.view !== 'rows') { if (v.from !== null) this.head(v.back ? v.to : v.from); if (this.resume) this.play(v.head); }
          else { const t = time(e); this.stop(); if (v.from !== null && (t < v.from || t > v.to)) this.select(null, null); this.head(t); this.play(t); }
        }
        if (!T.size) moving = null;
      };
      for (const el of [st, this.waveBox]) { el.addEventListener('pointerdown', down); el.addEventListener('pointermove', move); el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up); el.addEventListener('wheel', e => {
        if (!this.track) return; e.preventDefault(); const v = this.v, [x, y] = part(e), sideways = Math.abs(e.deltaX) > Math.abs(e.deltaY) ? e.deltaX : e.shiftKey ? e.deltaY : 0;
        if (sideways) this.frame(v.t + sideways / 800 * v.s, v.s); else if (e.altKey && v.view === 'spec') this.pitch(Math.exp(e.deltaY * .0015), 1 - y); else this.zoom(Math.exp(e.deltaY * (e.ctrlKey ? .01 : .002)), v.view === 'rows' ? 0 : x);
      }, { passive: false }); }
      st.addEventListener('pointerleave', () => { this.tip.hidden = true; });
      const keys = e => {
        if (!this.track || e.ctrlKey || e.metaKey || e.altKey) return; const v = this.v, r = v.f1 - v.f0;
        const does = { ' ': () => this.toggle(), i: () => this.select(this.now(), v.to !== null && v.to > this.now() ? v.to : Math.min(this.track.long, v.t + v.s)), o: () => this.select(v.from !== null && v.from < this.now() ? v.from : Math.max(0, v.t), this.now()), Escape: () => { if (v.from !== null) this.select(null, null); }, ArrowLeft: () => e.shiftKey ? this.head(v.head - v.s / 100) : this.frame(v.t - v.s / 8, v.s), ArrowRight: () => e.shiftKey ? this.head(v.head + v.s / 100) : this.frame(v.t + v.s / 8, v.s), ArrowUp: () => this.frame(v.t, v.s, Math.min(24000 - r, v.f0 + r / 8), Math.min(24000, v.f1 + r / 8)), ArrowDown: () => { const d = Math.min(v.f0, r / 8); this.frame(v.t, v.s, v.f0 - d, v.f1 - d); }, '+': () => this.zoom(.5), '=': () => this.zoom(.5), '-': () => this.zoom(2), 0: () => this.frame(0, 1e9), '[': () => this.pitch(2), ']': () => this.pitch(.5), Home: () => this.frame(0, v.s), End: () => this.frame(this.track.long, v.s) }[e.key.length > 1 ? e.key : e.key.toLowerCase()];
        if (does) { e.preventDefault(); does(); }
      };
      st.addEventListener('keydown', keys); this.strip.addEventListener('keydown', keys);
      const slide = e => { const b = this.strip.getBoundingClientRect(), v = this.v; this.frame(clamp((e.clientX - b.left) / b.width, 0, 1) * this.track.long - v.s / 2, v.s); }; let on = false;
      this.strip.addEventListener('pointerdown', e => { if (!this.track) return; on = true; this.strip.setPointerCapture(e.pointerId); slide(e); }); this.strip.addEventListener('pointermove', e => { if (on) slide(e); }); for (const k of ['pointerup', 'pointercancel']) this.strip.addEventListener(k, () => { on = false; });
    }

    // the address of this side: one-offs/lock&t=0&s=180&ch=l, with only what differs from the usual
    state() { const v = this.v, r = v.view === 'rows', o = { t: +v.t.toFixed(r || v.s < 1 ? 6 : 2), s: +v.s.toFixed(r || v.s < 1 ? 6 : 2), ch: v.ch, f: this.fitted ? '' : `${Math.round(v.f0)}-${Math.round(v.f1)}`, level: v.level, view: v.view, detail: v.detail, contrast: v.range, speed: v.speed, pitch: v.keep ? 'kept' : '', back: +v.back, repeat: +v.repeat, sel: v.from === null ? '' : `${+v.from.toFixed(6)}-${+v.to.toFixed(6)}`, at: +v.head.toFixed(2) }, usual = { t: 0, s: +(this.track?.long ?? 0).toFixed(2), ch: 'b', f: '', level: null, view: 'spec', detail: 1, contrast: 72, speed: 1, pitch: '', back: 0, repeat: 0, sel: '', at: Math.max(0, o.t) }; if (r) Object.assign(o, { px: v.px, w: v.w, read: v.read, slide: v.slide, mirror: +v.mirror, dark: +v.invert }), Object.assign(usual, { read: 'peak', slide: 0, mirror: 0, dark: 0 }); return this.item.k + Object.entries(o).filter(([k, x]) => x !== usual[k] && !(k === 's' && Math.abs(x - usual.s) < .01) && !(k === 'at' && Math.abs(x - usual.at) < .02)).map(([k, x]) => `&${k}=${x}`).join(''); }
    address(text) {
      if (text.includes('|')) { location.hash = '#' + encodeURI(text); return; }   // both sides
      const [key, ...rest] = text.split('&'), o = Object.fromEntries(rest.map(p => p.split('='))), num = (k, a = -1e9, b = 1e9) => o[k] !== undefined && Number.isFinite(+o[k]) ? clamp(+o[k], a, b) : undefined, v = { t: num('t') ?? 0, s: num('s', .002) ?? 1e9, ch: Object.hasOwn(SIDES, o.ch ?? '') ? o.ch : 'b', level: num('level', -110, 0) ?? null, view: o.view === 'rows' ? 'rows' : 'spec', px: num('px', 1, 1e6) ?? 128, w: num('w', 2, 1e5) ?? 256, read: o.read === 'mean' ? 'mean' : 'peak', slide: num('slide') ?? 0, mirror: o.mirror === '1', invert: o.dark === '1', detail: [.25, 1, 4].includes(+o.detail) ? +o.detail : 1, range: [36, 96].includes(+o.contrast) ? +o.contrast : 72, speed: num('speed', .0625, 32) ?? 1, keep: o.pitch === 'kept', back: o.back === '1', repeat: o.repeat === '1' };
      const f = o.f?.split('-').map(Number); if (f?.length === 2 && f.every(Number.isFinite)) [v.f0, v.f1] = f; else this.fitted = true; const sel = o.sel?.split('-').map(Number); if (sel?.length === 2 && sel.every(Number.isFinite)) [v.from, v.to] = sel; const at = num('at', 0); if (at !== undefined) v.head = at; return this.open(key, v);
    }
  }

  // ---- both sides
  let mode = 'one', jump = false; const lock = make('input', { type: 'checkbox', checked: true, onchange: () => { if (lock.checked && A.track) A.frame(A.v.t, A.v.s); } }), together = () => mode === 'side' && lock.checked;
  const A = new Side('First sound', 'find'), B = new Side('Second sound', 'find2'), other = s => s === A ? B : A, both = make('label', {}, lock, 'Move both together');
  const swap = make('button', { type: 'button', textContent: 'Swap', onclick: () => { if (!A.track || !B.track) return; const [a, b] = [A.state(), B.state()]; A.address(b); B.address(a); } }), single = make('button', { type: 'button', textContent: 'Close the second sound', onclick: () => setMode('one') });
  const duet = make('button', { type: 'button', textContent: 'Play both', onclick: () => { if (A.playId || B.playId) { A.stop(); B.stop(); return; } if (!A.track || !B.track) return; const by = A.v.head - A.v.t; B.head(lock.checked ? B.v.t + by : B.v.head); A.play(A.v.head); B.play(B.v.head, false); } });
  const pair = make('div', { className: 's-both viewer' }, make('div', { className: 'v-row' }, duet, both, swap, single)), viewer = make('div', { className: 's-viewer' }, pair, make('div', { className: 's-sides' }, A.box, B.box));
  function loudness() { for (const s of [A, B]) { s.loud.value = volume; s.loud.style.setProperty('--at', muted ? '0%' : `${(volume + 40) / 80 * 100}%`); s.loud.title = `Volume: ${volume > 0 ? '+' : volume < 0 ? '−' : ''}${Math.abs(volume)} dB`; s.loud.setAttribute('aria-valuetext', s.loud.title.slice(8)); s.mute.innerHTML = Shared.signs[muted ? 'still' : 'loud']; s.mute.title = 'Sound on or off'; named(s.mute, muted ? 'Sound on' : 'Sound off'); } } loudness();
  function setMode(m, quiet) { mode = m; viewer.dataset.mode = m; pair.hidden = B.box.hidden = m === 'one'; A.compare.hidden = B.compare.hidden = m !== 'one'; if (m === 'one') B.stop(); else if (!B.track && !quiet && A.track) B.address(A.state()); remember(); }
  let wrote = '';
  // The player, the composite maker and the 3D viewer know a video by the same name, such as one-offs/lock. The header leads to the one that is open here. Clips and sounds of the articles are not in them.
  const tools = [['/viewer', '/viewer#'], ['/viewer#composites', '/viewer#composites/'], ['/3d', '/3d#']].map(([plain, to]) => [document.querySelector(`#tools a[href$="${site.U(plain).split("/").pop()}"]`), plain, to]);
  const carry = () => { const k = A.item?.k ?? '', video = k.includes('/') && !/^(clip|file)\//.test(k); for (const [a, plain, to] of tools) a?.setAttribute('href', video ? to + k : plain); };
  function remember() { clearTimeout(remember.t); remember.t = setTimeout(() => { carry(); if (!A.track || mode === 'side' && !B.track) return; const now = '#' + encodeURI([A.state(), ...(mode === 'side' ? [B.state(), lock.checked ? 'together' : 'apart'] : [])].join('|')); if (now !== wrote) { if (jump && wrote) history.pushState(null, '', now); else history.replaceState(history.state, '', now); } wrote = now; jump = false; }, 300); }   // another sound or a notable place can be left with the back button
  async function restore() {
    let text = 'unreadable'; try { text = decodeURIComponent(location.hash.slice(1)); } catch {}
    const [a, b, how] = text.split('|'), heading = a && !a.includes('/');
    if (wrote && location.hash === wrote || A.track && heading) return;   // a link to a heading leaves the open sound as it is
    jump = false; wrote = location.hash; if (A.track) scrollTo(0, 0); lock.checked = false; setMode(b ? 'side' : 'one', true); await Promise.all([A.address(a.includes('/') ? a : root.dataset.first), b && B.address(b)]); lock.checked = how !== 'apart'; remember();
  }
  root.replaceChildren(viewer); root.classList.add('ready'); restore(); addEventListener('hashchange', restore);
  Shared.facts.then(() => { for (const s of [A, B]) { s.list.refresh(); if (s.track) s.about(); } });
  addEventListener('keydown', e => { if (!e.ctrlKey && !e.metaKey && !e.altKey && !e.target.closest('select, textarea, input:not([type=checkbox], [type=range])') && /^[pn]$/i.test(e.key)) (B.box.contains(e.target) ? B : A).step(/n/i.test(e.key) ? 1 : -1); });
  root.viewer = { A, B, Track, bins, samples, take, render, contexts };   // for checks from the console
})();
