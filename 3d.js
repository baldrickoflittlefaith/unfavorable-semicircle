'use strict';
// The 3D viewer: one shape, or two side by side, drawn by cloud.js. The address keeps everything on show:
//   /3d#KEY@yaw,pitch[,zoom[,across,up]]@option@option...   see `remember` below for the options.
const $ = id => document.getElementById(id), stage = $('stage'), make = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
const text = s => s.replaceAll('♐', '♐\uFE0E'), num = n => n.toLocaleString('en'), clock = t => [t / 3600, t / 60 % 60, t % 60].map(Math.floor).filter((v, k, a) => k || a[0]).map((v, k) => k ? String(v).padStart(2, '0') : v).join(':');
const DEEPEST = 4e6;   // most frames loaded one by one; longer series are played by the first time each colour comes
let items = [], playing = 0, restoring = false;
const byKey = key => items.find(i => i.key === key), files = new Map();
const bytes = url => { if (!files.has(url)) files.set(url, fetch(url).then(r => { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); }).catch(e => { files.delete(url); throw e; })); return files.get(url); };

const timeOf = (item, frame) => item?.end ? Math.round(frame / Math.max(1, item.n - 1) * item.end * 1000) / 1000 : null;   // end is when the last frame comes, as in the player
// ---- One shape on the stage
class Pane {
  constructor(parts) {
    this.parts = parts; this.space = make('div', { className: 'space' }); this.space.style.cssText = 'position:absolute;inset:0'; this.chips = make('div', { className: 'chips' });
    this.box = make('div', { className: 'pane' }, this.space, this.chips); stage.append(this.box); this.turn = 0; this.points = [];
    this.cloud = new Cloud(this.space, { onview: () => viewed(this), onspin: () => follow(this), onstill: () => { $('spin').ariaPressed = false; }, onpress: (x, y) => press(this, x, y) });
  }
  // A message over the picture, with a button when something can be tried again. Without words it goes away.
  cover(words, again) {
    clearTimeout(this.covering); this.over?.remove(); this.over = null; if (!words) return;
    const put = () => this.box.append(this.over = make('div', { className: 'cover' }, make('span', { textContent: words }), ...again ? [make('button', { textContent: 'Try again', onclick: again })] : []));
    if (again) put(); else this.covering = setTimeout(put, 120);   // no flash for what loads at once
  }
  async open(item) {
    this.cover(`Loading ${text(item.title)}…`);
    const mine = ++this.turn; this.item = item; this.points = []; this.cloud.mark([]); this.list = null; this.ready = false;
    let rgb, note = '';
    if (item.model) rgb = await bytes(item.model);
    else if (item.file || item.picture) { const p = await Cloud.picture(item.file ?? item.src); rgb = p.rgb; if (rgb.length / 3 === p.width * p.height) item.width = p.width; note = `, from ${item.file ? `the picture ${item.file.name},` : 'a picture of'} ${p.width} × ${p.height}${p.step > 1 ? `. Only one pixel in ${p.step} is shown, because the picture is very large` : ''}`; }
    else rgb = await bytes(item.dots ?? item.src);
    if (mine !== this.turn) return false;
    const c = this.cloud; c.slab = null; c.home = [...Cloud.VIEWS[item.front ? 'corner 0' : 'corner']]; c.name = `3D picture of ${text(item.title)}`; c.canvas.setAttribute('aria-label', c.canvas.getAttribute('aria-label').replace(/^[^]*?\. (?=Drag, or)/, () => `${c.name}. `));
    if (item.model) c.loadModel(rgb); else if (item.dots) c.loadDots(rgb, item.n); else c.load(new Uint8Array(rgb));
    this.cover(); this.note = note; this.ready = true; this.plain = c.colours < 3000 ? 6 : c.colours < 20000 ? 4 : c.colours < 150000 ? 2.5 : 1.5;
    this.parts.replaceChildren(...(c.model ?? []).map((p, i) => { const b = make('button', { ariaPressed: p.shown, onclick: () => { this.show(i, !c.model[i].shown); remember(); } }), tint = hue(p.tint); if (tint) { const dab = make('i', { className: 'dab' }); dab.style.background = tint; b.append(dab); } b.append(p.name); return b; }));
    return true;
  }
  show(i, on) { this.cloud.part(i, on); this.parts.children[i].ariaPressed = on; }
  close() { this.turn++; this.cover(); this.cloud.stop(); this.box.remove(); this.parts.replaceChildren(); }
  // How many things are in the list, and what each is. Faces for a drawing made of faces; nothing for other drawings.
  get total() { const { cloud: c, item } = this; return !this.ready ? 0 : c.model ? item.sent ? c.faceCount : 0 : this.short ? c.colours : c.n; }
  get unit() { return this.item.sent ? 'faces' : this.short ? 'colors' : this.item.unit ?? 'pixels'; }
  get short() { return !!this.item.of && this.item.n > DEEPEST; }   // too long to load every frame
  // Every point in the order it was sent.
  whole() {
    const { item, cloud } = this;
    return this.list ??= (async () => {
      if (item.of && !this.short) { const all = await Promise.all(item.of.map(k => bytes(byKey(k).src))), out = new Uint8Array(all.reduce((n, b) => n + b.byteLength, 0)); let at = 0; for (const b of all) { out.set(new Uint8Array(b), at); at += b.byteLength; } return out; }
      return item.dots && item.src ? new Uint8Array(await bytes(item.src)) : cloud.rgb;
    })().catch(e => { this.list = null; throw e; });
  }
  // The frame a place in the list stands for: which video, which frame of it, and when.
  when(i) {
    let { item } = this, frame = i;
    if (item.sent) { frame = i * item.sent.frames; item = byKey(item.sent.key); }
    else if (this.short) frame = this.cloud.first[i];
    if (item?.of) for (const k of item.of) { const v = byKey(k); if (frame < v.n) { item = v; break; } frame -= v.n; }
    return { item, frame, time: timeOf(item, frame) };
  }
}
const one = new Pane($('parts')); let two = null;
const panes = () => two ? [one, two] : [one], cloud = one.cloud;

// ---- Turning
let following = false;
function follow(from) { const to = from === one ? two : one; if (!two || !$('together').checked || following) return; following = true; to.cloud.look(from.cloud.yaw, from.cloud.pitch, from.cloud.zoom, from.cloud.pan); following = false; }
function viewed(from) { follow(from); if (!following) facing(); remember(); }
function views() {   // the ways to look, named by what is really nearest
  const { item } = one, wheel = cloud.shape === 'cylinder', far = item?.front === 'blue 0';
  const list = wheel ? [['corner', 'From a corner'], ['red–green', 'From the side'], ['red–blue', 'From above'], ['green 0', 'From below']]
    : item?.model ? [[far ? 'corner 0' : 'corner', 'From a corner'], [far ? 'blue 0' : 'red–green', 'Front'], [far ? 'red–green' : 'blue 0', 'Back'], [far ? 'red 0' : 'blue–green', 'Right side'], [far ? 'blue–green' : 'red 0', 'Left side'], [far ? 'top 0' : 'red–blue', 'Top']]
    : [['corner', 'From a corner'], ['red–green', 'Blue 255 nearest'], ['blue 0', 'Blue 0 nearest'], ['blue–green', 'Red 255 nearest'], ['red 0', 'Red 0 nearest'], ['red–blue', 'From above (green 255 nearest)'], ['green 0', 'From below (green 0 nearest)']];
  $('view').replaceChildren(...list.map(([v, t]) => new Option(t, v)), Object.assign(new Option('Turned by hand', 'free'), { hidden: true }));
  facing();
}
function facing() {
  $('view').value = [...$('view').options].map(o => [o.value]).find(([v]) => Cloud.VIEWS[v] && cloud.zoom === 1 && !cloud.pan[0] && !cloud.pan[1] && Cloud.VIEWS[v].every((a, k) => Math.abs(a - [cloud.yaw, cloud.pitch][k]) < .006))?.[0] ?? 'free';
}
$('view').onchange = e => { const v = e.target.value; cloud.still(); cloud.look(...Cloud.VIEWS[v], 1, [0, 0]); $('view').value = v; };
$('spin').onclick = () => { const on = !cloud.turning; cloud.spin(on); $('spin').ariaPressed = on; if (!on) remember(); };
for (const [id, by] of [['in', 1.3], ['out', 1 / 1.3]]) $(id).onclick = () => cloud.look(cloud.yaw, cloud.pitch, cloud.zoom * by);
$('large').onclick = () => enlarge(!document.body.classList.contains('large'));
// The color of a part, for its button; nothing if the part has many colors
function hue(t) {
  if (!t?.length) return ''; const n = t.length / 3 | 0, step = Math.max(1, n / 500 | 0), sum = [0, 0, 0], sq = [0, 0, 0]; let k = 0;
  for (let i = 0; i < n; i += step, k++) for (let c = 0; c < 3; c++) { const v = t[i * 3 + c]; sum[c] += v; sq[c] += v * v; }
  return sum.some((s, c) => sq[c] / k - (s / k) ** 2 > 1600) ? '' : `rgb(${sum.map(s => Math.round(s / k))})`;
}
function enlarge(on) { document.body.classList.toggle('large', on); $('large').ariaPressed = on; $('large').innerHTML = on ? '×' : Shared.signs.full; $('large').ariaLabel = on ? 'Close the enlarged view' : 'Enlarge'; for (const e of document.querySelectorAll('.top, .v-head, #note, #read, #p-point, #quick, #p-slice, #more, .v-facts')) e.inert = on; }
$('large').innerHTML = Shared.signs.full;
addEventListener('keydown', e => { if (e.key === 'Escape' && document.body.classList.contains('large')) enlarge(false); });
$('reset').onclick = () => {   // as if the item had just been opened from a plain address
  cloud.still(); const { item } = one; if (item?.key) { const plain = `#${item.key}`; if (decoded(location.hash) === plain) return go(); location.hash = plain; return; }
  alone(); plainly(); if (item) open(item, [...cloud.home]);
};
function plainly() { $('solid').checked = $('counts').checked = $('copies').checked = false; $('ghost').checked = $('together').checked = true; $('shape').value = 'cube'; $('back').value = 'dark'; $('draw').value = 'faces'; $('mean').value = '1'; slab = null; tool(''); $('p-point').hidden = true; }
$('together').onchange = () => { follow(one); remember(); };

// ---- Appearance
const both = o => { for (const p of panes()) p.cloud.set(o); };
$('size').oninput = e => { both({ size: +e.target.value }); remember(); };
$('counts').onchange = e => { both({ counts: e.target.checked }); remember(); };
$('solid').onchange = e => { for (const p of panes()) p.cloud.set({ solid: e.target.checked && !p.item.model }); remember(); };
$('fit').onchange = e => { both({ fit: e.target.checked }); say(); remember(); };
$('shape').onchange = e => { for (const p of panes()) if (!p.item.model) p.cloud.set({ shape: e.target.value }); $('fit').disabled = e.target.value !== 'cube'; explain(one.item); views(); say(); remember(); };
$('back').onchange = e => { both({ back: e.target.value }); remember(); };
$('draw').onchange = e => { both({ skin: e.target.value !== 'points', corners: e.target.value === 'both' }); remember(); };
$('save').onclick = async () => {
  const name = `${(one.item?.title ?? 'picture').replace(/[^\w]+/g, ' ').trim()} 3D.png`; if (!two) return cloud.png(name);
  const all = panes().map(p => p.cloud.shot()), upright = stage.clientWidth < 600, most = k => Math.max(...all.map(c => c[k])), sum = k => all.reduce((n, c) => n + c[k], 4), out = make('canvas', upright ? { width: most('width'), height: sum('height') } : { width: sum('width'), height: most('height') }), g = out.getContext('2d'); let at = 0;
  for (const c of all) { g.drawImage(c, upright ? 0 : at, upright ? at : 0); at += (upright ? c.height : c.width) + 4; }
  Cloud.save(out, name);
};

// ---- The tools under the picture, one open at a time
const panels = [...document.querySelectorAll('.panel')];
const openers = panels.map(p => make('button', { textContent: p.dataset.name, ariaExpanded: false, onclick: () => tool(p.hidden ? p.id : '') }));
openers.forEach((b, i) => $($('more').contains(panels[i]) ? 'open' : 'quick').append(b));   // "Slice" stands outside "More"
function tool(id) { if (id && $('more').contains($(id))) $('more').open = true; panels.forEach((p, i) => { p.hidden = p.id !== id; openers[i].ariaExpanded = openers[i].ariaPressed = !p.hidden; }); }

// ---- Drawing order. `order` is null while everything is shown, or { start, length } counted from 0
let order = null, until = null;
const total = () => one.total;
const toLength = v => Math.max(1, Math.round(total() ** (v / 1000))), fromLength = n => total() > 1 ? Math.log(n) / Math.log(total()) * 1000 : 1000;   // short lengths need as much room on the slider as long ones
function stretch(start, length) {
  stopPlaying(); length = Math.max(1, Math.min(total(), Math.round(length) || 1)); start = Math.max(0, Math.min(total() - length, Math.round(start) || 0));
  order = { start, length }; until = null; settle();
}
function orderControls() {
  const o = order ?? { start: 0, length: total() }, n = total();
  $('from').max = Math.max(0, n - 1); $('from').value = o.start; $('length').value = fromLength(o.length); $('fromn').max = n - 1; $('lengthn').max = n;
  if (document.activeElement !== $('fromn')) $('fromn').value = o.start; if (document.activeElement !== $('lengthn')) $('lengthn').value = o.length;
  $('stretch').value = [...$('stretch').options].some(x => +x.value === o.length) ? o.length : ''; $('everything1').disabled = !order; $('back1').disabled = !o.start; $('on1').disabled = o.start + o.length >= n;
}
$('from').oninput = () => stretch(+$('from').value, Math.min((order ?? { length: total() }).length, total() - +$('from').value));
$('length').oninput = () => stretch(order?.start ?? 0, toLength(+$('length').value));
$('fromn').onchange = () => { stretch(+$('fromn').value, Math.min((order ?? { length: total() }).length, total() - $('fromn').value)); $('fromn').value = order.start; };   // the number used, if the one typed is out of reach
$('lengthn').onchange = () => { stretch(order?.start ?? 0, +$('lengthn').value); $('lengthn').value = order.length; };
$('stretch').onchange = e => { if (e.target.value) stretch(order?.start ?? 0, +e.target.value); };
$('back1').onclick = () => { const o = order ?? { start: 0, length: total() }; stretch(o.start - o.length, o.length); };
$('on1').onclick = () => { const o = order ?? { start: 0, length: total() }; stretch(o.start + o.length, o.length); };
$('line').onchange = $('ghost').onchange = () => { if (!order) order = { start: 0, length: total() }; settle(); };
$('everything1').onclick = () => { stopPlaying(); order = until = null; $('line').checked = false; settle(); };
const seen = () => { const { top, bottom } = stage.getBoundingClientRect(); if (Math.min(bottom, innerHeight) - Math.max(top, 0) < (bottom - top) / 2) stage.scrollIntoView({ block: 'nearest' }); };   // the controls can be a screen away from the picture
function stopPlaying() { cancelAnimationFrame(playing); playing = 0; $('play').textContent = 'Play'; $('read').ariaLive = 'polite'; }
$('play').onclick = async () => {
  if (playing) { stopPlaying(); return settle(); }
  order ??= { start: 0, length: total() }; until = order.start + 1; seen(); $('play').textContent = 'Stop'; playing = 1; $('read').ariaLive = 'off';
  if (!await settle() || !playing) return stopPlaying();
  let t0, drawn = 0;
  const step = t => {
    t0 ??= t; const rate = +$('speed').value || order.length / 12; drawn += (t - t0) / 1000 * rate; t0 = t; until = order.start + Math.max(1, Math.min(order.length, Math.floor(drawn))); place();
    if (drawn < order.length) playing = requestAnimationFrame(step); else { stopPlaying(); until = null; settle(); }
  };
  playing = requestAnimationFrame(step);
};

// ---- Averages, all calculated here from the frames
const averaged = new WeakMap();
async function places(p) {   // the list to draw: as sent, or averaged into 16-bit places
  const { item } = p, raw = await p.whole(), mean = +$('mean').value, copies = $('copies').checked && item.copies || [], kind = `${mean}/${copies.length}`;
  if (mean < 2 && !copies.length) return raw;
  const known = averaged.get(item); if (known?.kind === kind) return known.out;
  const n = raw.length / 3, sum = Float32Array.from(raw), count = new Float32Array(n).fill(1);
  if (copies.length) {   // each copy is turned back onto the first; the movements were found by analysis/shape-tools/copies.py
    const others = await Promise.all(copies.map(c => bytes(byKey(c.key).src)));
    copies.forEach((c, k) => { const b = new Uint8Array(others[k]), [m0, m1, m2, m3, m4, m5, m6, m7, m8] = c.turn, [s, t, u] = c.shift;
      for (let i = c.first, e = c.first + c.n; i < e; i++) { const j = (i + c.lag) * 3, x = b[j], y = b[j + 1], z = b[j + 2]; if (x + y + z < 7) continue;   // black stretches are gaps, not places
        sum[i * 3] += m0 * x + m1 * y + m2 * z + s; sum[i * 3 + 1] += m3 * x + m4 * y + m5 * z + t; sum[i * 3 + 2] += m6 * x + m7 * y + m8 * z + u; count[i]++; } });
    for (let i = 0; i < n; i++) for (let c = 0; c < 3; c++) sum[i * 3 + c] /= count[i];
  }
  let out = new Uint16Array(n * 3); const put = (i, v) => { out[i] = Math.max(0, Math.min(65535, Math.round(v * 257))); };
  if (mean < 2) for (let i = 0; i < n * 3; i++) put(i, sum[i]);
  else { const half = mean >> 1; for (let i = 0; i < n; i++) { const x = sum[i * 3], y = sum[i * 3 + 1], z = sum[i * 3 + 2]; let a = 0, b = 0, c = 0, m = 0;
    for (let j = Math.max(0, i - half); j <= i + half && j < n; j++) { const u = sum[j * 3], v = sum[j * 3 + 1], w = sum[j * 3 + 2]; if ((u - x) ** 2 + (v - y) ** 2 + (w - z) ** 2 <= 256) { a += u; b += v; c += w; m++; } }
    put(i * 3, a / m); put(i * 3 + 1, b / m); put(i * 3 + 2, c / m); } }
  averaged.set(item, { kind, out }); return out;
}
$('mean').onchange = $('copies').onchange = () => settle();

// ---- Slices
let slab = null;   // { axis: [x, y, z], mid, thick, name }, in levels
const AXES = { red: [1, 0, 0], green: [0, 1, 0], blue: [0, 0, 1] };
$('axis').onchange = e => {
  const name = e.target.value, { yaw, pitch } = cloud;
  slab = name ? { name, axis: AXES[name] ?? [-Math.cos(pitch) * Math.sin(yaw), Math.sin(pitch), Math.cos(pitch) * Math.cos(yaw)].map(v => +v.toFixed(4)), mid: 128, thick: slab?.thick ?? 20 } : null;
  settle();
};
$('mid').oninput = $('thick').oninput = () => { if (!slab) { $('axis').value = 'blue'; slab = { name: 'blue', axis: AXES.blue }; } slab.mid = +$('mid').value; slab.thick = +$('thick').value; settle(); };
function sliceControls() {
  const free = slab?.name === 'view'; $('axis').value = slab?.name ?? ''; $('mid').min = free ? -94 : 0; $('mid').max = free ? 349 : 255;
  if (slab) { $('mid').value = slab.mid; $('thick').value = slab.thick; } $('midn').value = slab ? slab.mid : ''; $('thickn').value = slab ? slab.thick : '';
}

// ---- Put the choices into the picture. True when it is done, false when something could not be loaded or has been overtaken
let asked = 0;
async function settle() {
  const mine = ++asked, averages = +$('mean').value > 1 || $('copies').checked;
  orderControls(); sliceControls(); place(); remember();
  if (order || averages) {
    const slow = setTimeout(() => { if (mine === asked) $('read').textContent = 'Loading every frame…'; }, 150);
    try { for (const p of panes()) if (!p.item.model && p.ready) { const list = await places(p); if (mine !== asked) return false; p.cloud.seq !== list && p.cloud.order && (p.cloud.order = null); p.cloud.list(list); } }
    catch (e) { console.error(e); if (mine === asked) $('read').textContent = 'The frames could not be loaded. Check the connection, then choose the setting again.'; return false; } finally { clearTimeout(slow); }
  } else for (const p of panes()) if (!p.item?.model) p.cloud.list(null);
  if (mine !== asked) return false;
  place(); return true;
}
function place() {   // the quick part, also done at every step while playing
  for (const p of panes()) {
    const c = p.cloud, n = p.total, o = order && n && (c.seq || p.item.sent) ? { from: Math.min(order.start, n), until: Math.min(until ?? order.start + order.length, n), line: $('line').checked, ghost: $('ghost').checked } : null;
    if (order && !p.item.model && !c.seq) { c.order = null; continue; }
    c.set({ order: o, slab: slab && { axis: slab.axis, mid: (slab.mid - 127.5) / 255, half: slab.thick / 510 } });
  }
  say();
}
function say() {
  const { item } = one; if (!item || !one.ready) return;
  let t = item.model ? `${num(cloud.n)} points${item.faces ? `, ${num(item.faces)} faces` : ''}` : `${num(cloud.n)} ${(item.unit ?? 'pixels').replace('colour', 'color')}, ${num(cloud.colours)} different colors${one.note ?? ''}`;
  if (order && total()) {
    const end = until ?? order.start + order.length, a = one.when(order.start), b = one.when(end - 1), name = one.unit[0].toUpperCase() + one.unit.slice(1);
    t = `${name} ${num(order.start)} to ${num(end - 1)} of ${num(total())}`;
    if (a.time != null) t += `, ${a.item === item || item.sent ? '' : `${text(a.item.title)} at `}${clock(a.time)} to ${b.item === a.item ? '' : `${text(b.item.title)} at `}${clock(b.time)}`;
  }
  $('read').textContent = t;
  for (const p of panes()) {
    const mean = +$('mean').value, copies = $('copies').checked && p.item?.copies, note = [];
    if (two) note.push(make('span', { textContent: text(p.item?.title ?? '') }));
    if (!p.item?.model && (mean > 1 || copies)) note.push(make('span', { className: 'ours', textContent: `Calculated by this project: ${[copies && `average of ${copies.length + 1} copies`, mean > 1 && `each point averaged with its neighbors, ${mean} in a row`].filter(Boolean).join('; ')}` }));
    if (p.cloud.fit && p.cloud.shape === 'cube' && p.cloud.near?.span < .5 && !p.item?.model) note.push(make('span', { textContent: `Enlarged ${(1 / p.cloud.near.span).toFixed(1)} times: the colors fill only this part of the cube` }));
    p.points.forEach((q, k) => note.push(make('span', { textContent: `${'AB'[k]}: ${brief(p, q)}` })));   // the answer in the picture, where the press was; the panel under it says more
    if (slab) note.push(make('span', { textContent: `Slice across ${slab.name === 'view' ? 'one direction of view' : slab.name}: ${+(slab.mid - slab.thick / 2).toFixed(1)} to ${+(slab.mid + slab.thick / 2).toFixed(1)}` }));
    const key = note.map(n => n.textContent).join('|'); if (p.said !== key) { p.said = key; p.chips.replaceChildren(...note); }
  }
}

// ---- Reading points
let aimed = one;   // the side whose points are being read
async function press(p, x, y) {
  const hit = p.cloud.pick(x, y); if (!hit) { if (!p.points.length) { $('points').textContent = 'There is no point there. Only what is drawn in full can be read, not the faint rest. Larger dots, under More and Appearance, are easier to press.'; $('p-point').hidden = false; } return; }
  const c = p.cloud, i = hit.list ?? (hit.dot != null ? p.short || !c.first ? hit.dot : c.first[hit.dot] : hit.face != null ? c.model[hit.part].number[hit.face] : null);
  if (aimed !== p) { aimed.points = []; aimed.cloud.mark([]); aimed = p; }
  if ($('second').checked && p.points.length) p.points = [p.points[0], { ...hit, i }]; else p.points = [{ ...hit, i }];
  tell();
}
function brief(p, q) {
  const [r, g, b] = q.at.map(v => Math.round(v * 255)), w = q.i != null && p.when(q.i), t = w && w.time != null ? `, at ${clock(w.time)}` : '';
  return (p.item.model && !p.item.sent ? p.cloud.model[q.part].name : `red ${r}, green ${g}, blue ${b}`) + t;
}
function tell() {
  const p = aimed, c = p.cloud; c.mark(p.points.map((q, k) => ({ at: q.at, text: 'AB'[k] })));
  const levels = q => q.at.map(v => +(v * 255).toFixed(1)), out = p.points.map((q, k) => {
    const l = levels(q), [r, g, b] = l.map(Math.round), d = make('div'), coloured = !p.item.model || p.item.sent;
    d.append(make('b', { textContent: 'AB'[k] + ' ' }));
    if (coloured) { const dab = make('i', { className: 'dab' }); dab.style.background = `rgb(${r},${g},${b})`; d.append(dab, `red ${l[0]}, green ${l[1]}, blue ${l[2]}. `); } else d.append(`${c.model[q.part].name}: ${l[0]} across, ${l[1]} up, ${l[2]} toward the front, of 255 in this drawing. `);
    if (c.seq?.BYTES_PER_ELEMENT > 1 && q.list != null) d.append('This place is an average calculated by this project. ');
    if (p.item.sent && /smoothed/.test(p.item.title)) d.append('This place was smoothed by this project. ');
    if (q.i != null) {
      const w = p.when(q.i), step = q.face != null ? [0, 1, 2, 4][q.corner] : 0, frame = w.frame + step, unit = { frames: 'Frame', clips: 'Clip', pixels: 'Pixel', colors: 'Color' }[w.item?.unit ?? 'pixels'];
      if (q.face != null) d.append(`${c.model[q.part].name}, face ${num(q.i)} of ${num(p.total)}, corner ${q.corner + 1}. `);
      d.append(`${unit} ${num(frame)} of ${num(w.item.n ?? c.n)}${w.item !== p.item ? ` in ${text(w.item.title)}` : ''}${w.item.width ? `: column ${frame % w.item.width + 1}, row ${Math.floor(frame / w.item.width) + 1}` : ''}. `);
      if (q.dot != null && c.many?.[q.dot]) d.append('This is the first time it comes: the color is sent more than once. ');
      if (w.item.end) { const t = timeOf(w.item, frame); d.append(make('a', { href: `/viewer#${w.item.key}@f${frame}`, textContent: `Open the video at ${clock(t)}.${Math.floor(t * 10) % 10}` })); const f = flat(w.item); if (f) d.append(' ', make('a', { href: `${f}@f${frame}`, textContent: 'Show it in the composite' })); }
      else if (w.item.unit === 'clips') clipLink(w.item, frame).then(a => a && d.append(a));
    }
    return d;
  });
  if (p.points.length > 1) { const [a, b] = p.points.map(q => q.at.map(v => v * 255)), d = a.map((v, k) => b[k] - v), say = v => (v < 0 ? '−' : '+') + Math.abs(v).toFixed(1);
    out.push(make('div', { textContent: `Distance from A to B: ${Math.hypot(...d).toFixed(1)} levels. Red ${say(d[0])}, green ${say(d[1])}, blue ${say(d[2])}.${p.points.every(q => q.i != null) ? ` B comes ${num(Math.abs(p.points[1].i - p.points[0].i))} ${p.unit} ${p.points[1].i < p.points[0].i ? 'before' : 'after'} A.` : ''}` })); }
  $('points').replaceChildren(...out); $('p-point').hidden = !out.length;
  const can = p.points.at(-1)?.i != null && p.points.at(-1).face == null; $('before').disabled = $('after').disabled = !can; $('forget').disabled = !p.points.length; say(); remember();
}
async function clipLink(item, i) {   // the series lists of the wiki say which clip is which, where they are in the same order
  try { const r = await fetch(`/wiki/series/${item.key.replace('clips/season-', 'original-series-').replace('clips/', '')}.json`); if (!r.ok) return; const d = await r.json(); if (d.n.length === item.n) return make('a', { href: `${d.base}${i}${d.end}`, textContent: `Open the video ${text(d.title)}${d.n[i]}` }); } catch {}
}
async function byPlace(p, i) { const list = p.cloud.seq ?? await p.whole(), top = list.BYTES_PER_ELEMENT > 1 ? 65535 : 255; return i >= 0 && i < list.length / 3 ? { i, list: i, at: [0, 1, 2].map(c => list[i * 3 + c] / top) } : null; }
const walk = async by => { const p = aimed, q = p.points.at(-1), next = await byPlace(p, q.i + by); if (next && p.points.at(-1) === q) { p.points[p.points.length - 1] = next; tell(); } }, walked = by => walk(by).catch(() => { $('read').textContent = 'The frames could not be loaded. Check the connection.'; });
$('before').onclick = () => walked(-1); $('after').onclick = () => walked(1);
$('forget').onclick = () => { aimed.points = []; tell(); };

// ---- Choosing what to show
// One field in which one types, with the list under it. A series is a line of its own, with its single videos folded away; the channels stand in the order of the player's list.
const row = i => ({ key: i.key, title: text(i.title), more: `${i.n ? `${num(i.n)} ${(i.unit ?? 'points').replace('colour', 'color')}` : ''}${/disputed|OT|tribute/.test(i.group) ? `${i.n ? ' · ' : ''}${i.group.replace(' (disputed)', '')}` : ''}`, words: () => (Shared.page(i.key) ?? [])[1] ?? '' });
function groups() {
  const inside = new Set(items.flatMap(i => i.of ?? [])), left = new Set(items.filter(i => !inside.has(i.key))), taken = f => { const got = [...left].filter(f); for (const i of got) left.delete(i); return got; };
  const series = i => ({ ...row(i), of: i.of.map(k => row(byKey(k))), ofName: `${i.of.length} single videos` }), of = (...names) => taken(i => names.includes(i.group)).map(row), fold = (title, items, ofName) => items.length ? [{ title, of: items, ofName }] : [];
  const seasons = taken(i => /^clips\/season-/.test(i.key)).map(row), sn = taken(i => i.key.startsWith('all/newing-')).map(series), second = taken(i => i.of).map(series), drawn = of('Shapes and drawings'), pictures = of('Community pictures');
  return [{ name: 'First channel', items: [...of('First channel, by clip'), ...fold('Original series', seasons, `The original series: ${seasons.length} seasons`), ...of('First channel')] },
    { name: 'Second channel', items: [...second, ...of('Second channel', 'Second channel, cleaned up')] }, { name: 'Twitter', items: of('Twitter, by clip', 'Twitter') }, { name: 'Stabilitory Newing', items: [...sn, ...of('Stabilitory Newing')] },
    { name: 'Other channels, some disputed', items: of('Twitter, after the reset (disputed)', 'Third channel (disputed)', '“OT” channel', 'Community tribute') },
    { name: 'Shapes and drawings', items: fold('Shapes and drawings', drawn, `${drawn.length} shapes and drawings made by this project`) }, { name: 'Pictures by the community', items: fold('Pictures by the community', pictures, `${pictures.length} flat pictures, their colors as points`) },
    { name: 'Other', items: [...left].map(row) }].filter(g => g.items.length);
}
let itemList, besideList;
// The same item elsewhere: its wiki page, its composite in the composite maker (or the community's picture itself), its video in the player and its sound.
const FLAT = { 'all/newing-brother': 'brother', 'all/newing-belt': 'belt', 'all/brine': 'brine' };
function flat(it) {
  if (it.picture) return it.src; if (!it.key || it.model || it.key.startsWith('hidden/')) return null;
  const key = FLAT[it.key] ?? (it.key.startsWith('all/') ? it.key.replace('all/', 'series/') : it.end || /^clips\/season-(\d+|7[ab])$/.test(it.key) && it.key !== 'clips/season-7' ? it.key : null); return key && `/viewer#composites/${key}`;
}
const nameOf = it => /(?:\b[A-Z]{3,}|\b\d{6})\b/.exec(it.title)?.[0];   // "DUAL as a shaded surface" and "DUAL, all 10 videos" both belong to DUAL
const SILENT = new Set(['series/moth-20']);   // the one video without a soundtrack
function elsewhere(it) {
  const f = flat(it), name = nameOf(it), video = it.end && it.key, page = it.key && (Shared.page(it.key) ?? Shared.page(it.of?.[0]) ?? (name && Shared.pageNamed(name)));
  Shared.describe($('said'), it.key); $('what').hidden = false; explain(it);
  Shared.links($('links'), [page ? [page[0], `Read about ${text(page[1])}`] : ['/wiki/3d-composites', 'Read about composites in 3D'], video && [`/viewer#${it.key}`, 'Play the video'], f && [f, it.picture ? 'Open the flat picture' : 'Open in the composite maker'],
    video && !SILENT.has(it.key) && [`/wiki/sound-viewer#${it.key}`, 'View its sound'], page && page[0] !== '/wiki/3d-composites' && ['/wiki/3d-composites', 'How the 3D view works'], ['/wiki/what-is-this', 'What Unfavorable Semicircle is']]);
  const parts = new Set(items.flatMap(i => i.of ?? [])), same = !it.key || !name ? [] : items.filter(i => i !== it && nameOf(i) === name && (!parts.has(i.key) || i.model));
  $('samebox').hidden = !same.length; $('samebox').open = same.length < 4; $('samebox').firstElementChild.textContent = `${same.length} more about ${name}`; Shared.links($('same'), same.map(i => [`#${i.key}`, text(i.title)]));
}
function explain(it) {
  const wheel = !it.model && $('shape').value === 'cylinder';
  $('what').replaceChildren(it.model ? `A drawing made by this project${it.sent ? ' from the places in the video. The colors and the shading were added' : ''}. The colors are only there to tell the parts apart, unless the wiki page says otherwise. Drag to turn it.`
    : `Each ${it.unit === 'frames' ? 'frame of the video' : it.unit === 'clips' ? 'short video of the series' : it.unit === 'colors' ? 'color of the series' : 'pixel of the picture'} is one point, and its color decides its place: ${wheel ? 'the brighter the color, the higher the point; the stronger the color, the further from the middle; and its hue decides the direction' : 'red is the distance to the right, green the height, and blue the nearness, each from 0 to 255'}. Points of the same color lie on top of each other. Drag to turn it, and press a point to read it. `, ...it.model || wheel ? [] : [make('a', { href: '#models/colour-place', textContent: 'An example with three points' })]);
}
function fresh() {   // the controls for what is now on the stage
  const { item } = one, drawing = !!item.model, any = f => panes().some(p => f(p.item));
  for (const k of ['counts', 'solid', 'shape']) $(k).disabled = !any(i => !i.model);
  $('drawbox').hidden = !any(i => i.faces); for (const e of $('p-order').querySelectorAll('button,input,select')) e.disabled = !total();
  $('line').disabled = !any(i => !i.model); $('mean').disabled = !any(i => !i.model && !i.of); if ($('mean').disabled) $('mean').value = '1'; $('fit').disabled = !$('shape').disabled && $('shape').value !== 'cube';
  $('ordernote').textContent = !total() ? 'The points of this drawing are not in the order they were sent, so there is nothing to play.' : item.sent ? 'The faces, in the order the video sends them. Each face takes six frames. The first is number 0.' : one.short ? 'This series is too long to load every frame here, so each color is counted once, at the first time it comes.' : 'The points, in the order they are sent. The first is number 0, as in the player. The first use loads every frame.';
  const known = [...item.stretches ?? [], ...item.sent ? byKey(item.sent.key).stretches.map(([t, n]) => [t, n / item.sent.frames]) : []]; $('stretchbox').hidden = !known.length; $('stretch').replaceChildren(new Option('choose', ''), ...known.map(([t, n]) => new Option(`${t} (${num(n)})`, n)));
  const copies = panes().map(p => p.item.copies).find(Boolean); $('copybox').hidden = !copies; if (!copies) $('copies').checked = false;
  if (copies) $('copyname').textContent = `Average the ${copies.length + 1} copies of the shape`;
  $('noisenote').textContent = !any(i => !i.model) ? 'A drawing has no list to average.' : `Calculated by this project; these are not places in the video. Neighbors more than 16 levels away are left out, so that jumps in the list are not smeared.${copies ? ` This shape was sent more than once. Each copy is turned back onto the first and averaged with it, point by point.${copies.some(c => c.key !== item.key) ? ` This loads ${num(Math.round(copies.reduce((n, c) => n + byKey(c.key).n * 3e-6, 0) * 10) / 10)} MB more, before compression.` : ''}` : ''}`;
  $('parts2').hidden = !two; $('alone').disabled = !two; stage.classList.toggle('two', !!two); besideList?.say(); reach();
}
const aim = (c, [y, p, z = 1, across = 0, up = 0]) => c.look(y, p, z, [across, up]);
function looks(p, o = {}) {
  const size = o.size ?? p.plain, fit = o.fit ?? p.cloud.near.span < .5;
  if (p === one) { $('size').value = size; $('fit').checked = fit; }
  p.cloud.set({ size, fit, solid: $('solid').checked && !p.item.model, counts: $('counts').checked, shape: p.item.model ? 'cube' : $('shape').value, back: $('back').value, skin: $('draw').value !== 'points', corners: $('draw').value === 'both' });
}
async function open(it, view, o = {}) {
  const faced = one.item?.front; $('note').hidden = true; cloud.still(); elsewhere(it);
  stopPlaying(); order = until = null; if (!o.kept) slab = null; $('line').checked = false; aimed = one; $('points').replaceChildren(); $('p-point').hidden = true; $('before').disabled = $('after').disabled = $('forget').disabled = true;
  document.title = it.key ? `${text(it.title)} in 3D · Unfavorable Semicircle` : '3D viewer · Unfavorable Semicircle'; one.item = it; itemList.say(); for (const [id, by, word] of [['prev', -1, 'Previous'], ['next', 1, 'Next']]) { $(id).disabled = !it.key; $(id).title = it.key ? `${word}: ${text(step(it, by).title)} (${word[0]})` : ''; }
  $('read').textContent = 'Loading…';
  try { if (!await one.open(it)) return false; } catch (e) { if (one.item === it) { $('read').textContent = ''; one.cover(it.file ? 'That file is not a picture this browser can read.' : `${text(it.title)} could not be loaded. Check the connection.`, it.file ? null : go); if (it.file) one.cover('That file is not a picture this browser can read. Another item can be chosen above.', () => $('file').click()); } console.error(e); return false; }
  looks(one, o); fresh(); if (view) aim(cloud, view); else if (faced !== it.front) aim(cloud, cloud.home); else if (two) follow(two); views();
  await settle(); return true;
}
async function beside(it) {
  two ??= new Pane($('parts2')); stage.classList.add('two'); try { if (!await two.open(it)) return false; } catch (e) { console.error(e); if (two?.item === it) two.cover(`${text(it.title)} could not be loaded. Check the connection.`, () => beside(it)); return false; }
  looks(two); fresh(); if (aimed === two) tell(); follow(one); await settle(); return true;
}
function alone() { if (!two) return; if (aimed === two) { aimed = one; tell(); } two.close(); two = null; fresh(); settle(); }
$('alone').onclick = alone;
const step = (it, by) => items[(items.indexOf(it) + by + items.length) % items.length];
// Another item is a new step in the history, so that Back returns to the one before, with its settings.
function choose(it) { if (!it) return; if (remember.t) write(); going++; restoring = false; history.pushState(null, '', `#${it.key}`); return open(it); }
$('prev').onclick = () => choose(step(one.item, -1)); $('next').onclick = () => choose(step(one.item, 1));
addEventListener('keydown', e => {
  if (e.ctrlKey || e.metaKey || e.altKey || e.target.matches('select, input:not([type=checkbox], [type=range])') || document.body.classList.contains('large') || !itemList) return;
  const key = e.key.toLowerCase(); if (key === '/') { e.preventDefault(); itemList.open(); } else if ('pn'.includes(key) && one.item?.key) choose(step(one.item, key === 'n' ? 1 : -1));
});
async function local(file) {
  if (!file) return;
  if (remember.t) write(); going++; restoring = false; clearTimeout(remember.t); if (location.hash) history.pushState(null, '', location.pathname); await open({ title: file.name.replace(/\.\w+$/, ''), file, unit: 'pixels' });
}
$('file').onchange = e => { local(e.target.files[0]); e.target.value = ''; };
addEventListener('dragover', e => { e.preventDefault(); stage.classList.add('drop'); });
addEventListener('dragleave', e => { if (!e.relatedTarget) stage.classList.remove('drop'); });
addEventListener('drop', e => { e.preventDefault(); stage.classList.remove('drop'); local(e.dataTransfer.files[0]); });

// ---- The address. After the key and the angle, only what differs from the plain view is written:
//   solid | order=START,LENGTH[,line][,alone] | slice=red|green|blue|X,Y,Z,MIDDLE,THICKNESS | mean=N | copies | draw=points|both | parts=0.2.5 | size=N | fit=0|1 | counts | hue | back=grey|white
//   point=N, to=N (places in the list; the first is 0, as in the player; in a drawing PART.POINT, or fFACE.CORNER) | beside=KEY | apart=yaw,pitch,zoom (the second, when it does not turn with the first)
const angles = c => [c.yaw, c.pitch, c.zoom, ...c.pan.some(v => Math.abs(v) >= .005) ? c.pan : []].map(x => +x.toFixed(2)).join(','), named = q => q.face != null ? `f${q.i}.${q.corner + 1}` : q.i != null ? q.i : `${q.part}.${q.point}`;
function remember() {
  clearTimeout(remember.t); reach(); if (restoring) return;
  remember.t = setTimeout(write, 300);
}
function options() {
  const o = [], c = cloud;
  if ($('solid').checked) o.push('solid');
  if (order) o.push(`order=${order.start},${order.length}${$('line').checked ? ',line' : ''}${$('ghost').checked ? '' : ',alone'}`);
  if (slab) o.push(`slice=${slab.name === 'view' ? slab.axis : slab.name},${slab.mid},${slab.thick}`);
  if ($('mean').value > 1) o.push(`mean=${$('mean').value}`); if ($('copies').checked) o.push('copies');
  if ($('draw').value !== 'faces') o.push(`draw=${$('draw').value}`);
  if (c.size !== one.plain) o.push(`size=${c.size}`); if (c.fit !== c.near.span < .5) o.push(`fit=${+c.fit}`); if ($('counts').checked) o.push('counts'); if ($('shape').value !== 'cube') o.push('hue'); if ($('back').value !== 'dark') o.push(`back=${$('back').value}`);
  if (two?.item) { o.push(`beside=${two.item.key}`); if (!$('together').checked) o.push(`apart=${angles(two.cloud)}`); }
  return o;
}
const hiding = () => cloud.model?.some(p => p.shown === !!p.hidden);
function reach() {   // "Reset" shows once there is something to undo, and "More" says when one of its settings is changed
  if (!one.ready) return; const set = options().length > 0, c = cloud; $('changed').hidden = !set;
  $('reset').hidden = !set && !hiding() && c.zoom === 1 && !c.pan[0] && !c.pan[1] && c.home.every((a, k) => Math.abs(a - [c.yaw, c.pitch][k]) < .006);
}
function write() {
  clearTimeout(remember.t); remember.t = 0; const { item } = one; if (!item?.key || !one.ready || restoring) return;
  const o = [angles(cloud), ...options(), ...hiding() ? [`parts=${cloud.model.flatMap((p, i) => p.shown ? i : []).join('.')}`] : []];
  one.points.forEach((q, k) => o.push(`${['point', 'to'][k]}=${named(q)}`));
  history.replaceState(null, '', `#${item.key}@${o.join('@')}`);
}
async function named2(p, t) {
  const m = p.cloud.model, bad = null; let k;
  if (k = /^f(\d+)\.([1-4])$/.exec(t)) { if (!m) return bad; for (const [part, x] of m.entries()) { const face = x.number?.indexOf(+k[1]) ?? -1; if (face >= 0) { const v = x.face[face * 4 + +k[2] - 1]; return { part, face, corner: k[2] - 1, i: +k[1], at: [0, 1, 2].map(c => x.at[v * 3 + c] / 65535) }; } } return bad; }
  if (k = /^(\d+)\.(\d+)$/.exec(t)) { const x = m?.[k[1]], v = +k[2]; return x && v < x.n ? { part: +k[1], point: v, i: null, at: [0, 1, 2].map(c => x.at[v * 3 + c] / 65535) } : bad; }
  return m || !/^\d+$/.test(t) ? bad : byPlace(p, +t);
}
const decoded = s => { try { return decodeURIComponent(s); } catch { return s; } };   // an address with a stray % sign is taken as it is
let going = 0;   // counts the calls of go(). A new choice raises it, so that an address still being opened does not change it
async function go() {
  const mine = ++going; restoring = true; clearTimeout(remember.t);
  const [key, view, ...rest] = decoded(location.hash.slice(1)).split('@'), o = Object.fromEntries((view?.includes(',') && !/=/.test(view) ? rest : [view, ...rest]).filter(Boolean).map(x => { const [k, v = ''] = x.split('='); return [k, v]; }));
  const angle = t => { const v = t?.split(',').map(Number); return [2, 3, 5].includes(v?.length) && v.every(Number.isFinite) ? v : null; }, pick = (id, v, or) => { $(id).value = [...$(id).options].some(x => x.value === v) ? v : or; };
  $('solid').checked = 'solid' in o; $('counts').checked = 'counts' in o; $('shape').value = 'hue' in o ? 'cylinder' : 'cube'; pick('back', o.back, 'dark'); pick('draw', o.draw, 'faces'); pick('mean', o.mean, '1'); $('ghost').checked = true; $('second').checked = false;
  const s = o.slice?.split(','), sure = s && s.slice(s.length === 5 ? 0 : 1).every(v => Number.isFinite(+v)); slab = sure && s.length === 3 && AXES[s[0]] ? { name: s[0], axis: AXES[s[0]], mid: +s[1], thick: +s[2] } : sure && s.length === 5 ? { name: 'view', axis: s.slice(0, 3).map(Number), mid: +s[3], thick: +s[4] } : null;
  const asked = byKey(key), it = asked ?? byKey('series/breadth-0') ?? byKey('one-offs/lock') ?? items[0], other = byKey(o.beside); $('copies').checked = 'copies' in o && !!(it.copies || other?.copies);
  $('together').checked = !('apart' in o); if (!other && two) { two.close(); two = null; }
  const n = parseFloat(o.size), ok = await open(it, angle(view) ?? Cloud.VIEWS[it.front ? 'corner 0' : 'corner'], { kept: true, size: n >= 1 && n <= 12 ? n : undefined, fit: 'fit' in o ? o.fit === '1' : undefined }); if (mine !== going) return;
  if (key && !asked) { $('note').textContent = `The address names “${key.slice(0, 60)}”, which is not in the list. ${text(it.title)} is shown instead.`; $('note').hidden = false; }
  if (ok) {
    if (other) await beside(other); if (mine !== going) return;
    if (two && angle(o.apart)) aim(two.cloud, angle(o.apart));
    if (o.parts != null && cloud.model) { const on = new Set(o.parts.split('.').filter(Boolean).map(Number)); cloud.model.forEach((_, i) => one.show(i, on.has(i))); }
    if (o.order && total()) { const [a, b, ...more] = o.order.split(','); if (+a >= 0 && +b > 0) { $('line').checked = more.includes('line'); $('ghost').checked = !more.includes('alone'); stretch(+a, +b); await settle(); } }
    const marks = []; for (const t of [o.point, o.to]) if (t) { const q = await named2(one, t).catch(() => null); if (q) marks.push(q); } if (mine !== going) return;
    if (marks.length) { one.points = marks; $('second').checked = marks.length > 1; tell(); }
    tool(o.order ? 'p-order' : slab ? 'p-slice' : o.mean || 'copies' in o ? 'p-noise' : other ? 'p-beside' : '');
  }
  restoring = false; reach(); if (!view || ok) remember();
}
fetch($('everything').href).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).then(list => {
  items = list; const nothing = ['No item fits.'], common = { unit: 'items', nothing };
  itemList = Shared.chooser($('itemlist'), { ...common, id: 'find', name: 'Items', groups: groups(), now: () => one.item?.key ?? '', label: () => one.item && text(one.item.title), go: x => choose(byKey(x.key)) });
  besideList = Shared.chooser($('itemlist2'), { ...common, id: 'find2', name: 'Items to show beside it', groups: groups(), now: () => two?.item?.key ?? '', go: x => { beside(byKey(x.key)); seen(); } });
  go(); addEventListener('hashchange', go);
  Shared.facts.then(() => { if (one.item) elsewhere(one.item); itemList.refresh(); besideList.refresh(); });
}).catch(e => { console.error(e); one.cover('The list of items could not be loaded. Check the connection.', () => location.reload()); });

// The header: the search, and on a small screen the button for it.
Shared.siteSearch($('asked').form); $('menu').onclick = () => { $('menu').ariaExpanded = document.body.classList.toggle('menu'); if (document.body.classList.contains('menu')) $('asked').focus(); };

// The four viewers know a video by the same key, for example one-offs/lock. While one is open, the header leads to the same video in the others.
{ const nav = $('site'), at = [...nav.querySelectorAll('a')], base = ['/viewer#', '/viewer#composites/', '/3d#', '/wiki/sound-viewer#'], plain = at.map(a => a.getAttribute('href'));
  const path = site.here(location), tool = ['/viewer', '/3d'].includes(path);
  const set = () => { let h = ''; try { h = decodeURIComponent(location.hash.slice(1)); } catch {}
    const lab = h.startsWith('composites'), key = h.replace(/^composites\/?/, '').split(/[@&|]/)[0], ok = tool && /^(one-offs|series|brother|brine|belt)\/[\w-]+$/.test(key);
    at.forEach((a, i) => { a.setAttribute('href', ok ? base[i] + key : plain[i]); const here = path === '/viewer' ? i === (lab ? 1 : 0) : site.here(a) === path; here ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'); }); };
  set(); addEventListener('hashchange', set); const r = history.replaceState, p = history.pushState; history.replaceState = function (...x) { r.apply(this, x); set(); }; history.pushState = function (...x) { p.apply(this, x); set(); }; }
