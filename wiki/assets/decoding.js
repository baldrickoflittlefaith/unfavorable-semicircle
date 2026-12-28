// "Decoding, step by step" (/wiki/decoding). The page's own text is complete without this file. Here each example becomes one step at a
// time, with a control and a drawing made from the real data: PORT's and CULLET's frame colours, and small files made by
// analysis/decoding-view/make_data.py and make_holdout.py. The address keeps the example, the step and, once it was moved, its control: /wiki/decoding#sound-4=255
'use strict';
(() => {
const conf = document.getElementById('decoding'); if (!conf) return;
const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids.filter(k => k != null)); return e; };
const num = (n, d = 0) => n.toLocaleString('en-GB', { minimumFractionDigits: d, maximumFractionDigits: d }).replace('-', '−');
const INK = '#f3f3f1', DIM = '#a5a5a2', LINE = '#343437', MARK = '#e76624', BLUE = '#338ced';
const once = f => { let v; return () => { if (v === undefined) { v = f(); v?.catch?.(() => { v = undefined; }); } return v; }; };   // a failed fetch is forgotten, so that it can be tried again
const file = (name, kind) => once(() => fetch(conf.dataset[name]).then(r => { if (!r.ok) throw new Error(r.status); return r[kind](); }));
const shorts = s => new Int16Array(Uint8Array.from(atob(s), c => c.charCodeAt(0)).buffer);

// ---- Parts used by several steps

// One value to choose: a slider with buttons for one step down and up, and buttons for values worth seeing.
function slider(stage, { name, min, max, step = 1, value, show = v => num(v), presets = [], of = v => v }, change) {
  const input = el('input', { type: 'range', min, max, step, value }), out = el('output');
  const set = v => { if (v !== '' && Number.isFinite(+v)) input.value = v; run(); }, moved = () => stage.moved?.(input.value), nudge = d => () => { set(+input.value + d * step); moved(); };
  const buttons = presets.map(([v, label]) => { const b = el('button', { type: 'button', textContent: label, onclick: () => { set(v); moved(); } }); b.at = v; return b; });
  const run = () => {
    const v = +input.value, said = show(of(v)); out.value = said; input.setAttribute('aria-valuetext', said);
    for (const b of buttons) b.setAttribute('aria-pressed', Math.abs(b.at - v) < step / 2);
    change(of(v));
  };
  input.oninput = () => { run(); moved(); }; stage.set = set; input.setAttribute('aria-label', name);
  stage.append(el('div', { className: 'dc-control' }, el('div', { className: 'dc-name' }, name + ': ', out),
    el('div', { className: 'dc-slide' }, el('button', { type: 'button', textContent: '−', onclick: nudge(-1), ariaLabel: 'Less' }), input, el('button', { type: 'button', textContent: '+', onclick: nudge(1), ariaLabel: 'More' })),
    buttons.length ? el('div', { className: 'dc-presets' }, ...buttons) : null));
  return { run, set, get value() { return of(+input.value); } };
}
// One of a few choices.
function choice(stage, name, options, first, change) {
  const buttons = options.map(([v, label]) => el('button', { type: 'button', textContent: label, onclick: () => { pick(v); stage.moved?.(v); } }));
  const pick = v => { now = v; options.forEach(([o], i) => buttons[i].setAttribute('aria-pressed', o === v)); change(v); };
  let now = first; stage.set = v => { if (options.some(([o]) => o === v)) pick(v); };
  const group = el('div', { className: 'dc-presets' }, ...buttons); group.setAttribute('role', 'group'); group.setAttribute('aria-label', name);
  stage.append(el('div', { className: 'dc-control' }, el('div', { className: 'dc-name', textContent: name + ':' }), group));
  return { run: () => pick(now), set: pick };
}
// A drawing that fills the column and is drawn again when its width changes. draw(c, width, height)
const watch = new ResizeObserver(all => { for (const { target: t } of all) if (t.clientWidth && t.clientWidth !== t.was) t.paint(); });
function drawing(stage, tall, label, draw) {
  const cv = el('canvas', { className: 'dc-draw' }); cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', label); stage.append(cv);
  cv.paint = () => {
    const w = cv.was = cv.clientWidth; if (!w) return;
    const h = typeof tall === 'function' ? tall(w) : tall, k = Math.min(devicePixelRatio || 1, 2);
    cv.width = w * k; cv.height = h * k; cv.style.height = h + 'px';
    const c = cv.getContext('2d'); c.scale(k, k); c.font = '14px system-ui, sans-serif'; c.textBaseline = 'middle'; draw(c, w, h);
  };
  watch.observe(cv); return cv.paint;
}
// The picture as a file, one pixel for each value, without the black margin.
const save = (cv, name) => el('button', { type: 'button', className: 'dc-save', textContent: 'Save this picture (PNG)', onclick: () => cv.toBlob(b => { const href = URL.createObjectURL(b); el('a', { href, download: `${name()}.png` }).click(); setTimeout(() => URL.revokeObjectURL(href), 1000); }) });
// A button that plays numbers from −1 to 1 as sound, and stops it.
let playing;
function player(stage, label, values, rate, loud) {
  const b = el('button', { type: 'button', textContent: label, onclick() {
    const mine = playing?.b === b; playing?.end(); if (mine) return;
    const x = new AudioContext(), v = typeof values === 'function' ? values() : values, s = x.createBuffer(1, v.length, rate), g = x.createGain(), q = x.createBufferSource(); s.copyToChannel(v, 0); g.gain.value = loud; q.buffer = s; q.connect(g).connect(x.destination);
    const me = playing = { b, end() { if (playing === me) playing = null; b.textContent = label; x.close(); } }; q.onended = () => { if (playing === me) me.end(); }; q.start(); b.textContent = 'Stop the sound';
  } }); stage.append(b);
}
const say = stage => { const p = el('p', { className: 'dc-say' }); p.setAttribute('aria-live', 'polite'); stage.append(p); return html => { p.innerHTML = html; }; };
// Small cells: a colour, and numbers under it.
function cells(stage, label) {
  const box = el('div', { className: 'dc-cells' }); box.setAttribute('role', 'group'); box.setAttribute('aria-label', label); stage.append(box);
  return list => box.replaceChildren(...list.map(({ colour, lines, mark }) => el('div', { className: mark ? 'dc-mark' : '' }, colour ? el('i', { style: `background:${colour}` }) : null, ...lines.map(t => el('span', { textContent: t })))));
}
// Colours in rows. at(i, out, o) writes pixel i. The picture keeps one scale, so that a shorter row is narrower.
function rows(stage, widest, ratio, label, name) {
  const cv = el('canvas'), box = el('div', { className: 'dc-rows', style: `aspect-ratio:${ratio}` }, cv); cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', label); stage.append(box, save(cv, () => `${name}-${cv.width}-wide`));
  return (n, w, at) => {
    const h = Math.ceil(n / w), im = new ImageData(w, h); for (let i = 0; i < n; i++) { at(i, im.data, i * 4); im.data[i * 4 + 3] = 255; }
    cv.width = w; cv.height = h; cv.style.width = w / widest * 100 + '%'; cv.getContext('2d').putImageData(im, 0, 0);
  };
}
// How alike each value is to the one so many places later: 1 is identical, 0 is unrelated. Slow changes are taken out first (the average of 81 values around each), as in analysis/true-sizes-page/check.py.
function likeness(x, channels, from, to) {
  const n = x.length / channels, out = new Float32Array(to - from + 1);
  for (let c = 0; c < channels; c++) {
    const y = new Float32Array(n), sum = new Float64Array(n + 1), at = i => x[Math.max(0, Math.min(n - 1, i)) * channels + c]; let mean = 0, all = 0;
    for (let i = 0; i < n; i++) sum[i + 1] = sum[i] + at(i);
    const upTo = i => i < 0 ? i * at(0) : i > n ? sum[n] + (i - n) * at(n - 1) : sum[i];
    for (let i = 0; i < n; i++) mean += y[i] = at(i) - (upTo(i + 41) - upTo(i - 40)) / 81;
    mean /= n; for (let i = 0; i < n; i++) all += (y[i] -= mean) * y[i];
    for (let d = from; d <= to; d++) { let s = 0; for (let i = 0, e = n - d; i < e; i++) s += y[i] * y[i + d]; out[d - from] += s / all * n / (n - d) / channels; }
  }
  return out;
}
// A line of scores, one for each row length, with the chosen one marked.
function chart(stage, title, scores, from, top, now, digits = 2, name = v => v) {
  return drawing(stage, 150, title, (c, w, h) => {
    const L = 40, R = w - 12, T = 34, B = h - 24, n = scores.length, X = i => L + i / (n - 1) * (R - L), Y = v => B - Math.max(0, v) / top * (B - T);
    c.fillStyle = DIM; c.fillText(title, 0, 10); c.textAlign = 'right'; c.fillText(num(top, digits > 0 ? 1 : 0), L - 6, T); c.fillText('0', L - 6, B); c.textAlign = 'center';
    c.textAlign = 'left'; c.fillText(name(from), L - 12, h - 9); c.textAlign = 'right'; c.fillText(name(from + n - 1), w, h - 9); c.textAlign = 'center';
    c.strokeStyle = LINE; c.beginPath(); c.moveTo(L, T); c.lineTo(R, T); c.moveTo(L, B); c.lineTo(R, B); c.stroke();
    c.strokeStyle = BLUE; c.lineWidth = 2; c.beginPath(); scores.forEach((v, i) => c.lineTo(X(i), Y(v))); c.stroke();
    const i = now() - from; if (i < 0 || i >= n) return;
    c.strokeStyle = MARK; c.lineWidth = 1; c.beginPath(); c.moveTo(X(i), T); c.lineTo(X(i), B); c.stroke(); c.fillStyle = MARK; c.beginPath(); c.arc(X(i), Y(scores[i]), 5, 0, 7); c.fill();
    const x = Math.max(L + 40, Math.min(R - 40, X(i))); c.font = '600 14px system-ui, sans-serif'; if (x > 90 && x < w - 50) c.fillText(name(from + i), x, h - 9);
  });
}
const views = {};

// ---- 1. PORT: frames to a picture
const port = file('port', 'arrayBuffer'), frames = once(async () => new Uint8Array(await port()));
const SHOWN = 99803, clock = f => { const s = f / 30; return `${Math.floor(s / 60)}:${(s % 60).toFixed(2).padStart(5, '0')}`; };
const rgb = (a, i) => `rgb(${a[i * 3]} ${a[i * 3 + 1]} ${a[i * 3 + 2]})`, three = (a, i) => [a[i * 3], a[i * 3 + 1], a[i * 3 + 2]].map(String);
const paint = a => (i, out, o) => { out[o] = a[i * 3]; out[o + 1] = a[i * 3 + 1]; out[o + 2] = a[i * 3 + 2]; };
// Which frames would be repeats if the picture ran at `speed` pixels a second, and how many of those are not (they change colour by more than 1 level).
const repeats = speed => {
  const a = frames.now, n = a.length / 3, change = repeats.change ??= Uint8Array.from({ length: n }, (_, i) => i && Math.max(...[0, 1, 2].map(c => Math.abs(a[i * 3 + c] - a[i * 3 + c - 3]))) > 1);
  let best;
  for (let p = 0; p < 60; p++) {
    let due = 0, wrong = 0; const at = i => Math.floor(i * speed / 30 + p / 60 + 1e-9);
    for (let i = 1, was = at(0); i < n; i++) { const s = at(i); if (s === was) { due++; wrong += change[i]; } was = s; }
    if (!best || wrong < best.wrong) best = { due, wrong, at };
  }
  const every = repeats.every ??= change.reduce((s, v) => s + v, 0) / n;
  return { ...best, luck: best.due * every, is: i => i > 0 && best.at(i) === best.at(i - 1) };
};
const kept = once(() => { const a = frames.now, r = repeats(25), out = []; for (let i = 0; i < a.length / 3; i++) if (!r.is(i)) out.push(a[i * 3], a[i * 3 + 1], a[i * 3 + 2]); return Uint8Array.from(out); });
const ready = f => async stage => { frames.now = await frames(); return f(stage, frames.now); };

views['frames-1'] = ready((stage, a) => {
  const strip = () => list(Array.from({ length: 12 }, (_, k) => ({ colour: rgb(a, s.value + k), lines: [num(s.value + k + 1), ...three(a, s.value + k)] })));
  const s = slider(stage, { name: 'First frame shown', min: 0, max: a.length / 3 - 12, value: SHOWN, show: v => `${num(v + 1)}, at ${clock(v)}`, presets: [[0, 'The first'], [SHOWN, '99,804, used in step 3']] }, () => { strip(); tell(`The first frame shown is number ${num(s.value + 1)} of ${num(a.length / 3)}. Its color is red ${a[s.value * 3]}, green ${a[s.value * 3 + 1]}, blue ${a[s.value * 3 + 2]}. <a href="/viewer#one-offs/port@f${s.value}">This frame in the video</a>, where the count begins at 0.`); });
  const list = cells(stage, 'Twelve frames in a row'), tell = say(stage); stage.append(el('p', { className: 'dc-key', textContent: 'Under each color: the number of the frame, then its red, green and blue, each from 0 to 255.' })); return s.run;
});
function wrapped(stage, x, { min, max, value, presets, words }) {
  const n = x.length / 3, scores = likeness(x, 3, min, max);
  const s = slider(stage, { name: 'Colors in a row', min, max, value, presets }, w => {
    draw(n, w, paint(x)); graph(); const left = n % w;
    tell(`${num(n)} colors at ${w} to a row make ${num(Math.floor(n / w))} full rows${left ? ` and ${num(left)} colors over` : ', with none left over'}. Likeness of a pixel to the one above it: <b>${num(scores[w - min], 2)}</b>. ${words(w)}`);
  });
  const draw = rows(stage, max, String(max / Math.ceil(n / min)), 'PORT laid out in rows', 'port'), tell = say(stage), graph = chart(stage, 'Likeness to the pixel above (0 unrelated, 1 identical)', scores, min, Math.ceil(Math.max(...scores) * 10) / 10, () => s.value);
  return s.run;
}
views['frames-2'] = ready((stage, a) => wrapped(stage, a, { min: 340, max: 430, value: 350, presets: [[350, '350'], [390, '390'], [398, '398, the best here']], words: w => Math.abs(w - 398) < 2 ? 'The picture appears, but it leans: the narrow dark strip that starts at the upper left runs down to the right.' : 'Neighboring rows do not match, so there is no clear picture.' }));
views['frames-3'] = ready((stage, a) => {
  const s = slider(stage, { name: 'Assumed speed, in pixels a second', min: 20, max: 29, value: 28, presets: [[24, '24'], [25, '25, correct'], [26, '26']] }, v => {
    const r = repeats(v); list(Array.from({ length: 12 }, (_, k) => { const i = SHOWN + k, out = r.is(i); return { colour: rgb(a, i), lines: [out ? 'repeat?' : num(i + 1), ...three(a, i)], mark: out }; }));
    tell(`At ${v} pixels a second, ${num(r.due)} of the ${num(a.length / 3)} frames should repeat the one before. <b>${num(r.wrong)}</b> of them have a new color instead. If the same number of frames were picked at random, about ${num(Math.round(r.luck))} would. ${r.wrong ? 'The assumption is wrong: these frames hold pixels of their own.' : `Every one is a true repeat. Without them ${num(a.length / 3 - r.due)} pixels are left.`}`);
  });
  const list = cells(stage, 'Twelve frames, with those that should be repeats marked'), tell = say(stage); stage.append(el('p', { className: 'dc-key', textContent: 'Outlined: the frames that should be repeats at this speed. A true repeat has the same three numbers as the frame before it, with a difference of at most 1, which compression can cause.' })); return s.run;
});
views['frames-4'] = ready(stage => wrapped(stage, kept(), { min: 300, max: 420, value: 398, presets: [[331, '331'], [332, '332, correct'], [333, '333'], [398, '398']], words: w => w === 332 ? 'The dark strip at the left edge now runs straight down, and the last row is full.' : Math.abs(w - 332) < 4 ? 'Each row is shifted against the one above it, so the picture leans.' : 'The picture is scrambled.' }));

// ---- 2. CULLET: colours to a solid object
const FACE = 44084, engine = once(() => new Promise((ok, no) => { if (typeof Cloud !== 'undefined') return ok(); document.head.append(el('script', { src: document.body.dataset.engine, onload: ok, onerror: no })); }));
// The site's 3D viewer (viewer/web/cloud.js) turns, enlarges, and draws points, lines and words. This adds many filled triangles, with a small
// drawing program of its own, so that it needs nothing of the viewer's but the angle, the zoom and what is in view. One viewer serves the four steps.
const solid = once(async () => {
  const [a] = await Promise.all([file('cullet', 'arrayBuffer')().then(b => new Uint8Array(b)), engine()]);
  class Solid extends Cloud {
    show({ parts = [], labels = [], tris = null, count = Infinity, near, noBox = true }) {
      Object.assign(this, { model: parts.map(p => ({ shown: true, size: 1, ...p })), labels: labels.map(l => ({ ...l, tag: el('span', { className: 'tag3d', textContent: l.text }) })), near, fit: true, noBox, dcTris: tris, dcCount: count });
      if (this.gl) this.upload();
    }
    dcReady() {   // once for each drawing surface, and again for each new set of triangles
      const g = this.gl;
      if (this.dcOn !== g) {
        const p = g.createProgram(), add = (type, text) => { const s = g.createShader(type); g.shaderSource(s, text); g.compileShader(s); if (!g.getShaderParameter(s, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(s)); g.attachShader(p, s); };
        add(g.VERTEX_SHADER, `attribute vec3 at, facing; uniform mat3 turn; uniform vec3 mid; uniform float scale, aspect; varying float light;
          void main() { vec3 v = turn * (at - mid) * scale, n = normalize(turn * (facing * 2. - 1.)); if (n.z < 0.) n = -n; float w = 3.4 - v.z;
            gl_Position = vec4(v.x * 3. / max(aspect, 1.), v.y * 3. * min(aspect, 1.), w - .1, w); light = (.12 + .8 * max(0., dot(n, normalize(vec3(-.5, .65, .6))))) * clamp(1. + v.z * .3, .5, 1.3); }`);
        add(g.FRAGMENT_SHADER, 'precision mediump float; varying float light; void main() { gl_FragColor = vec4(vec3(light), 1.); }'); g.linkProgram(p); if (!g.getProgramParameter(p, g.LINK_STATUS)) throw new Error(g.getProgramInfoLog(p));
        Object.assign(this, { dcOn: g, dcProg: p, dcFrom: null, dcHeld: [], dcAt: ['at', 'facing'].map(n => g.getAttribLocation(p, n)), dcU: Object.fromEntries(['turn', 'mid', 'scale', 'aspect'].map(n => [n, g.getUniformLocation(p, n)])) });
      }
      if (this.dcFrom !== this.dcTris) { this.dcHeld.forEach(b => g.deleteBuffer(b)); this.dcFrom = this.dcTris; this.dcHeld = [this.dcTris.at, this.dcTris.facing].map(d => { const b = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, b); g.bufferData(g.ARRAY_BUFFER, d, g.STATIC_DRAW); return b; }); }
    }
    paint() {
      super.paint(); const g = this.gl, cv = this.canvas; if (!g || !this.dcTris || !cv.clientWidth) return;
      const was = g.getParameter(g.CURRENT_PROGRAM); this.dcReady(); const on = this.dcAt.map(i => g.getVertexAttrib(i, g.VERTEX_ATTRIB_ARRAY_ENABLED)), u = this.dcU;
      const [cy, sy, cp, sp] = [Math.cos(this.yaw), Math.sin(this.yaw), Math.cos(this.pitch), Math.sin(this.pitch)]; g.useProgram(this.dcProg);
      g.uniformMatrix3fv(u.turn, false, [cy, sp * sy, -cp * sy, 0, cp, sp, sy, -sp * cy, cp * cy]); g.uniform3fv(u.mid, this.near.mid); g.uniform1f(u.scale, 1.2 * this.zoom / this.near.span); g.uniform1f(u.aspect, cv.width / cv.height);
      this.dcAt.forEach((at, i) => { g.bindBuffer(g.ARRAY_BUFFER, this.dcHeld[i]); g.enableVertexAttribArray(at); g.vertexAttribPointer(at, 3, g.UNSIGNED_BYTE, true, 0, 0); });
      g.enable(g.POLYGON_OFFSET_FILL); g.polygonOffset(1, 1); g.drawArrays(g.TRIANGLES, 0, Math.min(this.dcCount, this.dcTris.at.length / 3)); g.disable(g.POLYGON_OFFSET_FILL);   // a little further back, so that outlines stay in front
      this.dcAt.forEach((at, i) => { if (!on[i]) g.disableVertexAttribArray(at); }); g.useProgram(was);
    }
  }
  const holder = el('div', { className: 'space dc-space' }); return { a, holder, view: new Solid(holder, { embedded: true }) };
});
const place = p => Uint16Array.from(p, v => v * 257), tinted = (n, c) => Uint8Array.from({ length: n * 3 }, (_, i) => c[i % 3]);
// Join the frames from..to in groups of `size`, each a shape with its corners in that order. The way the light falls is worked out from each triangle.
function join(a, from, groups, size) {
  const at = new Uint8Array(groups * (size - 2) * 9), facing = new Uint8Array(at.length); let o = 0;
  for (let g = 0; g < groups; g++) for (let k = 1; k < size - 1; k++, o += 9) {
    const f = from + g * size, P = [f, f + k, f + k + 1].map(i => i * 3); P.forEach((p, j) => { for (let c = 0; c < 3; c++) at[o + j * 3 + c] = a[p + c]; });
    const u = [0, 1, 2].map(c => a[P[1] + c] - a[P[0] + c]), v = [0, 1, 2].map(c => a[P[2] + c] - a[P[0] + c]), n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], l = Math.hypot(...n) || 1;
    for (let j = 0; j < 9; j++) facing[o + j] = 127.5 + 127 * n[j % 3] / l;
  }
  return { at, facing };
}
const around = (a, from, n, room = 1.15) => { const lo = [255, 255, 255], hi = [0, 0, 0]; for (let i = from * 3; i < (from + n) * 3; i++) { const v = a[i]; if (v < lo[i % 3]) lo[i % 3] = v; if (v > hi[i % 3]) hi[i % 3] = v; } return { mid: lo.map((l, c) => (l + hi[c]) / 510), span: Math.max(...lo.map((l, c) => hi[c] - l)) * room / 255 }; };
const outline = (a, from, n) => { const P = []; for (let k = 0; k < n; k++) for (const i of [from + k, from + (k + 1) % n]) P.push(a[i * 3], a[i * 3 + 1], a[i * 3 + 2]); return P; };
const turning = f => async stage => { const s = await solid(), run = f(stage, s, el('div', { className: 'dc-hold' })); return () => { const hold = stage.querySelector('.dc-hold'); if (hold && s.holder.parentNode !== hold) { hold.append(s.holder); s.view.yaw = -.35; s.view.pitch = /-[34]$/.test(stage.dataset.step) ? 1.05 : .42; s.view.zoom = 1; } run(); }; };
const DRAG = 'Drag the drawing to turn it. Two fingers, or the plus and minus keys, enlarge and reduce it.';

views['faces-1'] = turning((stage, { a, view }, hold) => {
  const f = FACE * 6, near = around(a, f, 6, 1.5), lo = near.mid.map(m => Math.round(m * 255) - 6), P = Array.from({ length: 6 }, (_, k) => [...a.slice((f + k) * 3, (f + k) * 3 + 3)]);
  const edges = []; for (let i = 0; i < 8; i++) for (const b of [1, 2, 4]) if (!(i & b)) for (const c of [i, i | b]) edges.push(lo[0] + (c & 1) * 12, lo[1] + (c >> 1 & 1) * 12, lo[2] + (c >> 2 & 1) * 12);
  const s = slider(stage, { name: 'Frames shown', min: 1, max: 6, value: 3 }, n => {
    list(P.map((p, k) => ({ colour: `rgb(${p.join(' ')})`, lines: [num(f + k + 1), ...p.map(String)], mark: k === n - 1 })));
    const seen = new Map(); for (let k = 0; k < n; k++) { const q = P[k].join(); seen.set(q, [...seen.get(q) ?? [], k + 1]); }
    view.show({ near, parts: [{ at: place(edges), tint: tinted(24, [82, 82, 88]), n: 24, lines: true }, { at: place(P.slice(0, n).flat()), tint: Uint8Array.from(P.slice(0, n).flat(), v => Math.min(255, v * 1.35)), n, size: 7 }],
      labels: [...[...seen].map(([q, k]) => ({ at: q.split(',').map(v => v / 255), text: k.join(' and ') })), { at: [lo[0] + 12, lo[1], lo[2]].map(v => v / 255), text: 'red →' }, { at: [lo[0], lo[1] + 12, lo[2]].map(v => v / 255), text: 'green ↑' }, { at: [lo[0], lo[1], lo[2] + 12].map(v => v / 255), text: 'blue' }] });
    const p = P[n - 1], same = P.findIndex((q, k) => k < n - 1 && q.join() === p.join());
    tell(`Frame ${num(f + n)} has red ${p[0]}, green ${p[1]}, blue ${p[2]}. Its point is therefore ${p[0]} across, ${p[1]} up and ${p[2]} deep. ${same >= 0 ? `This is exactly the point of frame ${num(f + same + 1)}.` : ''} <a href="/viewer#one-offs/cullet@f${f + n - 1}">This frame in the video</a>, where the count begins at 0.`);
  });
  const list = cells(stage, 'Six frames'); stage.append(hold); const tell = say(stage);
  stage.append(el('p', { className: 'dc-key', textContent: `The thin box is 12 levels along each side. ${DRAG}` })); return s.run;
});
const closed = size => {   // of the groups that span more than 4 levels, how many end within 2 levels of where they began
  const a = closed.a, n = Math.floor(a.length / 3 / size); let big = 0, back = 0;
  for (let g = 0; g < n; g++) { let wide = 0, gap = 0; for (let c = 0; c < 3; c++) { let lo = 255, hi = 0; for (let k = 0; k < size; k++) { const v = a[(g * size + k) * 3 + c]; if (v < lo) lo = v; if (v > hi) hi = v; } wide = Math.max(wide, hi - lo); gap = Math.max(gap, Math.abs(a[g * size * 3 + c] - a[(g * size + size - 1) * 3 + c])); } if (wide > 4) { big++; back += gap <= 2; } }
  return [back, big];
};
views['faces-2'] = turning((stage, { a, view }, hold) => {
  closed.a = a; const from = Math.floor(FACE / 16) * 96, near = around(a, from, 96, .8), memo = {};
  const s = slider(stage, { name: 'Frames taken as one face', min: 4, max: 8, value: 4, presets: [[4, '4'], [5, '5'], [6, '6, correct'], [7, '7']] }, size => {
    const groups = Math.floor(96 / size), L = []; for (let g = 0; g < groups; g++) L.push(...outline(a, from + g * size, size));
    view.show({ near, tris: join(a, from, groups, size), parts: [{ at: place(L), tint: tinted(L.length / 3, [231, 102, 36]), n: L.length / 3, lines: true }] });
    const [back, big] = memo[size] ??= closed(size);
    tell(`The drawing shows frames ${num(from + 1)} to ${num(from + 96)}, joined in groups of ${size}. In the whole video, <b>${num(back / big * 100, 1)}%</b> of the groups of ${size} end where they began (${num(back)} of ${num(big)}). ${size === 6 ? 'Every outline closes, and neighboring faces fit together.' : 'Many outlines are left open, and filling them gives gaps and false faces.'}`);
  });
  stage.append(hold); const tell = say(stage);
  stage.append(el('p', { className: 'dc-key', textContent: `A level is one step on the scale from 0 to 255. Only groups that span more than 4 levels are counted, because the points of a smaller group are close together in any case. A group ends where it began if its last color is within 2 levels of its first. The shading is added. ${DRAG}` })); return s.run;
});
const whole = once(() => join(solid.a, 0, 86880, 6));
views['faces-3'] = turning((stage, { a, view }, hold) => {
  solid.a = a; const most = 86880, top = Math.log(most), back = n => Math.log(n) / top * 100, exact = [1, 64, 896, 9000, most], of = v => exact.find(n => Math.abs(back(n) - v) < .26) ?? Math.round(Math.exp(v / 100 * top));
  const s = slider(stage, { name: 'Faces drawn', min: 0, max: 100, step: .5, value: back(64), of, presets: [[back(1), '1'], [back(64), '64'], [back(896), '896'], [back(9000), '9,000'], [100, 'All 86,880']] }, n => {
    view.show({ near: around(a, 0, n * 6, .85), tris: whole(), count: n * 12, noBox: false });
    tell(`${num(n)} of ${num(most)} faces, from frame 1 to frame ${num(n * 6)}, which is ${num(n * 6 / 30 / 60, 1)} minutes into the video.`);
  });
  stage.append(hold); const tell = say(stage);
  stage.append(el('p', { className: 'dc-key', textContent: `The drawing is enlarged so that the faces always fill it. The shading is added. ${DRAG}` })); return s.run;
});
views['faces-4'] = turning((stage, { a, view }, hold) => {
  solid.a = a; const near = around(a, 0, a.length / 3, .75), flat = el('div', { hidden: true }), n = a.length / 3;
  const s = choice(stage, 'The colors are read as', [['faces', 'Corners of faces, correct'], ['points', 'Loose points'], ['flat', 'A flat picture']], 'flat', v => {
    flat.hidden = v !== 'flat'; hold.hidden = v === 'flat';
    if (v === 'flat') draw(n, 722, paint(a)); else view.show(v === 'faces' ? { near, tris: whole(), noBox: false } : { near, noBox: false, parts: [points()] });
    tell({ faces: '86,880 faces, from 521,280 of the 521,284 frames. The last four frames begin a face that the video does not finish.', points: 'The same colors as 521,284 separate points. The outline is the same, but the points do not show which of them belong together, or what is in front.', flat: '521,284 is exactly 722 × 722, and the video was long treated as a square picture. Laid out in that way it shows smeared blocks and no subject.' }[v]);
  });
  const points = once(() => ({ at: place(a), tint: a, n, size: .5 }));
  stage.append(hold, flat); const draw = rows(flat, 722, '1', 'CULLET as a flat picture, 722 to a row', 'cullet'), tell = say(stage);
  stage.append(el('p', { className: 'dc-key', textContent: `The shading is added. ${DRAG}` })); return s.run;
});

// ---- 3. LOCK: sound to a picture
const lock = once(async () => { const d = await file('lock', 'json')(); return { ...d, wave: Float32Array.from(shorts(d.wave), v => v / 1e4), peaks: Float32Array.from(shorts(d.peaks), v => v / 1e4) }; });
const heard = f => async stage => f(stage, await lock());
const grey = (v, white = 1) => Math.round(Math.max(0, Math.min(1, v / white)) * 255), shade = g => `rgb(${g} ${g} ${g})`;
// The wave from sample `from`, `n` of them, across the drawing.
function wave(c, d, from, n, X, Y) {
  c.strokeStyle = BLUE; c.lineWidth = 1.5; c.beginPath(); const steps = Math.min(n, 4000), each = n / steps;
  if (each <= 1) for (let i = 0; i < n; i++) c.lineTo(X(i), Y(d[from + i]));
  else for (let k = 0; k < steps; k++) { let lo = 9, hi = -9; for (let i = Math.floor(k * each); i < (k + 1) * each; i++) { const v = d[from + i]; if (v < lo) lo = v; if (v > hi) hi = v; } c.lineTo(X(k * each), Y(lo)); c.lineTo(X(k * each), Y(hi)); }
  c.stroke();
}
function heights(c, w, T, B, lo, hi, marks, digits = 1) { const Y = v => B - (v - lo) / (hi - lo) * (B - T); c.textAlign = 'right'; for (const m of marks) { c.strokeStyle = LINE; c.lineWidth = 1; c.beginPath(); c.moveTo(42, Y(m)); c.lineTo(w, Y(m)); c.stroke(); c.fillStyle = DIM; c.fillText(num(m, digits), 36, Y(m)); } c.textAlign = 'center'; return Y; }
views['sound-1'] = heard((stage, d) => {
  const total = d.wave.length, of = v => Math.round(total * Math.pow(10, -v / 50)); let n = total;
  const s = slider(stage, { name: 'Length shown', min: 0, max: 125, value: 60, of, show: v => `${num(v / d.rate * 1000, v < 4800 ? 1 : 0)} thousandths of a second`, presets: [[0, 'All 0.683 s'], [60, '0.043 s'], [115, '0.003 s']] }, v => {
    n = v; draw(); tell(`${num(n)} samples of LOCK's left channel, from ${num(d.start, 3)} seconds. ${n < 220 ? `The first six are ${Array.from(d.wave.slice(0, 6), v => num(v, 3)).join(', ')}.` : `The highest is ${num(d.wave.slice(0, n).reduce((a, b) => Math.max(a, b)), 2)} and the lowest ${num(d.wave.slice(0, n).reduce((a, b) => Math.min(a, b)), 2)}.`} There are 48,000 in a second.`);
  });
  const draw = drawing(stage, 250, 'The wave of the left channel', (c, w, h) => {
    const Y = heights(c, w, 12, h - 12, -.4, 1.05, [0, .5, 1]), X = i => 46 + i / (n - 1) * (w - 52); wave(c, d.wave, 0, n, X, Y);
    if (n < 220) { c.fillStyle = INK; for (let i = 0; i < n; i++) { c.beginPath(); c.arc(X(i), Y(d.wave[i]), 2.5, 0, 7); c.fill(); } }
  });
  const tell = say(stage);
  player(stage, 'Play the 0.683 seconds, at a quarter of their loudness', d.wave, d.rate, .25); return s.run;
});
// The highest sample in each group of `step`, along the row of wave that the page holds
const tops = (d, step) => { const v = [], at = []; for (let i = 0; (i + 1) * step <= d.wave.length; i++) { let k = i * step; for (let j = k; j < (i + 1) * step; j++) if (d.wave[j] > d.wave[k]) k = j; v.push(d.wave[k]); at.push(k); } return { v, at }; };
const strip = (c, x, y, w, h, values, tone) => values.forEach((v, i) => { c.fillStyle = shade(tone(v)); c.fillRect(x + i / values.length * w, y, w / values.length + .6, h); });
views['sound-2'] = heard((stage, d) => {
  const right = tops(d, 128).v; let t = tops(d, 128), step = 128;
  const s = slider(stage, { name: 'Samples in a group', min: 90, max: 160, value: 120, presets: [[100, '100'], [120, '120'], [128, '128, correct'], [150, '150']] }, v => {
    step = v; t = tops(d, v); draw(); const edge = t.at.filter((k, i) => k - i * step < 3 || (i + 1) * step - k < 4).length;
    tell(`The first groups give ${t.v.slice(0, 8).map(v => num(v, 2)).join(', ')} … In <b>${num(edge)}</b> of ${num(t.v.length)} groups the highest sample lies at the very edge, which means that the spike was cut in two or is missing. ${v === 128 ? 'Every group holds one whole spike.' : 'The values from those groups are not heights of spikes.'}`);
  });
  const draw = drawing(stage, 340, 'The wave cut into groups, with the highest sample of each marked, and the values as grays', (c, w, h) => {
    const many = w > 560 ? 12 : 7, n = many * 128, B = h - 118, Y = heights(c, w, 12, B, -.4, 1.05, [0, .5, 1]), X = i => 46 + i / n * (w - 52); wave(c, d.wave, 0, n, X, Y);
    for (let i = 0; i * step < n; i++) { c.strokeStyle = '#66666b'; c.lineWidth = 1; c.beginPath(); c.moveTo(X(i * step), 12); c.lineTo(X(i * step), B + 4); c.stroke(); if (t.at[i] >= n) break; c.fillStyle = MARK; c.beginPath(); c.arc(X(t.at[i]), Y(t.v[i]), 4.5, 0, 7); c.fill(); if ((i + 1) * step <= n + 1) c.fillText(num(t.v[i], 2), X((i + .5) * step), B + 16); }
    c.textAlign = 'left'; c.fillStyle = DIM; c.fillText(`The values as grays, at ${step} samples to a group`, 0, h - 84); strip(c, 0, h - 74, w, 22, t.v, v => grey(v, .9)); c.fillStyle = DIM; c.fillText('The same at the correct 128', 0, h - 38); strip(c, 0, h - 28, w, 22, right, v => grey(v, .9));
  }), tell = say(stage); return s.run;
});
views['sound-3'] = heard((stage, d) => {
  const at = d.row * d.wide; let white = 1;
  const s = slider(stage, { name: 'Height that becomes white', min: .1, max: 3, step: .05, value: 1, show: v => num(v, 2), presets: [[.2, '0.20'], [1, '1.00, as used here'], [3, '3.00']] }, v => {
    white = v; list(Array.from({ length: 12 }, (_, k) => { const p = d.peaks[at + k], g = grey(p, v); return { colour: shade(g), lines: [num(p, 2), String(g)] }; })); draw();
    const over = d.peaks.slice(at - 5 * d.wide, at + 6 * d.wide).filter(p => p >= v).length / (11 * d.wide);
    tell(`Gray = height ÷ ${num(v, 2)} × 255, rounded, and kept between 0 (black) and 255 (white). The first height, ${num(d.peaks[at], 2)}, becomes ${grey(d.peaks[at], v)}. In the rows shown, ${num(over * 100)}% of the pixels are pure white. ${v < .5 ? 'Different heights then look the same, and detail is lost.' : v > 2 ? 'Nearly everything is close to black.' : ''}`);
  });
  const list = cells(stage, 'Twelve heights and their grays'); stage.append(el('p', { className: 'dc-key', textContent: 'Under each gray: the height, then the gray value. Below: a small part of the picture, eleven rows from 56.7 to 64.2 seconds. Step 4 finds their length.' }));
  const draw = drawing(stage, 110, 'Eleven rows of pixels in gray', (c, w) => { for (let r = -5; r <= 5; r++) strip(c, 0, (r + 5) * 10, w, 10.6, Array.from(d.peaks.slice(at + r * d.wide, at + (r + 1) * d.wide)), v => grey(v, white)); }), tell = say(stage); return s.run;
});
views['sound-4'] = heard((stage, d) => {
  const min = 230, max = 290, n = d.peaks.length, scores = likeness(d.peaks, 1, min, max);
  const s = slider(stage, { name: 'Pixels in a row', min, max, value: 235, presets: [[235, '235'], [255, '255'], [256, '256, correct'], [257, '257']] }, w => {
    draw(n, w, (i, out, o) => { out[o] = out[o + 1] = out[o + 2] = grey(d.peaks[i]); }); graph();
    tell(`${num(n)} pixels at ${w} to a row. Likeness of a pixel to the one above it: <b>${num(scores[w - min], 2)}</b>. ${w === 256 ? 'A round picture stands upright. It is cut by the edge, mirrored, and light where it should be dark.' : Math.abs(w - 256) < 4 ? 'Each row is shifted against the one above, so the picture leans.' : 'No picture is visible.'}`);
  });
  const draw = rows(stage, max, String(max / Math.ceil(n / min)), 'The heights of LOCK’s left channel in rows', 'lock'), tell = say(stage), graph = chart(stage, 'Likeness to the pixel above (0 unrelated, 1 identical)', scores, min, Math.ceil(Math.max(...scores) * 10) / 10, () => s.value); return s.run;
});
const icon = (d, slide, mirror, dark) => (i, out, o) => { const y = Math.floor(i / 256), x = i % 256, from = ((mirror ? 255 - x : x) - slide + 512) % 256, g = grey(d.peaks[y * 256 + from]); out[o] = out[o + 1] = out[o + 2] = dark ? 255 - g : g; };
views['sound-5'] = heard((stage, d) => {
  const s = slider(stage, { name: 'Pixels moved from the right edge to the left', min: 0, max: 255, value: 0, presets: [[0, '0'], [55, '55, correct'], [150, '150']] }, v => {
    draw(d.peaks.length, 256, icon(d, v)); tell(`Each row is moved ${v} pixels to the right, and what passes the right edge comes back at the left. ${v > 44 && v < 66 ? 'The round picture is whole.' : 'The edge cuts through the round picture.'}`);
  });
  const draw = rows(stage, 256, '256/264', 'The picture with its rows moved sideways', 'lock-moved'), tell = say(stage); return s.run;
});
views['sound-6'] = heard((stage, d) => {
  const s = choice(stage, 'Turned', [['', 'As it is in the sound'], ['m', 'Mirrored'], ['d', 'Light and dark exchanged'], ['md', 'Both']], '', v => {
    draw(d.peaks.length, 256, icon(d, 55, v.includes('m'), v.includes('d'))); tell({ '': 'The swirl turns the wrong way, and light parts of the icon look dark.', m: 'The swirl turns the right way, but light and dark are still exchanged.', d: 'The light parts are right, but the swirl is still a mirror picture.', md: 'The shapes agree with the icon beside it. The grays only resemble its light and dark, because the spikes are not the colors themselves.' }[v]);
  });
  const pair = el('div', { className: 'dc-pair' }), left = el('div'); pair.append(left, el('figure', {}, el('img', { src: conf.dataset.icon, alt: 'The icon of the game Hearthstone, April 2015' }), el('figcaption', { textContent: 'The icon of Hearthstone, April 2015, from the iPhone version of the game' }))); stage.append(pair);
  const draw = rows(left, 256, '256/264', 'The picture from the sound', 'lock-turned'), tell = say(stage); left.append(el('p', { className: 'dc-key', textContent: 'From the sound of LOCK, 0:00 to 3:00' })); return s.run;
});

// Four averages of 32 samples to each pixel, all of the icon. Only this step fetches them.
const colours = file('colour', 'arrayBuffer');
views['sound-7'] = async stage => {
  const [bytes, picture] = await Promise.all([colours(), new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = conf.dataset.icon; })]);
  const b = new Int8Array(bytes), n = 65536, small = el('canvas', { width: 256, height: 256 }), c = small.getContext('2d', { willReadFrequently: true }); c.imageSmoothingQuality = 'high'; c.drawImage(picture, 0, 0, 256, 256);
  const real = c.getImageData(0, 0, 256, 256).data, A = 70 * 256, Z = 145 * 256, AT = 110 * 256 + 122;   // the clear rows, and the first of six pixels whose numbers are shown
  const read = v => {   // three colours for each pixel, in the order of the sound
    const from = +v || 0, out = new Float32Array(n * 3), at = i => b[Math.min(i, b.length - 1)] / 150;
    for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) out[i * 3 + k] = at(i * 4 + from + 1 + k) - (v === 'plain' ? 0 : at(i * 4 + from)); return out;
  };
  const turn = i => i - i % 256 + 255 - i % 256;
  const alike = (got, k) => { let x = 0, y = 0, xx = 0, yy = 0, xy = 0; const m = Z - A; for (let i = A; i < Z; i++) { const p = got[turn(i) * 3 + k], q = real[i * 4 + k]; x += p; y += q; xx += p * p; yy += q * q; xy += p * q; } return (xy - x * y / m) / Math.sqrt((xx - x * x / m) * (yy - y * y / m)); };
  const s = choice(stage, 'Each pixel is read', [['1', '32 samples late'], ['2', '64 samples late'], ['3', '96 samples late'], ['plain', 'Without subtraction'], ['0', 'As described, correct']], '1', v => {
    const got = read(v), sorted = got.slice(A * 3, Z * 3).sort(), lo = sorted[Math.floor(sorted.length * .01)], hi = sorted[Math.floor(sorted.length * .99)], tone = q => Math.round(Math.max(0, Math.min(1, (q - lo) / (hi - lo))) * 255);
    draw(n, 256, (i, out, o) => { const p = turn(i) * 3; for (let k = 0; k < 3; k++) out[o + k] = tone(got[p + k]); });
    list(Array.from({ length: 6 }, (_, j) => { const p = turn(AT + j * 5), rgb = [0, 1, 2].map(k => tone(got[p * 3 + k])); return { colour: `rgb(${rgb.join(' ')})`, lines: [0, 1, 2, 3].map(k => num(b[p * 4 + (+v || 0) + k] / 150, 2)).concat(rgb.map(String)) }; }));
    const r = [0, 1, 2].map(k => num(alike(got, k), 2));
    tell(`Likeness to the real icon in the clear part, where 1 is identical and 0 unrelated: red <b>${r[0]}</b>, green <b>${r[1]}</b>, blue <b>${r[2]}</b>. ${{ 0: 'All three colors agree. Green is too dark, so gold looks red, because the first number spreads into its neighbors.', 1: 'The four numbers are taken for the wrong things: red is used as the reference, and green is shown as red.', 2: 'The reference is green, and blue is shown as red.', 3: 'The reference is blue, and the see-through number of the next pixel is shown as red.', plain: 'The place is right, but without the reference the colors lose their common level.' }[v]}`);
  });
  const pair = el('div', { className: 'dc-pair' }), left = el('div'); pair.append(left, el('figure', {}, el('img', { src: conf.dataset.icon, alt: 'The icon of the game Hearthstone, April 2015' }), el('figcaption', { textContent: 'The real icon, April 2015' }))); stage.append(pair);
  const draw = rows(left, 256, '1', 'The icon in color, from the sound', 'lock-colour'), tell = say(stage), list = cells(stage, 'Six pixels: four averages, then red, green and blue'); left.append(el('p', { className: 'dc-key', textContent: 'From the sound of LOCK, 0:01 to 2:56' }));
  stage.append(el('p', { className: 'dc-key', textContent: 'Six pixels from the swirl. Under each color: the four averages of the sound, in the order read, then the red, green and blue made from them, from 0 to 255.' })); return s.run;
};

// ---- 4. FEND 12: sound to text. The steps are those of analysis/poem-page/read_one.py
const REACH = 100, sinc = x => x ? Math.sin(Math.PI * x) / (Math.PI * x) : 1, bessel = x => { let s = 1, t = 1; for (let k = 1; k < 30; k++) { t *= (x / 2 / k) ** 2; s += t; } return s; };
const SMEAR = Float64Array.from({ length: 2 * REACH + 1 }, (_, i) => .944 * sinc(.944 * (i - REACH)) * bessel(4 * Math.sqrt(1 - ((i - REACH) / REACH) ** 2)) / bessel(4));
const EVERY = 441, WIDE = 236, PAD = 3;
const poem = once(async () => {
  const d = await file('poem', 'json')(); d.wave = Float32Array.from(shorts(d.wave), v => v / 100);
  // The wave at any instant, in characters from the start, rebuilt from the 200 samples a second that the page holds
  d.at = t => { const x = t * d.per, i = Math.floor(x); let s = 0, all = 0; for (let k = i - 11; k <= i + 12; k++) { const u = x - k, w = sinc(u) * (.5 + .5 * Math.cos(Math.PI * u / 12.5)); s += w * d.wave[Math.max(0, Math.min(d.wave.length - 1, k))]; all += w; } return s / all; };
  d.count = d.rows * d.width; return Object.assign(d, solve(Float64Array.from({ length: d.count + 110 }, (_, i) => d.at(i + d.shift)), d.blank));   // a little more than is shown, because the wave is cut there
});
// One level for each character, moved so that a blank is at 32: before and after the ripples of its neighbours are taken away
function solve(read, blank) {
  const n = read.length, v = read.map(r => r - blank), left = new Float64Array(n + 2 * REACH), x = new Float64Array(left.length); left.set(v, REACH);
  const both = (z, out, sign) => { for (let p = REACH; p < REACH + n; p++) if (z[p]) for (let k = -REACH; k <= REACH; k++) out[p + k] += sign * z[p] * SMEAR[k + REACH]; };
  for (const limit of [60, 40, 25, 15, 8, 6]) for (let round = 0; round < 60; round++) {
    const top = []; for (let p = REACH; p < REACH + n; p++) { const a = Math.abs(left[p]); if (a >= limit && a >= Math.abs(left[p - 1]) && a >= Math.abs(left[p + 1])) top.push(p); }
    if (!top.length) break;
    for (const p of top) { const q = left[p] / SMEAR[REACH]; x[p] += q; for (let k = -REACH; k <= REACH; k++) left[p + k] -= q * SMEAR[k + REACH]; }
  }
  const on = []; for (let p = 0; p < x.length; p++) if (x[p]) on.push(p);
  const back = z => { const g = new Float64Array(z.length); for (const p of on) { let s = 0; for (let k = -REACH; k <= REACH; k++) s += z[p + k] * SMEAR[k + REACH]; g[p] = s; } return g; }, dot = (a, b) => a.reduce((s, q, i) => s + q * b[i], 0);
  let g = back(left), dir = g, size = dot(g, g);
  for (let i = 0; i < 100 && size > 1e-4; i++) { const e = new Float64Array(left.length); both(dir, e, 1); const t = size / (dot(e, e) + 1e-9); for (const p of on) x[p] += t * dir[p]; for (let p = 0; p < left.length; p++) left[p] -= t * e[p]; g = back(left); const old = size; size = dot(g, g); const was = dir; dir = g.map((q, p) => q + size / old * was[p]); }
  return { raw: v.map(q => q + 32), level: Float64Array.from({ length: n }, (_, i) => 32 + x[i + REACH]), clean: Float64Array.from({ length: n }, (_, i) => 32 + x[i + REACH] + left[i + REACH]), marks: end => on.filter(p => p - REACH < end).length };
}
const SCALE = .995, byte = (level, k = SCALE) => 32 + k * (level - 32), letter = b => { b = Math.round(b); return b > 32 && b < 127 ? String.fromCharCode(b) : b > 8 && b < 16 ? '↵' : b === 32 ? ' ' : '�'; };
const layout = once(() => { const d = poem.now, page = new Map(); for (let i = 0, p = PAD; i < d.count; p++) { const l = d.level[i]; if (l !== 32) page.set(p, i); i += l < 150 ? 1 : l < 212 ? 2 : 3; } return page; });
const read = f => async stage => { poem.now = await poem(); return f(stage, poem.now); };
const WORD = 4743;   // the s of "square"

// The wave around a word, on the scale of an 8-bit sound
function scene(c, w, h, d, from, n, B, lo = 0, hi = 140) { const Y = heights(c, w, 12, B, lo, hi, [0, 32, 64, 96, 128], 0), X = t => 50 + (t - from) / n * (w - 62); c.strokeStyle = BLUE; c.lineWidth = 2; c.beginPath(); for (let x = 50; x <= w - 6; x++) c.lineTo(x, Y(Math.max(lo, Math.min(hi, d.at(from + (x - 50) / (w - 62) * n))))); c.stroke(); return [X, Y]; }
views['text-1'] = read((stage, d) => {
  let at = 0; const max = d.count / 100 - 1;
  const s = slider(stage, { name: 'Place in the sound', min: 0, max, step: .05, value: 47, show: v => `${num(v, 2)} to ${num(v + .5, 2)} seconds`, presets: [[.5, 'A blank stretch'], [2.2, 'The letter B'], [47.3, 'The word “square”'], [5.7, 'A symbol']] }, v => {
    at = v; draw(); let top = -1e9, when = 0; for (let t = v * 100; t < v * 100 + 50; t += .25) if (d.at(t) > top) { top = d.at(t); when = t; }
    tell(`Most of the time the wave rests at ${num(d.blank, 1)}. Silence would be 128. The highest point in this half second is ${num(top, 1)}, at ${num(when / 100, 2)} s.`);
  });
  const draw = drawing(stage, 280, 'Half a second of the wave of FEND 12', (c, w, h) => { const [, Y] = scene(c, w, h, d, at * 100, 50, h - 30, 0, 230); c.fillStyle = DIM; c.textAlign = 'right'; c.fillText('silence', w - 6, Y(128) - 11); c.textAlign = 'left'; c.fillText(num(at, 2) + ' s', 50, h - 12); c.textAlign = 'right'; c.fillText(num(at + .5, 2) + ' s', w - 4, h - 12); }), tell = say(stage);
  const fast = d.wave.slice(0, d.count * d.per).map(v => (v - d.blank) / 128), secs = d.count / 100; player(stage, `Play the first ${num(secs)} seconds 80 times faster`, fast, 100 * d.per * 80, .3);
  stage.append(el('p', { className: 'dc-key', textContent: `At its own speed this part cannot be heard. In ${num(secs / 80, 1)} seconds it is a crackle: each character is one short knock. The level of the blanks is taken off, so that the loudspeaker does not click.` })); return s.run;
});
views['text-2'] = read((stage, d) => {
  let every = 441;
  const s = slider(stage, { name: 'Samples to a character', min: 431, max: 451, value: 440, presets: [[440, '440'], [441, '441, correct'], [442, '442'], [450, '450']] }, v => {
    every = v; draw(); const k = v / EVERY, r = Float64Array.from({ length: Math.floor((d.count + 110) / k) }, (_, i) => d.at((i + d.shift) * k)), n = solve(r, d.blank).marks(d.count / k);
    tell(`The first ${num(d.rows * WIDE / 100)} seconds then hold <b>${num(n)}</b> levels that are not blank. ${v === EVERY ? 'Each instant falls on the middle of a character. The letters are near to “square” but not yet right, which the next step corrects.' : 'Many instants fall between two characters. One character is then counted as several, and the levels belong to none of them.'}`);
  });
  const draw = drawing(stage, 330, 'The wave of the word square, with one level taken for each character', (c, w, h) => {
    const many = w > 560 ? 12 : 9, from = WORD + d.shift - 2, B = h - 84, [X, Y] = scene(c, w, h, d, from, many, B), k = every / EVERY; c.textAlign = 'center';
    for (let j = Math.ceil((from + .3) / k - d.shift); (j + d.shift) * k < from + many - .2; j++) { const t = (j + d.shift) * k, v = d.at(t), b = v - d.blank + 32; c.strokeStyle = '#66666b'; c.lineWidth = 1; c.beginPath(); c.moveTo(X(t), 12); c.lineTo(X(t), B); c.stroke(); c.fillStyle = MARK; c.beginPath(); c.arc(X(t), Y(v), 5, 0, 7); c.fill(); c.font = '14px system-ui, sans-serif'; c.fillStyle = INK; c.fillText(num(b, 0), X(t), B + 20); c.font = '600 20px ui-monospace, monospace'; c.fillStyle = MARK; c.fillText(b > 40 ? letter(b) : '·', X(t), B + 46); }
    c.font = '14px system-ui, sans-serif'; c.fillStyle = DIM; c.textAlign = 'left'; c.fillText(w > 560 ? 'Below each instant: the level, less 2.3 so that a blank is 32, and the character with that number' : 'The level less 2.3, and its character', 0, h - 10, w);
  }), tell = say(stage); return s.run;
});
views['text-3'] = read((stage, d) => {
  let part = 1; const i0 = d.level.findIndex((l, i) => i > 60 && l > 212) - 6, n = 16;
  const s = slider(stage, { name: 'Part of the ripples taken away', min: 0, max: 200, step: 10, value: 0, show: v => v + '%', presets: [[0, 'None'], [100, 'All, correct'], [200, 'Twice as much']] }, v => {
    part = v / 100; draw(); const off = []; for (let i = i0; i < i0 + 60; i++) if (d.level[i] === 32) off.push(Math.abs(d.raw[i] + part * (d.clean[i] - d.raw[i]) - 32)); const most = Math.max(...off);
    tell(`Blanks should be at 32. In the 60 characters from here on, the worst blank is <b>${num(most, 1)}</b> away from it. ${v === 100 ? 'The blanks are nearly flat, and each level now belongs to one character.' : 'One unit is the difference between two neighboring letters, so letters near a high character would be misread.'}`);
  });
  const draw = drawing(stage, 280, 'Levels of sixteen characters around a high one', (c, w, h) => {
    const Y = heights(c, w, 12, h - 30, 0, 235, [32, 128, 224], 0), X = i => 58 + (i - i0) / (n - 1) * (w - 74);
    for (let i = i0; i < i0 + n; i++) { const v = d.raw[i] + part * (d.clean[i] - d.raw[i]); c.strokeStyle = c.fillStyle = d.level[i] === 32 ? BLUE : MARK; c.lineWidth = 3; c.beginPath(); c.moveTo(X(i), Y(32)); c.lineTo(X(i), Y(v)); c.stroke(); c.beginPath(); c.arc(X(i), Y(v), 4.5, 0, 7); c.fill(); c.font = '12px system-ui, sans-serif'; if (w > 560 || !(i & 1)) c.fillText(num(v, 0), X(i), h - 12); }
  }), tell = say(stage); stage.append(el('p', { className: 'dc-key', textContent: `Characters ${num(i0 + 1 + 1)} to ${num(i0 + n + 1)} of the sound, at ${num((i0 + d.shift) / 100, 2)} s. Blue: blanks. Orange: a symbol from outside the simple character table, stored as three high numbers.` })); return s.run;
});
const WANT = 'bcdefghijklmnopqrstuvwxyz1234567890';
views['text-4'] = read((stage, d) => {
  const first = d.path.slice(0, 24).map(([i]) => i), spaces = 'By the swing of the square man'.split(' ').map(q => q.length);
  const row = (name, items) => el('div', { className: 'dc-line' }, el('span', { textContent: name }), el('p', {}, ...items));
  const s = slider(stage, { name: 'Scale', min: .95, max: 1.05, step: .005, value: 1.03, show: v => num(v, 3), presets: [[.97, '0.970'], [.995, '0.995, correct'], [1, '1.000']] }, k => {
    const got = d.alphabet.map(l => letter(byte(l, k))), right = got.filter((g, i) => g === WANT[i]).length; let at = 0;
    lines.replaceChildren(row('Alphabet page, 35 characters', got.map((g, i) => el('b', { textContent: g, className: g === WANT[i] ? 'dc-good' : '' }))), row('First line of the poem page', spaces.map(n => el('span', { className: 'dc-word', textContent: first.slice(at, at += n).map(i => letter(byte(d.level[i], k))).join('') + ' ' }))));
    list(first.slice(12, 24).map(i => ({ lines: [num(d.level[i], 1), num(byte(d.level[i], k), 1), letter(byte(d.level[i], k))] })));
    tell(`Number = 32 + ${num(k, 3)} × (level − 32), rounded. On the alphabet page <b>${right} of 35</b> characters are then the expected ones, b to z, 1 to 9 and 0.`);
  });
  const lines = el('div', { className: 'dc-lines' }); stage.append(lines); const tell = say(stage), list = cells(stage, 'Twelve letters: level, number, character');
  stage.append(el('p', { className: 'dc-key', textContent: 'The letters of “the square man”: first row the level, second row the number after the scale, third row the character with that number.' }));
  stage.append(el('p', { className: 'dc-codes' }, el('b', { textContent: 'Character table (ASCII): ' }), '32 is a space, ', [...'abcdefghijklmnopqrstuvwxyz'].map(c => `${c.charCodeAt(0)} ${c}`).join(', '), '. Capitals are 65 to 90, digits 48 to 57.')); return s.run;
});
// A page laid out in rows: everything small, and its left part in letters
function sheet(stage, d, most) {
  const page = layout(); let w = WIDE, path = new Set();
  const draw = drawing(stage, W => Math.round(W * .62), 'The first rows of the page. Each speck is one character', (c, W, H) => { const x = W / most, y = H / Math.ceil((d.count + PAD) / w); c.fillStyle = '#000'; c.fillRect(0, 0, W, H); c.fillStyle = '#17171a'; c.fillRect(0, 0, w * x, H); for (const p of page.keys()) { c.fillStyle = path.has(p) ? MARK : INK; c.fillRect(p % w * x, Math.floor(p / w) * y, Math.max(2.5, x), Math.max(2.5, y * .8)); } });
  const text = el('pre', { className: 'dc-page', tabIndex: 0 }); text.setAttribute('aria-label', 'The left part of the page in letters'); stage.append(el('p', { className: 'dc-key', textContent: `Above: every character of the first ${d.rows} rows as a speck. Below: the first 48 places of each row in letters. A dot is a blank, � a symbol that cannot be identified, ↵ a line end.` }), text);
  return (width, on = new Set()) => {
    w = width; path = on; draw(); const last = Math.floor((d.count + PAD) / w), bits = [];
    for (let r = 0; r < last; r++) { bits.push(String(r + 1).padStart(3) + ' '); let dots = ''; for (let x = 0; x < 48; x++) { const i = page.get(r * w + x); if (i === undefined) { dots += '·'; continue; } bits.push(el('i', { textContent: dots }), el('b', { textContent: letter(byte(d.level[i])).replace(' ', '·'), className: on.has(r * w + x) ? 'dc-on' : '' })); dots = ''; } bits.push(el('i', { textContent: dots }), '\n'); }
    text.replaceChildren(...bits);
  };
}
views['text-5'] = read((stage, d) => {
  const min = 200, max = 270, page = layout(), below = Array.from({ length: max - min + 1 }, (_, k) => [...page.keys()].filter(p => page.has(p + min + k)).length);
  const s = slider(stage, { name: 'Characters in a row', min, max, value: 225, presets: [[225, '225'], [235, '235'], [236, '236, correct'], [237, '237']] }, w => {
    show(w); graph(); tell(`<b>${below[w - min]}</b> of the ${num(page.size)} characters have another directly below them. (A symbol counts once here, but as two or three levels in step 2.) ${w === WIDE ? 'The letters at the left form one line that runs down the page in steps.' : Math.abs(w - WIDE) < 4 ? 'The letters form a slanting line instead of a column.' : 'The characters are scattered, and no column is visible.'}`);
  });
  const tell = say(stage), graph = chart(stage, 'Characters with another directly below', below, min, Math.ceil(Math.max(...below) / 20) * 20, () => s.value, 0), show = sheet(stage, d, max); return s.run;
});
// The longest chain of characters, each one place down or right of the last. A skipped place is a space.
function follow(page, ways) {
  const best = new Map();
  for (const c of [...page.keys()].sort((a, b) => a - b)) {
    let b = [1, null, 1];
    for (let n = 1; n < 11; n++) for (let down = 0; down <= n; down++) {
      const across = n - down; if (ways === 'down' && across || ways === 'right' && down) continue;
      for (const slip of across && down > across && ways === 'both' ? [0, 1] : [0]) { const p = c - down * WIDE - (slip ? -across : across), q = p < c && best.get(p); if (!q) continue; const s = q[0] + 1 - .45 * (n - 1) - .02 * !down - .25 * slip; if (s > b[0]) b = [s, p, n]; }
    }
    best.set(c, b);
  }
  let c = [...best].reduce((a, b) => b[1][0] > a[1][0] ? b : a)[0]; const path = []; while (c !== null) { path.push([c, best.get(c)[2]]); c = best.get(c)[1]; } return path.reverse();
}
views['text-6'] = read((stage, d) => {
  const page = layout();
  const s = choice(stage, 'The next letter may be', [['both', 'Below or to the right, correct'], ['down', 'Only below'], ['right', 'Only to the right']], 'right', v => {
    const path = follow(page, v); show(WIDE, new Set(path.map(([p]) => p)));
    out.textContent = path.map(([p, n], j) => (j ? ' '.repeat(n - 1) : '') + letter(byte(d.level[page.get(p)]))).join('').replace(/↵+/g, '\n').trim();
    tell(`The longest chain has <b>${path.length}</b> characters. ${{ both: 'It gives the first four lines and the start of the fifth. Letters one step off, such as z for y, are errors of a single copy. The full method, shown in step 7, also measures the exact shape of the ripples and reads more of them correctly.', down: 'It stops where a word turns to the right.', right: 'This is ordinary reading along a row. It finds only the single word “generation”, which happens to lie along a row, and not the text before and after it.' }[v]}`);
  });
  const tell = say(stage), out = el('pre', { className: 'dc-text' }); stage.append(out); const show = sheet(stage, d, WIDE); return s.run;
});
views['text-7'] = read((stage, d) => {
  const total = d.poem.join('').replace(/ /g, '').length;
  const s = choice(stage, 'Read from', [['FEND 12', 'FEND 12'], ['FOND right', 'FOND 0'], ['MAX TEND', 'MAX TEND'], ['average', 'The average of the three'], ['', 'Corrected text']], 'FEND 12', v => {
    if (!v) { out.textContent = d.poem.join('\n'); return tell('The text as corrected by this project. Four letters are supplied from the context: s in “rise”, e in “While”, g in “message” and h in “has”.'); } const t = d.texts[v]; out.replaceChildren(...t.lines.flatMap((l, i) => [...[...l].map((c, k) => t.wrong[i].includes(k) ? el('b', { textContent: c }) : c), '\n']));
    tell(`<b>${t.same}</b> of the ${total} letters and punctuation marks are the same as in the corrected text. The others are marked.`);
  });
  const tell = say(stage), out = el('pre', { className: 'dc-text' }); stage.append(out); return s.run;
});

// ---- 5. HOLDOUT: noises to text. The comparison is that of analysis/holdout-page/read_holdout.py
const noises = file('noises', 'arrayBuffer'), holdout = once(async () => {
  const [d, b] = await Promise.all([file('holdout', 'json')(), noises()]), all = Float32Array.from(new Int8Array(b), v => v * d.unit); let o = 0;
  const parts = d.cuts.map(([from, n]) => ({ from, n, x: all.subarray(o, o += n) })), size = Math.floor(.9 * d.rate);
  d.parts = parts; d.kinds = [...d.kinds].map(c => c.charCodeAt(0) - 48);
  d.cut = (from, n) => { const p = parts.find(q => from >= q.from && from + n <= q.from + q.n); return p.x.subarray(from - p.from, from - p.from + n); };
  // The middle 0.9 seconds of piece k, counted from 0, without its mean and at equal strength
  d.middle = (k, piece = d.piece) => { const x = Float32Array.from(d.cut(Math.round(k * piece + .05 * d.rate), size)), m = x.reduce((a, v) => a + v, 0) / size; let s = 0; for (let i = 0; i < size; i++) s += (x[i] -= m) * x[i]; s = Math.sqrt(s); for (let i = 0; i < size; i++) x[i] /= s; return x; };
  d.whole = k => d.cut(Math.round(k * d.piece), Math.floor(d.piece)); return d;
});
const hear = f => async stage => f(stage, await holdout());
// Likeness of two pieces, the second moved by up to `reach` samples either way. A stretch of 2,000 samples finds the best place; the whole of both gives the figure.
function alike(e, p, reach = 20) {
  const at = (d, a, b) => { let s = 0; for (let i = Math.max(a, -d), z = Math.min(b, p.length - d); i < z; i++) s += e[i] * p[i + d]; return s; };
  let best = -9, where = 0; for (let d = -reach; reach && d <= reach; d++) { const s = at(d, 3000, 5000); if (s > best) { best = s; where = d; } }
  return [at(where, 0, e.length), where];
}
const WORDAT = 733, NEAR = Array.from({ length: 111 }, (_, i) => i < 100 ? i : WORDAT + i - 100);   // the pieces that the page holds: 1 to 100, and 734 to 744
// Equal noises among these pieces, numbered as they appear. No text is used.
const sorted = once(() => ({})), SETTINGS = { ok: [20, 0], still: [0, 0], short: [20, 1] };
function group(d, how) {
  return sorted()[how] ??= (() => {
    const [reach, second] = SETTINGS[how], ex = [], first = [], kinds = []; let low = 1, high = 0;
    for (const k of NEAR) { const p = d.middle(k, second ? d.rate : d.piece), s = ex.map(e => alike(e, p, reach)[0]), best = s.length ? s.indexOf(Math.max(...s)) : -1; if (best >= 0 && s[best] >= .8) { kinds.push(best); low = Math.min(low, s[best]); s.splice(best, 1); high = Math.max(high, ...s); } else { kinds.push(ex.length); first.push(k); ex.push(p); } }
    return { kinds, first, low, high };
  })();
}
// Two waves laid over each other: a few thousandths of a second from the same place in both pieces
function overlay(stage, d, get) {
  return drawing(stage, 170, 'The waves of two pieces, one over the other', (c, w, h) => {
    const [a, b, move, words] = get(), n = 66, from = Math.round(.12 * d.rate), A = d.whole(a), B = d.whole(b), X = i => i / (n - 1) * w, Y = v => 76 - v * 42;
    const line = (x, o, ink, wide) => { c.strokeStyle = ink; c.lineWidth = wide; c.lineJoin = 'round'; c.beginPath(); for (let i = 0; i < n; i++) c.lineTo(X(i), Y(x[from + o + i])); c.stroke(); };
    line(B, 0, MARK, 6); line(A, move, INK, 1.8); c.textAlign = 'left'; c.fillStyle = DIM; c.fillText(words, 0, h - 10, w);
  });
}
function bars(stage, title, get) {
  return drawing(stage, 170, title, (c, w, h) => {
    const { v, best, names } = get(), L = 34, B = h - 26, T = 34, u = (w - L) / v.length, Y = s => B - Math.max(0, s) * (B - T); c.fillStyle = DIM; c.textAlign = 'left'; c.fillText(title, 0, 10, w); c.textAlign = 'right'; c.font = '13px system-ui, sans-serif';
    for (const m of [0, .8, 1]) { c.strokeStyle = LINE; c.beginPath(); c.moveTo(L, Y(m)); c.lineTo(w, Y(m)); c.stroke(); if (m !== .8) c.fillText(m, L - 6, Y(m)); else c.fillText('0.8', L - 6, Y(m) + 3); }
    c.textAlign = 'center'; v.forEach((s, i) => { c.fillStyle = best(i) ? MARK : BLUE; c.fillRect(L + i * u + .5, Y(s), Math.max(1.5, u - 1.5), B - Y(s)); if (names[i]) { c.fillStyle = best(i) ? MARK : DIM; c.fillText(names[i], L + (i + .5) * u, B + 13); } });
  });
}
// Loudness at each pitch, 172 times a second. Bands of 43 Hz.
const pitches = once(() => {
  const d = pitches.d, N = 256, hop = 64, cos = Float32Array.from({ length: N / 2 }, (_, i) => Math.cos(2 * Math.PI * i / N)), sin = Float32Array.from({ length: N / 2 }, (_, i) => Math.sin(2 * Math.PI * i / N)), win = Float32Array.from({ length: N }, (_, i) => .5 - .5 * cosine(i / N)), back = Array.from({ length: N }, (_, i) => { let r = 0; for (let b = 0; b < 8; b++) r |= (i >> b & 1) << 7 - b; return r; });
  return d.parts.slice(0, 2).map(({ from, x }) => {
    const n = Math.floor((x.length - N) / hop), out = new Float32Array(n * 128), re = new Float32Array(N), im = new Float32Array(N);
    for (let f = 0; f < n; f++) {
      for (let i = 0; i < N; i++) { re[back[i]] = x[f * hop + i] * win[i]; im[i] = 0; }
      for (let m = 1; m < N; m *= 2) for (let i = 0; i < N; i += 2 * m) for (let j = 0; j < m; j++) { const c = cos[j * N / 2 / m], s = -sin[j * N / 2 / m], a = i + j, b = a + m, p = re[b] * c - im[b] * s, q = re[b] * s + im[b] * c; re[b] = re[a] - p; im[b] = im[a] - q; re[a] += p; im[a] += q; }
      for (let i = 0; i < 128; i++) out[f * 128 + i] = 10 * Math.log10(re[i] ** 2 + im[i] ** 2 + 1e-4);
    }
    return { from, n, out, frame: s => (s - from - N / 2) / hop };
  });
}), cosine = t => Math.cos(2 * Math.PI * t);
// How much the sound changes at a place, in decibels: the mean of sixteen bands of pitch, 0.05 seconds before against 0.05 after
function change(part, s) {
  const f = Math.round(part.frame(s)); if (f < 11 || f > part.n - 11) return null; let sum = 0;
  for (let b = 0; b < 16; b++) { let v = 0; for (let k = 2; k < 10; k++) for (let i = b * 8; i < b * 8 + 8; i++) v += part.out[(f + k) * 128 + i] - part.out[(f - k) * 128 + i]; sum += Math.abs(v / 64); } return sum / 16;
}
views['noise-1'] = hear((stage, d) => {
  pitches.d = d; const P = pitches(), of = v => v / 1e5, score = L => { const v = []; for (let k = WORDAT; k < WORDAT + 12; k++) { const q = change(P[1], k * L * d.rate); if (q !== null) v.push(q); } return v.reduce((a, b) => a + b, 0) / v.length; };
  const scores = Array.from({ length: 201 }, (_, i) => score(of(99900 + i))); let L = 1;
  const s = slider(stage, { name: 'Length of a piece', min: 99900, max: 100100, value: 100000, of, show: v => `${num(v, 5)} seconds`, presets: [[99980, '0.99980'], [100000, '1.00000'], [100014, '1.00014, correct']] }, v => {
    L = v; draw(); graph(); const off = Math.abs(WORDAT * (v - d.piece / d.rate));
    tell(`At a cut the sound changes by <b>${num(score(v), 1)}</b> decibels on average, counted over the cuts of pieces 734 to 744. ${Math.abs(v - 1.00014) < 5e-6 ? 'Every cut falls on a change.' : `In the first ten seconds the cuts still look right. By the lower drawing the error has added up to ${num(off * 1000)} thousandths of a second.`}`);
  });
  const draw = drawing(stage, 330, 'Pitch and loudness of two stretches of the sound, with the cuts', (c, w) => {
    const strip = (part, first, y, words) => {
      const from = Math.round(part.frame(first * d.rate)), n = Math.min(1720, part.n - from), im = new ImageData(n, 128); c.fillStyle = DIM; c.textAlign = 'left'; c.fillText(words, 0, y + 8, w);
      for (let i = 0; i < n; i++) for (let j = 0; j < 128; j++) { const v = Math.max(0, Math.min(255, (part.out[(from + i) * 128 + j] + 12) * 6)), o = ((127 - j) * n + i) * 4; im.data[o] = im.data[o + 1] = im.data[o + 2] = v; im.data[o + 3] = 255; }
      const small = el('canvas', { width: n, height: 128 }); small.getContext('2d').putImageData(im, 0, 0); c.drawImage(small, 0, y + 20, w, 128);
      c.strokeStyle = MARK; c.lineWidth = 2; for (let k = Math.ceil(first / L); k <= (first + 10) / L; k++) { const x = (k * L - first) / (n * 64 / d.rate) * w; c.beginPath(); c.moveTo(x, y + 20); c.lineTo(x, y + 148); c.stroke(); }
    };
    strip(P[0], .05, 0, 'From 0:00, ten seconds'); strip(P[1], 733, 168, 'From 12:13, ten seconds');
  }), tell = say(stage), graph = chart(stage, 'Average change at the later cuts, in decibels', scores, 99900, Math.ceil(Math.max(...scores)), () => Math.round(L * 1e5), 0, v => num(of(v), 5));
  stage.append(el('p', { className: 'dc-key', textContent: 'Time runs to the right, pitch upward from 0 to 5,500 Hz, and brighter is louder. Orange: the cuts.' }));
  player(stage, 'Play the first ten seconds, at a fifth of their loudness', () => d.cut(0, 10 * d.rate), d.rate, .2); return s.run;
});
views['noise-2'] = hear((stage, d) => {
  const M = NEAR.map(k => d.middle(k)), pieceOf = v => NEAR[v - 1] + 1; let now = 0, v = [], best = 0, move = 0;
  const s = slider(stage, { name: 'Piece', min: 1, max: 111, value: 1, of: pieceOf, presets: [[1, '1'], [19, '19'], [61, '61'], [101, '734']] }, n => {
    now = NEAR.indexOf(n - 1); const got = M.map((m, i) => i === now ? [0, 0] : alike(m, M[now])); v = got.map(q => q[0]); best = v.indexOf(Math.max(...v)); move = got[best][1]; graph(); laid();
    const same = v.map((q, i) => q >= .8 ? NEAR[i] + 1 : 0).filter(Boolean), rest = Math.max(...v.filter(q => q < .8));
    tell(`Piece ${n} has the same noise as ${same.length ? `<b>${same.length}</b> of the other 110 pieces: ${same.slice(0, 12).join(', ')}${same.length > 12 ? ' …' : ''}. The best likeness is ${num(v[best], 2)}, with piece ${NEAR[best] + 1}.` : `<b>none</b> of the other 110 pieces.`} The best of the different ones is ${num(rest, 2)}.`);
  });
  const graph = bars(stage, 'Likeness to pieces 1 to 100 and 734 to 744', () => ({ v, best: i => v[i] >= .8, names: NEAR.map((k, i) => [0, 24, 49, 74].includes(i) ? k + 1 : i === 105 ? '734 …' : '') }));
  const laid = overlay(stage, d, () => [NEAR[now], NEAR[best], move, `White: piece ${NEAR[now] + 1}. Orange: piece ${NEAR[best] + 1}. 6 thousandths of a second`]), tell = say(stage);
  player(stage, 'Play this piece, at a fifth of its loudness', () => d.whole(NEAR[now]), d.rate, .2); player(stage, 'Play the most similar piece', () => d.whole(NEAR[best]), d.rate, .2); return s.run;
});
// Pieces as numbered squares; the first of each noise is outlined
const squares = (stage, label) => { const box = el('div', { className: 'dc-seq' }); box.setAttribute('role', 'group'); box.setAttribute('aria-label', label); stage.append(box); return (kinds, fresh) => box.replaceChildren(...kinds.map((k, i) => el('span', { textContent: k + 1, className: fresh(i) ? 'dc-mark' : '' }))); };
views['noise-3'] = hear((stage, d) => {
  const s = choice(stage, 'The pieces are compared', [['still', 'Without movement'], ['short', 'Cut every 1.00000 s'], ['ok', 'As described, correct']], 'still', v => {
    const g = group(d, v), fresh = i => g.kinds.indexOf(g.kinds[i]) === i, n = new Set(g.kinds.slice(0, 100)).size, word = g.kinds.slice(100).filter(k => k < n).length, same = v === 'ok' && g.kinds.every((k, i) => k === d.kinds[NEAR[i]]); head(g.kinds.slice(0, 100), fresh); tail(g.kinds.slice(100), i => fresh(i + 100));
    tell(`The first 100 pieces seem to hold <b>${n}</b> different noises. Of pieces 734 to 744, ${word} of 11 have a noise that occurs among them. ${v === 'ok' ? `Equal pieces have a likeness of ${num(g.low, 2)} or more, different ones of ${num(g.high, 2)} or less. ${same ? 'The numbers agree with those found beforehand in the whole sound.' : 'The numbers DIFFER from those found beforehand in the whole sound.'}` : v === 'still' ? 'Copies of one noise do not begin at exactly the calculated cut. Some are therefore not recognized and are counted as new, most often far from the first copy.' : 'Each cut comes 1.5 samples earlier in its noise than the one before. After about 13 pieces the difference exceeds the movement allowed, and copies are counted as new.'}`);
  });
  stage.append(el('p', { className: 'dc-key', textContent: 'Pieces 1 to 100. The number is that of the noise; outlined, a noise heard for the first time.' })); const head = squares(stage, 'The noises of pieces 1 to 100'); stage.append(el('p', { className: 'dc-key', textContent: 'Pieces 734 to 744' })); const tail = squares(stage, 'The noises of pieces 734 to 744'), tell = say(stage); return s.run;
});
// Characters: orange where the poem supplied them, plain where the sound did, a dot where the noise has no character yet
function letters(box, kinds, key, given) {
  const out = []; let plain = ''; const flush = () => { if (plain) out.push(plain); plain = ''; };
  kinds.forEach((k, i) => { const c = key.get(k); if (c === undefined) { flush(); out.push(el('i', { textContent: '·' })); } else if (given(i)) { flush(); out.push(el('b', { textContent: c === ' ' ? '␣' : c })); } else plain += c; }); flush(); box.replaceChildren(...out);
}
const lineOf = (stage, name) => { const p = el('p', { className: 'dc-read' }); stage.append(el('div', { className: 'dc-line' }, el('span', { textContent: name })), p); return p; };
views['noise-4'] = hear((stage, d) => {
  const g = group(d, 'ok'), all = d.kinds;
  const s = slider(stage, { name: 'Characters of the known poem used', min: 0, max: 100, value: 0, presets: [[0, 'None'], [10, '10'], [30, '30'], [100, '100, as in the program']] }, n => {
    const key = new Map(), set = new Set(); for (let i = 0; i < n; i++) if (!key.has(g.kinds[i])) { key.set(g.kinds[i], d.opening[i]); set.add(i); }
    letters(top, g.kinds.slice(0, 100), key, i => set.has(i)); letters(later, all.slice(690, 790), key, () => false); const read = all.filter(k => key.has(k)).length;
    tell(`${n} characters of the poem name <b>${key.size}</b> noises. The poem supplies these ${key.size} characters, marked in orange. With them ${num(read)} of the ${num(all.length)} pieces have a character, of which <b>${num(read - key.size)}</b> are read from the sound alone. ${n ? '' : 'Without a text the sound gives the order of the noises, but no character.'}`);
  });
  const top = lineOf(stage, 'Pieces 1 to 100'), later = lineOf(stage, 'Pieces 691 to 790, which hold words that the earlier videos lack'), tell = say(stage);
  stage.append(el('p', { className: 'dc-key', textContent: 'Orange: supplied by the known poem. White: read from the sound. A dot is a noise without a character. The noises of pieces 1 to 100 are compared on this page; those of the later pieces were found beforehand.' })); return s.run;
});
views['noise-5'] = hear((stage, d) => {
  const g = group(d, 'ok').kinds.slice(0, 100), full = d.kinds.map(k => d.letters[k]).join('');
  const s = choice(stage, 'Written under pieces 1 to 100', [['late', 'The poem, one place too late'], ['next', 'The next 100 characters'], ['ok', 'The opening of the poem, correct']], 'late', v => {
    const text = { ok: d.opening, late: ' ' + d.opening.slice(0, 99), next: full.slice(100, 200) }[v], key = new Map(), wrong = new Set(); let tests = 0;
    g.forEach((k, i) => { if (!key.has(k)) key.set(k, text[i]); else { tests++; if (key.get(k) !== text[i]) wrong.add(i); } });
    out.replaceChildren(...[...text].map((c, i) => wrong.has(i) ? el('b', { textContent: c === ' ' ? '␣' : c }) : c)); const twice = key.size - new Set(key.values()).size;
    tell(`${key.size} pieces have a noise for the first time and set the key. The other ${tests} test it: <b>${wrong.size}</b> of them would need another character than the key gives. ${v === 'ok' ? 'No two noises have the same character.' : `${twice} noises would also share a character with another one.`}`);
  });
  const out = lineOf(stage, 'The text used. Orange: contradicted by the sound'), tell = say(stage); return s.run;
});
views['noise-6'] = hear((stage, d) => {
  const M = d.first.map(k => d.middle(k)), key = new Map(); [...d.opening].forEach((c, i) => { const k = d.kinds[i]; if (!key.has(k)) key.set(k, c); }); let v = [], best = 0, move = 0, now = 0;
  const heard = k => { const got = M.map(m => alike(m, d.middle(k))); return { v: got.map(q => q[0]), best: got.reduce((b, q, i) => q[0] > got[b][0] ? i : b, 0), got }; }, memo = {}, at = i => memo[i] ??= heard(WORDAT + i);
  const s = slider(stage, { name: 'Piece', min: 734, max: 744, value: 734 }, n => {
    now = n - 1; const q = at(n - 734); ({ v, best } = q); move = q.got[best][1]; graph(); laid(); const next = Math.max(...v.filter((_, i) => i !== best));
    word.textContent = Array.from({ length: 11 }, (_, i) => i <= n - 734 ? key.get(at(i).best) ?? '?' : '·').join('');
    tell(`Piece ${n} has a likeness of <b>${num(v[best], 2)}</b> to the noise of piece ${d.first[best] + 1}, and of ${num(next, 2)} at most to the other 33. Piece ${d.first[best] + 1} stands under the letter ${key.get(best)} of the opening. Piece ${n} is therefore ${key.get(best)}.`);
  });
  const word = lineOf(stage, 'Read so far'); word.classList.add('dc-big');
  const graph = bars(stage, 'Likeness to each of the 34 noises, with its character', () => ({ v, best: i => i === best, names: d.first.map((_, i) => key.has(i) ? key.get(i) === ' ' ? '␣' : key.get(i) : '?') }));
  const laid = overlay(stage, d, () => [now, d.first[best], move, `White: piece ${now + 1}. Orange: piece ${d.first[best] + 1}, the noise for ${key.get(best)}`]), tell = say(stage);
  stage.append(el('p', { className: 'dc-key', textContent: 'A question mark is a noise that does not occur in pieces 1 to 100, and has no character yet.' }));
  player(stage, 'Play this piece, at a fifth of its loudness', () => d.whole(now), d.rate, .2); player(stage, 'Play the whole word, 11 seconds', () => d.cut(Math.round(WORDAT * d.piece), Math.round(11 * d.piece)), d.rate, .2); return s.run;
});
views['noise-7'] = hear((stage, d) => {
  const all = d.kinds, first = new Set(d.first), key = n => new Map([...d.letters].slice(0, n).map((c, k) => [k, c]));
  const s = choice(stage, 'The 5,495 pieces are shown', [['raw', 'As numbers of noises'], ['100', 'With the first 100 characters'], ['all', 'With the ten phrases too']], 'raw', v => {
    if (v === 'raw') out.textContent = all.map(k => k + 1).join(' '); else letters(out, all, key(v === '100' ? 24 : 34), i => first.has(i));
    out.scrollTop = 0; const n = v === '100' ? 24 : 34, read = all.filter(k => k < n).length;
    tell(v === 'raw' ? `This is all that the sound gives by itself: ${num(all.length)} pieces with ${d.first.length} different noises, in their order. No character of the poem has been used.` : `<b>${num(read)}</b> of the ${num(all.length)} pieces have a character. ${n} of these are supplied by the known poem, one for each noise, and ${num(read - n)} are read from the sound. ${n < 34 ? `The other ${num(all.length - read)} pieces hold the ten noises that do not occur at the start.` : 'No piece is left without a character.'}`);
  });
  const tell = say(stage), out = el('pre', { className: 'dc-page dc-flow', tabIndex: 0 }); out.setAttribute('aria-label', 'The whole text or its noises'); stage.append(out, el('p', { className: 'dc-key', textContent: 'Orange: supplied by the poem. The numbers of the noises were found beforehand in the whole sound, by the program read_holdout.py. The text is not corrected: one character is missing at 18 places, and the text jumps at 4 others.' })); return s.run;
});

// ---- The steps themselves
const shows = {};
for (const box of document.querySelectorAll('.dc')) {
  const steps = [...box.querySelectorAll('.dc-step')], nav = el('div', { className: 'dc-nav' }); nav.setAttribute('role', 'group'); nav.setAttribute('aria-label', 'Steps of this example'); let now = 0;
  const titles = steps.map(s => s.querySelector('h3').textContent), tabs = titles.map((t, i) => { const b = el('button', { type: 'button', onclick: () => go(i, true), title: t }, el('span', { textContent: i + 1 }), el('small', { textContent: t.replace(/^\d+\. /, '') })); b.setAttribute('aria-label', 'Step ' + t); return b; });
  nav.append(...tabs); box.prepend(nav); box.classList.add('dc-live');
  const back = el('button', { type: 'button', textContent: '◀ Previous step', onclick: () => turn(-1) }), next = el('button', { type: 'button', textContent: 'Next step ▶', onclick: () => turn(1) }); box.append(el('div', { className: 'dc-foot' }, back, next));
  // The buttons below a step lead to the heading of the next one, for readers who use the keyboard or hear the page.
  const turn = d => { go(now + d, true, true); const h = steps[now].querySelector('h3'); h.tabIndex = -1; h.focus({ preventScroll: true }); };
  let asked, timer;   // asked: the control's value from the address, until the step is ready
  async function go(i, keep, up, value) {
    asked = value; clearTimeout(timer); playing?.end(); now = i; steps.forEach((s, k) => { s.hidden = k !== i; }); tabs.forEach((t, k) => t.setAttribute('aria-pressed', k === i)); back.disabled = !i; next.disabled = i === steps.length - 1;
    const step = steps[i], stage = step.querySelector('.dc-stage'); if (keep) history.replaceState(null, '', '#' + step.id);
    if (up && box.getBoundingClientRect().top < 0) box.scrollIntoView({ block: 'start' });
    if (!seen) return;
    if (!step.made) {
      const still = [...stage.childNodes]; step.made = (async () => {
        const wait = el('p', { className: 'dc-key', textContent: 'Loading the data …' }), fresh = el('div'); fresh.dataset.step = step.id; stage.prepend(wait);
        try { await new Promise(r => setTimeout(r, 30)); step.run = await views[step.id](fresh); step.set = fresh.set; stage.replaceChildren(fresh);
          fresh.moved = v => { clearTimeout(timer); timer = setTimeout(() => history.replaceState(null, '', `#${step.id}=${encodeURIComponent(v)}`), 300); }; }
        catch (e) { console.error(e); step.made = null; stage.replaceChildren(el('p', { className: 'dc-key', textContent: 'The interactive drawing could not be loaded. ' + (still.length ? 'The still picture is shown instead.' : '') }), el('button', { type: 'button', textContent: 'Load it again', onclick: () => { stage.replaceChildren(...still); go(i); } }), ...still); }
      })();
    }
    await step.made; if (now !== i || !step.run) return; if (asked === undefined) step.run(); else { const v = asked; asked = undefined; step.run(); step.set(v); }
  }
  let seen = false; new IntersectionObserver((all, me) => { if (all.some(e => e.isIntersecting)) { seen = true; me.disconnect(); go(now, false, false, asked); } }, { rootMargin: '400px' }).observe(box);
  steps.forEach((s, i) => { shows[s.id] = value => { go(i, false, false, value); box.scrollIntoView({ block: 'start' }); }; }); go(0);
}
const fromAddress = () => { const [, id, value] = location.hash.match(/^#([\w-]+)(?:=(.*))?$/) ?? []; if (!Object.hasOwn(shows, id ?? '')) return; try { shows[id](value && decodeURIComponent(value) || value); } catch { shows[id](); } };
addEventListener('hashchange', fromAddress); fromAddress();
if (document.readyState !== 'complete') addEventListener('load', fromAddress, { once: true });
})();
