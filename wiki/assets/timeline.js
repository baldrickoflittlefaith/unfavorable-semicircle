// The timeline: every known upload, from years down to seconds. viewer/timeline.py makes the data and wiki/views.py hands it over. The view is in the address.
'use strict';
for (const root of document.querySelectorAll('.timeline')) (async () => {
  const num = n => n.toLocaleString('en');
  let info, bytes;
  try {
    const get = async (u, how) => { const r = await fetch(u); if (!r.ok) throw Error(r.status); return r[how](); };
    [info, bytes] = await Promise.all([get(root.dataset.list, 'json'), get(root.dataset.uploads, 'arrayBuffer')]); bytes = new Uint8Array(bytes);
  } catch { root.textContent = "The timeline didn't load. Reload the page to try again."; return; }

  const LANES = [['first', 'First channel'], ['second', 'Second channel'], ['twitter', 'Twitter'], ['stabilitory-newing', 'Stabilitory Newing'], ['ot', 'OT channel'], ['twitter2', 'Twitter, second account (disputed)'], ['third', 'Third channel (disputed)']];
  const HUES = ['#338ced', '#e76624', '#00a888', '#d28e05', '#e24d8b', '#0aac23', '#9887ef', '#eb6263'], DAY = 6, BETWEEN = 7, vague = how => how === DAY || how === BETWEEN;
  const HOW = ['the time stored with the saved file, usually within seconds of the upload', "the upload time in the community's old video database", "the tweet's own number, which holds its time", 'the time YouTube gave in December 2026', "the saved file's name, which holds the time", "the community's notes, to the minute", 'only the date is known', 'no time is known. The mark is spaced evenly between the known ones around it', 'a calculation, not a record. The number in the title was drawn from the clock and gives the moment, within about 3 seconds'];
  const START = [Date.UTC(2015, 2) / 1e3, Date.UTC(2020, 1) / 1e3], LO = Date.UTC(2015, 0) / 1e3, HI = Date.UTC(2027, 0) / 1e3, LEAST = 20, DAYS = 86400, phone = matchMedia('(max-width: 760px)');

  // Each series: numbers, times, and one byte that says how the time is known and whether the video is held. Each lane: all its uploads in order of time.
  let p = 0; const varint = () => { let r = 0, k = 1, b; do { b = bytes[p++]; r += (b & 127) * k; k *= 128; } while (b > 127); return r; }, zig = () => { const v = varint(); return v % 2 ? -(v + 1) / 2 : v / 2; };
  const all = info.series; all.forEach((s, k) => {
    p = s.at; s.k = k; s.time = new Float64Array(s.n); s.num = new Int32Array(s.n); s.state = new Uint8Array(s.n); let t = 0, n = 0;
    for (let i = 0; i < s.n; i++) { s.time[i] = t += zig(); s.num[i] = n += zig(); }
    for (let i = 0; i < s.n;) { const c = varint(), b = bytes[p++]; s.state.fill(b, i, i += c); }
  });
  const lanes = LANES.map(([id, name]) => {
    const mine = all.filter(s => s.lane === id), n = mine.reduce((a, s) => a + s.n, 0), which = new Uint8Array(n), item = new Uint32Array(n), time = new Float64Array(n); let j = 0;
    mine.forEach((s, c) => { s.hue = HUES[c % HUES.length]; for (let i = 0; i < s.n; i++, j++) { which[j] = s.k; item[j] = i; time[j] = s.time[i]; } });
    const o = new Uint32Array(n).map((_, i) => i).sort((a, b) => time[a] - time[b] || a - b);
    return { id, name, mine, time: time.map((_, i) => time[o[i]]), which: which.map((_, i) => which[o[i]]), item: item.map((_, i) => item[o[i]]) };
  });
  const KINDS = [['accounts', 'the accounts', 'Event of the accounts'], ['community', 'the community and the press', 'Event of the community or the press'], ['project', 'this project', 'Event of this project']];
  const events = info.events, off = new Set();   // off: the kinds of event not shown
  const byId = Object.fromEntries(all.map(s => [s.id, s]));
  const titleOf = (s, i) => sign(s.num[i] < 0 ? s.title : s.title + s.num[i]);
  const heldOf = (s, i) => s.state[i] & 1, howOf = (s, i) => s.state[i] >> 1;
  const spanOf = (s, i) => s.spans.find(([a, b]) => a <= i && i <= b);
  const length = s => { const [n, w] = s % 86400 === 0 ? [s / 86400, 'day'] : s % 3600 === 0 ? [s / 3600, 'hour'] : s % 60 === 0 ? [s / 60, 'minute'] : [s, 'second']; return `${num(n)} ${w}${n === 1 ? '' : 's'}`; };
  const york = t => new Date(t * 1e3).toLocaleString('en-US', { hourCycle: 'h23', timeZone: 'America/New_York', day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' }).replace(' at ', ', ');
  const date = (t, fine = 1) => new Date(t * 1e3).toLocaleString('en-US', { hourCycle: 'h23', timeZone: 'UTC', day: 'numeric', month: 'long', year: 'numeric', ...fine ? { hour: '2-digit', minute: '2-digit', ...fine > 1 ? { second: '2-digit' } : {} } : {} }).replace(' at ', ', ');

  // --- The page ---
  const canvas = make('canvas', { tabIndex: 0 }); canvas.setAttribute('role', 'application'); canvas.setAttribute('aria-label', 'Timeline of uploads. Arrow keys move, plus and minus zoom, 0 shows all twelve years. Enter selects the video nearest the middle, Shift with an arrow key the one before or after it, and Escape closes it. The tables below give the same numbers and dates.');
  const tip = make('div', { className: 't-tip', hidden: true }), stage = make('div', { className: 't-stage' }, canvas, tip), frame = make('i'), small = make('canvas'), strip = make('div', { className: 't-strip' }, small, frame), said = make('span'), only = make('button', { type: 'button', hidden: true, textContent: 'Show all series', onclick: () => { for (const b of boxes.values()) b.checked = false; pick(); } }), words = make('p', { className: 't-span' }, said, only), panel = make('div', { className: 't-panel', hidden: true }), note = make('span', { className: 'dim' });
  note.setAttribute('role', 'status'); strip.setAttribute('aria-hidden', 'true');
  const button = (text, act, label) => { const b = make('button', { type: 'button', textContent: text, onclick: act }); if (label) { b.setAttribute('aria-label', label); b.title = label; } return b; };
  const field = make('input', { type: 'search', placeholder: 'Title, number or date' }); field.setAttribute('aria-label', 'Find a video by title or number, or go to a date');
  const form = make('form', {}, field, button('Find')); form.lastChild.type = 'submit'; form.onsubmit = e => { e.preventDefault(); find(field.value); };
  const Y = (a, b) => [Date.UTC(a, 0) / 1e3, Date.UTC(b, 0) / 1e3];
  const PRESETS = [['All', ...START, 'All uploads, March 2015 to January 2020'], ['2015', ...Y(2015, 2016)], ['2016', ...Y(2016, 2017)], ['2017', ...Y(2017, 2018)], ['2018 on', ...Y(2018, 2027)]].map(([n, a, b, l]) => [button(n, () => jump(() => go(a, b)), l), a, b]);
  const bar = make('div', { className: 't-bar' }, button('−', () => zoom(2), 'Zoom out'), button('+', () => zoom(.5), 'Zoom in'), button('◀', () => pan(-.5), 'Earlier'), button('▶', () => pan(.5), 'Later'), ...PRESETS.map(p => p[0]), form, note);
  const column = make('span'), key = make('ul', { className: 't-key' }, make('li', {}, make('i', { className: 'bar' }), column), make('li', {}, make('i'), 'one video, held: opens when pressed'), make('li', {}, make('i', { className: 'out' }), 'one video or number, not held'), make('li', {}, make('i', { className: 'calc' }), 'time calculated from the title'), make('li', {}, make('i', { className: 'hatch' }), 'no exact time is known for some videos here'),
    ...KINDS.map(([id, , name]) => make('li', {}, make('i', { className: 'ev ' + id }), name[0].toLowerCase() + name.slice(1))));
  const boxes = new Map(), list = make('details', { className: 't-series' }, make('summary', { textContent: 'Choose series' }), make('p', { className: 'dim', textContent: 'Tick a channel or single series to show only those. With none checked, all are shown. The name of a series moves the drawing to it.' }), button('Show all', () => { for (const b of boxes.values()) b.checked = false; pick(); }));
  for (const l of lanes) {
    const box = make('div'), whole = make('input', { type: 'checkbox', onchange: () => { for (const s of l.mine) boxes.get(s).checked = whole.checked; pick(); } }); l.box = whole;
    for (const s of l.mine) {
      const tick = make('input', { type: 'checkbox', onchange: pick }), swatch = make('i'); swatch.style.background = s.hue; tick.setAttribute('aria-label', `Show ${s.name}`); boxes.set(s, tick);
      box.append(make('span', {}, make('label', {}, tick, swatch), button(sign(s.name), () => jump(() => { go(...around(s.first, s.last)); if (s.n === 1) choose(s, 0); reveal(stage); })), make('small', { textContent: num(s.n) })));
    }
    list.append(make('fieldset', {}, make('legend', {}, make('label', {}, whole, l.name)), box));
  }
  // The numbers and the events of the stretch on show.
  const sums = make('div'), told = make('ul', { className: 't-events' }), many = make('summary'), more = button('', () => { long = true; tally(); }); let long = false;
  const kinds = KINDS.map(([id, name]) => { const t = make('input', { type: 'checkbox', checked: true, onchange: () => { t.checked ? off.delete(id) : off.add(id); draw(); } }); return [id, t, make('label', {}, t, name)]; });
  const facts = make('details', { open: true }, make('summary', { textContent: 'Numbers for the stretch shown' }), sums, make('div', { className: 't-links' }, button('Save the list of videos (CSV)', () => save('csv')), button('Save the drawing (PNG)', () => save('png'))));
  const happened = make('details', { open: true }, many, make('div', { className: 't-links t-kinds', role: 'group' }, make('span', { className: 'dim', textContent: 'Events of:' }), ...kinds.map(k => k[2])), told, more);
  root.replaceChildren(bar, words, stage, strip, panel, key, list, facts, happened);
  const around = (a, b) => { const m = Math.max((b - a) * .06, b === a ? 1800 : 30); return [a - m, b + m]; };
  const fingers = new Map();
  let shown = null;   // null: every series
  function pick() {
    const on = [...boxes].filter(([, b]) => b.checked).map(([s]) => s); shown = on.length ? new Set(on.map(s => s.k)) : null;
    for (const l of lanes) { const n = l.mine.filter(s => boxes.get(s).checked).length; l.box.checked = n === l.mine.length; l.box.indeterminate = n > 0 && !l.box.checked; }
    sift(); count(); draw();
  }
  // What each lane shows: its uploads in order of time, and its pauses of two weeks or more.
  function sift() {
    for (const l of lanes) {
      l.show = l.mine.filter(s => !shown || shown.has(s.k)); if (l.show.length === l.mine.length) { l.t = l.time; l.w = l.which; l.i = l.item; }
      else { const o = []; l.which.forEach((k, j) => { if (shown.has(k)) o.push(j); }); l.t = Float64Array.from(o, j => l.time[j]); l.w = Uint8Array.from(o, j => l.which[j]); l.i = Uint32Array.from(o, j => l.item[j]); }
      l.pauses = []; for (let j = 1; j < l.t.length; j++) if (l.t[j] - l.t[j - 1] >= 14 * DAYS) l.pauses.push([l.t[j - 1], l.t[j]]);
    }
  }

  // --- The view ---
  let [from, to] = START, wide = 0, high = 0, picked = null, chosen = null, waiting = 0, saved = 0;   // picked: a video. chosen: an event
  const TOP = 24, FLAGS = 56;
  const go = (a, b) => { const span = clamp(b - a, LEAST, HI - LO), mid = (a + b) / 2; from = clamp(mid - span / 2, LO, HI - span); to = from + span; draw(); };
  const zoom = (k, x = .5) => { const t = from + (to - from) * x, s = clamp((to - from) * k, LEAST, HI - LO); go(t - s * x, t - s * x + s); }, pan = k => { const d = (to - from) * k; go(from + d, to + d); };
  const jump = act => { keep(); history.pushState(null, '', location.href); picked = chosen = null; panel.hidden = true; act(); draw(); };   // the Back button returns to the view before a jump
  const reveal = e => { const b = e.getBoundingClientRect(); if (b.top < 0 || b.bottom > innerHeight) e.scrollIntoView({ block: b.height > innerHeight || b.top < 0 ? 'start' : 'nearest' }); };
  const xOf = t => (t - from) / (to - from) * wide;
  const at = (a, t) => { let lo = 0, hi = a.length; while (lo < hi) { const m = lo + hi >> 1; if (a[m] < t) lo = m + 1; else hi = m; } return lo; };
  const STEPS = [1, 5, 15, 30, 60, 300, 900, 1800, 3600, 3 * 3600, 6 * 3600, 12 * 3600, DAYS, 2 * DAYS, 7 * DAYS];
  const COLUMNS = [1, 2, 5, 10, 15, 30, 60, 120, 300, 600, 900, 1800, 3600, 7200, 10800, 21600, 43200, ...[1, 2, 4, 7, 14, 28, 56, 112].map(d => d * DAYS)];   // how long one bar can last
  function ticks() {   // marks on the scale, [time, text]
    const room = 92 * (to - from) / wide, step = STEPS.find(s => s >= room), out = [];
    if (step) { const f = step < DAYS ? { hour: '2-digit', minute: '2-digit', ...step < 60 ? { second: '2-digit' } : {} } : { day: 'numeric', month: 'short' };
      for (let t = Math.ceil(from / step) * step; t < to; t += step) out.push([t, t % DAYS || step >= DAYS ? new Date(t * 1e3).toLocaleString('en-US', { hourCycle: 'h23', timeZone: 'UTC', ...f }) : new Date(t * 1e3).toLocaleString('en-US', { hourCycle: 'h23', timeZone: 'UTC', day: 'numeric', month: 'short' })]); return out; }
    const months = [1, 3, 6, 12, 24].find(m => m * 30 * DAYS >= room) ?? 24, d = new Date(from * 1e3); let m = d.getUTCFullYear() * 12 + d.getUTCMonth(); m = Math.ceil(m / months) * months;
    for (; ; m += months) { const t = Date.UTC(Math.floor(m / 12), m % 12) / 1e3; if (t >= to) break; if (t >= from) out.push([t, new Date(t * 1e3).toLocaleString('en-US', { hourCycle: 'h23', timeZone: 'UTC', ...m % 12 ? { month: 'short' } : {}, ...months < 12 && m % 12 ? {} : { year: 'numeric' } })]); }
    return out;
  }
  // A row with nothing to show is a single line, except while a finger or the mouse is dragging, so that the rows stay put.
  let tops = [], full = new Map();
  const heights = (live, LH) => { let y = TOP + FLAGS; const out = [y]; for (const l of live) { if (!fingers.size || !full.has(l)) { const any = at(l.t, to) > at(l.t, from) || l.show.some(s => s.spans.some(([, , a, b]) => b > from && a < to)); full.set(l, any); } out.push(y += full.get(l) ? LH : 26); } return out; };
  let spots = [], bars = [], flags = [];   // what can be pressed
  const draw = () => { waiting ||= requestAnimationFrame(paint); };
  function paint() {
    waiting = 0; wide = stage.clientWidth; const LH = phone.matches ? 62 : 72, dot = phone.matches ? 7 : 6, live = lanes.filter(l => l.show.length); tops = heights(live, LH); high = tops.at(-1);
    const r = Math.min(3, devicePixelRatio || 1); canvas.style.height = high + 'px'; if (canvas.width !== Math.round(wide * r) || canvas.height !== Math.round(high * r)) { canvas.width = Math.round(wide * r); canvas.height = Math.round(high * r); }
    const g = canvas.getContext('2d'); g.setTransform(r, 0, 0, r, 0, 0); g.fillStyle = '#000'; g.fillRect(0, 0, wide, high); g.font = '13px system-ui, sans-serif'; g.textBaseline = 'middle'; spots = []; bars = []; flags = [];
    const span = to - from, step = span / wide * dot, unit = COLUMNS.find(c => c >= step) ?? step, text = (s, x, y, c) => { g.fillStyle = c; g.fillText(s, x, y); };
    for (const [t, s] of ticks()) { const x = Math.round(xOf(t)) + .5; g.fillStyle = '#26262a'; g.fillRect(x, TOP, 1, high); if (x > 34) text(s, Math.min(x + 3, wide - g.measureText(s).width - 2), TOP / 2, '#a5a5a2'); }
    text('UTC', 4, TOP / 2, '#f3f3f1');
    // Events: a mark for each, and a line with a name for the main ones.
    const ev = events.filter(e => !off.has(e.kind) && e.to > from && e.from < to), main = ev.filter(e => e.main), free = [0, 0];
    for (const e of ev) {
      const x = Math.max(-9, xOf(e.from)), w = Math.max(5, Math.min(wide + 9, xOf(e.to)) - x), k = KINDS.findIndex(q => q[0] === e.kind), y = TOP + 34 + k * 7; flags.push([x, w, e, y]);
      if (k === 0) { g.fillStyle = e.main ? '#ffb13d' : '#a5a5a2'; g.fillRect(x, y, w, 5); } else { g.strokeStyle = k === 1 ? '#a5a5a2' : '#7fb2e5'; g.lineWidth = 1; g.strokeRect(Math.round(x) + .5, y + .5, Math.round(w) - 1, 4); }
      if (e === chosen) { g.strokeStyle = '#fff'; g.lineWidth = 2; g.strokeRect(x - 2, y - 2, w + 4, 9); }
    }
    for (const e of main) { const x = Math.round(xOf(e.from)); g.fillStyle = '#ffb13d55'; g.fillRect(x, TOP + 2, 1, high); const w = g.measureText(e.main).width, a = clamp(x + 4, 2, wide - w - 2), row = free.findIndex(f => a >= f); if (row >= 0) { free[row] = a + w + 10; text(e.main, a, TOP + 9 + row * 14, '#ffcb80'); } }
    live.forEach((l, row) => {
      const y0 = tops[row]; if (tops[row + 1] - y0 < LH) { g.fillStyle = '#343437'; g.fillRect(0, y0, wide, 1); g.font = '600 13px system-ui, sans-serif'; const w = g.measureText(l.name).width; text(l.name, 4, y0 + 13, '#8a8a90'); g.font = '13px system-ui, sans-serif'; const s = [`: nothing ${l.t[0] >= to ? 'yet' : l.t.at(-1) < from ? 'after ' + date(l.t.at(-1), 0) : 'in this stretch'}`, ': nothing'].find(s => w + 8 + g.measureText(s).width < wide); if (s) text(s, 4 + w, y0 + 13, '#8a8a90'); return; }
      const base = y0 + LH - 3, room = LH - 24, R = Math.floor(room / dot), mine = l.show, T = l.t;
      g.fillStyle = '#343437'; g.fillRect(0, y0, wide, 1);
      for (const s of mine) for (const [, , a, b] of s.spans) if (b > from && a < to) { const x = Math.max(0, xOf(a)), w = Math.min(wide, xOf(b)) - x; if (w < 6) continue; g.save(); g.beginPath(); g.rect(x, y0 + 19, w, LH - 21); g.clip(); g.strokeStyle = '#ffffff30'; g.lineWidth = 1; g.beginPath(); for (let q = Math.floor((x - LH) / 7) * 7; q < x + w; q += 7) { g.moveTo(q, base); g.lineTo(q + LH, base - LH); } g.stroke(); g.restore(); }
      // Squares while no column of them is too high for the row, or else bars, which last a round length of time.
      let most = 0; const end = at(T, to); for (let i = at(T, Math.floor(from / step) * step), c = NaN, n = 0; i < end && most <= R; i++) { const d = Math.floor(T[i] / step); n = d === c ? n + 1 : 1; c = d; most = Math.max(most, n); }
      const packed = most > R;
      if (packed) {
        const cols = []; most = 0; for (let i = at(T, Math.floor(from / unit) * unit); i < end;) { const c = Math.floor(T[i] / unit) * unit, j = Math.min(at(T, c + unit), T.length); cols.push([c, i, j]); most = Math.max(most, j - i); i = j; }
        const w = unit / span * wide, parts = new Uint32Array(all.length * 2);
        for (const [c, i, j] of cols) {
          const x = xOf(c), h = Math.max(4, Math.log10(1 + j - i) / Math.log10(1 + most) * room); parts.fill(0); for (let q = i; q < j; q++) parts[l.w[q] * 2 + (all[l.w[q]].state[l.i[q]] & 1)]++;
          let y = base; parts.forEach((n, q) => { if (!n) return; const e = n / (j - i) * h; g.globalAlpha = q % 2 ? 1 : .42; g.fillStyle = all[q >> 1].hue; g.fillRect(x, y - e, w - 1, e); y -= e; }); g.globalAlpha = 1; bars.push([x, base - h, w, h, i, j, l, c]);
        }
      } else for (let i = at(T, Math.floor(from / step) * step), c = NaN, k = 0; i < end; i++) {
        const d = Math.floor(T[i] / step), s = all[l.w[i]], n = l.i[i]; k = d === c ? k + 1 : 0; c = d; const x = xOf(d * step), y = base - (k + 1) * dot + 1, w = dot - 1.5;
        if (heldOf(s, n)) { g.fillStyle = s.hue; g.fillRect(x, y, w, w); if (howOf(s, n) === 8) { g.fillStyle = '#000'; g.fillRect(x + w / 2 - 1, y + w / 2 - 1, 2, 2); } } else { g.strokeStyle = s.hue; g.lineWidth = 1; g.strokeRect(x + .5, y + .5, w - 1, w - 1); } spots.push([x + dot / 2, y + dot / 2, s, n]);
      }
      for (const [a, b] of l.pauses) if (b > from && a < to) { const x = Math.max(0, xOf(a)), w = Math.min(wide, xOf(b)) - x, long = `${num(Math.round((b - a) / DAYS))} days without a known ${l.id.startsWith('twitter') ? 'post' : 'upload'}`, s = [long, `${num(Math.round((b - a) / DAYS))} days`].find(s => g.measureText(s).width < w - 16); if (s) text(s, x + (w - g.measureText(s).width) / 2, y0 + LH / 2 + 12, '#a5a5a2'); }
      // The names: the lane's, the scale, then the series that have room.
      const tall = packed ? wide > 520 ? `highest bar: ${num(most)} in ${length(unit)}` : `most: ${num(most)}` : '', tw = tall ? g.measureText(tall).width + 8 : 0; g.font = '600 13px system-ui, sans-serif'; const lw = g.measureText(l.name).width; g.fillStyle = '#000b'; g.fillRect(0, y0 + 1, lw + 10, 17); text(l.name, 4, y0 + 10, '#f3f3f1'); g.font = '13px system-ui, sans-serif'; if (tall) text(tall, wide - tw, y0 + 10, '#a5a5a2');
      const taken = [[-9, lw + 14], [wide - tw, wide + 9]], names = mine.filter(s => s.last > from && s.first < to).map(s => [s, Math.max(0, xOf(s.first)), Math.min(wide, xOf(s.last))]).sort((a, b) => b[0].n - a[0].n);
      for (const [s, a, b] of names) { const w = g.measureText(sign(s.name)).width + 14; if (w > 150) continue; for (const x of [a, lw + 18]) if (x === a || lw + 18 > a && lw + 18 + w < b) { if (x + w < wide && taken.every(([c, d]) => x + w < c || x > d)) { taken.push([x, x + w]); g.fillStyle = s.hue; g.fillRect(x, y0 + 6, 8, 8); text(sign(s.name), x + 11, y0 + 10, '#d0d0cd'); break; } } }
      if (picked && all[picked[0]].lane === l.id) { const x = xOf(all[picked[0]].time[picked[1]]); if (x > -5 && x < wide + 5) { const s = spots.find(q => q[2].k === picked[0] && q[3] === picked[1]); g.strokeStyle = '#fff'; g.lineWidth = 2; if (s) g.strokeRect(s[0] - dot / 2 - 2, s[1] - dot / 2 - 2, dot + 2.5, dot + 2.5); else { g.fillStyle = '#fff'; g.fillRect(x, y0 + 19, 1.5, LH - 21); } } }
    });
    const fine = span < 3 * 3600 ? 2 : span < 60 * DAYS ? 1 : 0; said.textContent = `${date(from, fine)} to ${date(to, fine)} UTC${shown ? ` · ${shown.size} of ${all.length} series ` : ''}`; only.hidden = !shown;
    column.textContent = `bar: all videos of ${length(unit)} together. The scale is logarithmic, and the paler part is not held`;
    for (const [b, x, y] of PRESETS) b.setAttribute('aria-pressed', Math.abs(from - x) < 1 && Math.abs(to - y) < 1);
    frame.style.left = (from - LO) / (HI - LO) * 100 + '%'; frame.style.width = span / (HI - LO) * 100 + '%';
    clearTimeout(saved); saved = setTimeout(() => { keep(); tally(); }, 250);
  }
  // One line of the table: the uploads i to j of a lane, or those of one series among them. A burst counts recorded times only, because evenly spaced ones would invent it.
  function sum(l, i, j, k = -1) {
    const r = { n: 0, held: 0, posted: 0, none: 0, first: null, last: null, burst: 0, pause: 0 }, recent = []; let head = 0;
    for (; i < j; i++) {
      if (k >= 0 && l.w[i] !== k) continue; const b = all[l.w[i]].state[l.i[i]], how = b >> 1, t = l.t[i]; r.n++; b & 1 ? r.held++ : how === BETWEEN ? r.none++ : r.posted++;
      if (r.last) r.pause = Math.max(r.pause, t - r.last[0]); r.last = [t, how]; r.first ??= r.last;
      if (!vague(how)) { recent.push(t); while (t - recent[head] >= 3600) head++; r.burst = Math.max(r.burst, recent.length - head); }
    }
    return r;
  }
  function tally() {
    const rows = [], cell = (h, v) => { const c = make('td', {}, v); if (h) c.dataset.h = h; return c; }, HEADS = ['Channel or series', 'Numbers', 'Held separately', 'Not held, time known', 'Not held, no time known', 'First', 'Last', 'Most in one hour', 'Longest pause'];
    const when = ([t, how]) => (vague(how) ? 'about ' : '') + date(t, vague(how) ? 0 : 1), pause = s => s >= 2 * DAYS ? length(Math.round(s / DAYS) * DAYS) : s >= 7200 ? length(Math.floor(s / 3600) * 3600) : s >= 120 ? length(Math.floor(s / 60) * 60) : length(Math.round(s));
    const line = (name, r, sub) => make('tr', { className: sub ? 'sub' : '' }, cell('', name), ...[num(r.n), num(r.held), num(r.posted), num(r.none), when(r.first), when(r.last), r.burst ? num(r.burst) : 'not known', r.n > 1 ? pause(r.pause) : 'none'].map((v, q) => cell(HEADS[q + 1], v)));
    const here = lanes.map(l => [l, at(l.t, from), at(l.t, to)]).filter(([, i, j]) => j > i), present = new Map(here.map(([l, i, j]) => [l, l.show.filter(s => at(s.sorted ??= s.time.slice().sort(), to) > at(s.sorted, from))])), detail = [...present.values()].flat().length <= 12;
    const total = { n: 0, held: 0 };
    for (const [l, i, j] of here) { const r = sum(l, i, j); total.n += r.n; total.held += r.held; rows.push(line(l.name, r)); if (detail && present.get(l).length > 1) for (const s of present.get(l)) rows.push(line(sign(s.name), sum(l, i, j, s.k), true)); }
    sums.replaceChildren(make('p', { textContent: rows.length ? `${num(total.n)} numbers: ${num(total.held)} held as separate videos, ${num(total.n - total.held)} not held.` : 'No upload is known in this stretch.' }), ...rows.length ? [make('table', { className: 'stack' }, make('thead', {}, make('tr', {}, ...HEADS.map(h => make('th', { textContent: h })))), make('tbody', {}, ...rows))] : []);
    const ev = events.filter(e => e.to > from && e.from < to), on = ev.filter(e => !off.has(e.kind)); for (const [id, t] of kinds) t.checked = !off.has(id);
    many.textContent = `Events in the stretch shown (${on.length === ev.length ? num(ev.length) : `${num(on.length)} of ${num(ev.length)}`})`; const some = long ? on : on.slice(0, 10);
    told.replaceChildren(...some.map(e => { const words = make('span', { innerHTML: e.html }), b = button(e.when, () => jump(() => { event([e], true); reveal(stage); })); b.setAttribute('aria-current', e === chosen); return make('li', {}, b, e.kind === 'accounts' ? '' : make('small', { textContent: e.kind === 'project' ? 'This project' : 'Community' }), words); }));
    more.hidden = on.length <= some.length; more.textContent = `Show all ${num(on.length)}`;
  }
  function save(kind) {
    const send = (blob, end) => { const a = make('a', { href: URL.createObjectURL(blob), download: `unfavorable-semicircle-${stamp(from)}-to-${stamp(to)}.${end}`.replaceAll(':', '') }); a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 60000); };
    if (kind === 'png') { canvas.toBlob(b => send(b, 'png')); return; }
    const iso = t => new Date(t * 1e3).toISOString().slice(0, 19) + 'Z', q = v => /[",]/.test(v) ? `"${v.replaceAll('"', '""')}"` : v, out = ['channel,series,title,time_utc,earliest_utc,latest_utc,time_known_from,held'], SHORT = ['file', 'database', 'tweet', 'youtube', 'file name', 'reported', 'date only', 'none', 'calculated from title'];
    for (const l of lanes) for (let j = at(l.t, from), e = at(l.t, to); j < e; j++) { const s = all[l.w[j]], i = l.i[j], how = howOf(s, i), span = vague(how) && spanOf(s, i); out.push([q(l.name), q(s.name), q(s.num[i] < 0 ? s.title : s.title + s.num[i]), span ? '' : iso(l.t[j]), span ? iso(span[2]) : '', span ? iso(span[3]) : '', SHORT[how], heldOf(s, i) ? 'yes' : 'no'].join()); }
    send(new Blob(['\uFEFF' + out.join('\n') + '\n'], { type: 'text/csv' }), 'csv');
  }
  function count() {   // the strip: every upload, all lanes together
    const w = small.width = strip.clientWidth, h = small.height = 44, a = new Uint32Array(w); for (const s of all) if (!shown || shown.has(s.k)) for (const t of s.time) a[Math.min(w - 1, Math.floor((t - LO) / (HI - LO) * w))]++;
    const g = small.getContext('2d'), top = Math.log(1 + Math.max(...a)); g.clearRect(0, 0, w, h); g.fillStyle = '#77777c'; a.forEach((n, x) => { if (n) { const y = Math.max(2, Math.log(1 + n) / top * 28); g.fillRect(x, h - y, 1, y); } });
    g.font = '12px system-ui, sans-serif'; g.fillStyle = '#a5a5a2'; for (let y = 2015; y < 2027; y += w < 500 ? 2 : 1) g.fillText(y, (Date.UTC(y, 0) / 1e3 - LO) / (HI - LO) * w + 2, 11);
  }

  // --- The address: #2016-02-25T15:00/2016-02-25T19:00&only=brill,lock&at=brill:40220. Also channel=twitter, hide=community and event=2016-02-25 ---
  const stamp = t => { const s = new Date(t * 1e3).toISOString().slice(0, 19); const whole = k => !(Math.round(from) % k || Math.round(to) % k); return to - from > 90 * DAYS || whole(DAYS) ? s.slice(0, 10) : to - from > 3600 || whole(60) ? s.slice(0, 16) : s; };
  const season = s => s.clips?.[0] === 'original-series', rank = (s, i) => { let q = 0; for (let k = 0; k < i; k++) q += heldOf(s, k); return q; };
  const byPlace = (s, n) => { if (n === 'missing') return s.state.findIndex(b => !(b & 1)); let q = +n; for (let i = 0; i < s.n; i++) if (heldOf(s, i) && q-- === 0) return i; return -1; };
  const placeOf = (s, i) => s.n === 1 ? s.id : `${s.id}:${!season(s) ? s.num[i] : heldOf(s, i) ? rank(s, i) : 'missing'}`;   // a season's numbers repeat, so it goes by place among the clips held
  let own = '', still = '';   // own: the address this page wrote. still: the view as it was opened, which is not written until it changes
  const view = () => {
    const whole = shown ? lanes.filter(l => l.show.length === l.mine.length) : [], rest = shown ? [...shown].filter(k => !whole.some(l => l.id === all[k].lane)) : [];
    return `#${stamp(from)}/${stamp(to)}` + (whole.length ? '&channel=' + whole.map(l => l.id).join(',') : '') + (rest.length ? '&only=' + rest.map(k => all[k].id).join(',') : '') + (off.size ? '&hide=' + [...off].join(',') : '') + (picked ? '&at=' + placeOf(all[picked[0]], picked[1]) : '') + (chosen ? '&event=' + chosen.id : '');
  };
  const keep = () => { const v = view(); if (v === still) return; still = ''; own = v; if (location.hash !== own) history.replaceState(null, '', own); };
  const heading = () => { let id = ''; try { id = decodeURIComponent(location.hash.slice(1)); } catch {} return id && document.getElementById(id); };
  function read() {
    let h = ''; try { h = decodeURIComponent(location.hash.slice(1)); } catch {} if (heading()) h = '';
    const [, a, b] = h.match(/^([\dT:-]+)\/([\dT:-]+)/) ?? [], more = new URLSearchParams(h.replace(/^[^&=]*&/, '')), named = key => (more.get(key) ?? '').split(',').filter(Boolean);
    const lane = named('channel'), ids = named('only'), on = all.filter(s => ids.includes(s.id) || lane.includes(s.lane)), [id, n] = (more.get('at') ?? '').split(':'), s = byId[id], e = events.find(e => e.id === more.get('event'));
    for (const [s, box] of boxes) box.checked = on.includes(s); off.clear(); for (const [k] of KINDS) if (named('hide').includes(k)) off.add(k);
    picked = chosen = null; panel.hidden = true; [from, to] = START; pick();
    const time = s => Date.parse((s.length < 11 ? s + 'T00:00' : s) + 'Z') / 1e3, t = a && [time(a), time(b)], good = t && t[1] > t[0], i = !s ? -1 : s.n === 1 ? 0 : season(s) ? byPlace(s, n) : s.num.indexOf(+n), video = s && i >= 0 && i < s.n;
    if (good) go(...t); else if (!s && !e && on.length) go(...around(Math.min(...on.map(s => s.first)), Math.max(...on.map(s => s.last))));
    if (video) choose(s, i, !good); else if (e) event([e], !good);
    note.textContent = h && ((a && !good) || (id && !video) || (more.get('event') && !e) || ids.some(k => !byId[k]) || lane.some(k => !lanes.some(l => l.id === k)) || !(a || id || e || on.length || off.size)) ? 'Part of this address names no known time, video or series.' : '';
    still = view(); own = location.hash;
  }
  addEventListener('hashchange', () => { if (location.hash === own || heading()) return; read(); reveal(stage); });

  // --- One video ---
  const lists = {}, listOf = u => lists[u] ??= fetch(u).then(r => { if (!r.ok) throw Error(r.status); return r.json(); }).catch(e => { delete lists[u]; throw e; });
  async function choose(s, i, move) {
    picked = [s.k, i]; chosen = null; const t = s.time[i], how = howOf(s, i), held = heldOf(s, i), lane = lanes.find(l => l.id === s.lane), span = spanOf(s, i);
    if (move || t < from || t > to) { const w = move ? vague(how) ? Math.max(6 * 3600, (span[3] - span[2]) * 1.2) : 900 : to - from; go(t - w / 2, t + w / 2); } else draw();
    const when = vague(how) ? make('p', {}, how === DAY ? `Posted on or about ${date((span[2] + span[3]) / 2 - 4 * 3600, 0)}: ` : 'Posted ', `between ${date(span[2])} and ${date(span[3])} UTC. Known from: ${HOW[how]}.`) : make('p', {}, make('b', { textContent: `${how === 5 ? 'About ' : how === 8 ? 'Calculated: ' : ''}${date(t, how === 5 ? 1 : 2)} UTC` }), ` (${york(t)} in New York). Known from: ${HOW[how]}.`);
    const links = make('div', { className: 't-links' }), video = make('div'), step = d => { let q = at(lane.t, t); while (lane.t[q] === t && !(lane.w[q] === s.k && lane.i[q] === i)) q++; q += d; if (q >= 0 && q < lane.t.length) choose(all[lane.w[q]], lane.i[q]); }; next = step;
    panel.replaceChildren(shut(), make('h3', { textContent: titleOf(s, i) }), make('p', { className: 'dim', textContent: `${lane.name}, ${sign(s.name)}${s.n > 1 ? `, ${num(i + 1)} of ${num(s.n)}` : ''}` }), when, ...held ? [] : [make('p', { textContent: s.id === 'depth' ? 'The separate clip is not held. The first 6,621 survive joined in one video; see the article.' : how === BETWEEN ? 'Not held. The number is missing: the video was lost, or it was never posted.' : 'Not held: the video was posted, and no copy is known.' })], video, links); panel.hidden = false;
    const key = held && (s.key ?? s.keys?.replace('{}', s.num[i]));
    if (key) links.append(make('a', { href: '/viewer#' + key, textContent: 'Open in the player' }));
    if (held && s.clips) links.append(button('Play', async e => {
      e.target.disabled = true; let part = s.clips[1], n = s.num[i], q; if (s.id === 'brill') part = n === 37067 ? '37067' : String(Math.floor(n / 5000));
      try { const l = await listOf(info.parts[s.clips[0]][part]); if (!e.target.isConnected) return; q = season(s) ? rank(s, i) : l.n.indexOf(n); if (l.n[q] !== n) throw Error('no clip'); const v = make('video', { controls: true, autoplay: !l.f, playsInline: true, src: l.base + (l.counted ? q : n) + l.end }); video.replaceChildren(...l.f ? [make('p', { textContent: 'Warning: flashing picture' })] : [], v); e.target.remove(); reveal(panel); } catch { note.textContent = 'This clip did not load.'; e.target.disabled = false; }
    }));
    if (s.clips && held) links.append(make('a', { href: `/wiki/clip-wall#${s.id}&at=${season(s) ? rank(s, i) : s.num[i]}`, textContent: 'On the wall of clips' }));
    links.append(make('a', { href: `/wiki/${s.page}`, textContent: `Article: ${info.titles[s.page] ?? s.page}` }), button('◀', () => step(-1), 'The one before'), button('▶', () => step(1), 'The one after'), button('Zoom to it', () => jump(() => choose(s, i, true))));
  }
  let next = () => {};   // to the video or event before or after the one selected
  function close() { picked = chosen = null; panel.hidden = true; panel.replaceChildren(); draw(); }
  const shut = () => { const b = button('×', () => { close(); canvas.focus({ preventScroll: true }); }, 'Close'); b.className = 't-shut'; return b; };
  function event(list, move) {
    picked = null; chosen = list.length === 1 ? list[0] : null; const e = chosen; panel.hidden = false;
    panel.replaceChildren(shut(), ...list.flatMap(e => [make('h3', {}, list.length > 1 ? button(e.when, () => event([e])) : e.when), make('p', { className: 'dim', textContent: KINDS.find(k => k[0] === e.kind)[2] }), make('p', { innerHTML: e.html })]));
    if (!e) { next = () => {}; draw(); return; }
    next = d => { let q = events.indexOf(e) + d; while (events[q] && off.has(events[q].kind)) q += d; if (events[q]) event([events[q]]); };
    panel.append(make('div', { className: 't-links' }, make('a', { href: '/wiki/timeline#' + e.id, textContent: 'In the written timeline' }), button('◀', () => next(-1), 'The event before'), button('▶', () => next(1), 'The event after'), button('Zoom to it', () => jump(() => event([e], true)))));
    const m = Math.max(DAYS, (e.to - e.from) * .5); if (move) go(e.from - m, e.to + m); else if (e.to <= from || e.from >= to) { const w = (to - from) / 2, c = (e.from + e.to) / 2; go(c - w, c + w); } else draw();
  }
  let last = '', turn = 0;
  function find(q) {
    const day = q.trim().match(/^(\d{4}-\d\d)(-\d\d)?(?:[T ](\d\d:\d\d))?$/), words = !day && /^\d{1,2} [a-z]{3,9} \d{4}$/i.test(q.trim()) && Date.parse(q + ' UTC') / 1e3;
    if (day || words) { const t = words || Date.parse(`${day[1]}${day[2] ?? '-01'}T${day[3] ?? '00:00'}Z`) / 1e3, w = day?.[3] ? 3600 : day && !day[2] ? Date.UTC(+day[1].slice(0, 4), +day[1].slice(5)) / 1e3 - t : DAYS; if (!(t >= LO && t < HI)) { note.textContent = 'The dates run from 2015 to 2026.'; return; } note.textContent = ''; jump(() => day?.[3] ? go(t - w / 2, t + w / 2) : go(t, t + w)); return; }
    q = q.replace(/[♐⊕\uFE0E\uFE0F]/gu, '').replace(/_/g, ' ').trim().toUpperCase(); if (!q) return; turn = q === last ? turn + 1 : 0; last = q;
    const hits = [], m = q.match(/^(.*?)\s*(\d+)$/), plain = s => s.replace(/[♐⊕\uFE0E]/gu, '').replace(/_/g, ' ').trim().toUpperCase();
    for (const s of all) { if (s.n === 1) { if (plain(s.title) === q || plain(s.name) === q) hits.push([s, 0]); } else if (m && plain(s.title) === m[1]) for (let i = 0; i < s.n; i++) { if (s.num[i] === +m[2]) hits.push([s, i]); } }
    if (hits.length) { const [s, i] = hits[turn % hits.length]; note.textContent = hits.length > 1 ? `${turn % hits.length + 1} of ${hits.length}. Press Find again for the next` : ''; jump(() => choose(s, i, true)); return; }
    const s = all.find(s => plain(s.name) === q || plain(s.title) === q || s.name.toUpperCase().startsWith(q)); if (s) { note.textContent = `${sign(s.name)}: ${num(s.n)}`; jump(() => go(...around(s.first, s.last))); } else note.textContent = 'No video, series or date was found for this text.';
  }

  // --- Mouse, touch and keys ---
  const hit = (x, y, reach) => {
    if (y < TOP + FLAGS) { const near = flags.filter(([a, w]) => x > a - reach && x < a + w + reach), row = reach < 12 && near.filter(f => y > f[3] - 2 && y < f[3] + 6), f = row && row.length ? row : near; return f.length ? { events: f.map(e => e[2]) } : null; }
    let best = null, d = reach * reach; for (const s of spots) { const e = (s[0] - x) ** 2 + (s[1] - y) ** 2; if (e < d) { d = e; best = s; } } if (best) return { s: best[2], i: best[3] };
    const lane = bars.filter(b => y > b[1] - 60 && y <= b[1] + b[3] + 3 && Math.abs(b[0] + b[2] / 2 - x) < reach).sort((a, b) => Math.abs(a[0] + a[2] / 2 - x) - Math.abs(b[0] + b[2] / 2 - x)); return lane.length ? { bar: lane[0] } : null;
  };
  const press = h => { if (!h) return; if (h.events) event(h.events); else if (h.s) choose(h.s, h.i); else { const [, , w, , i, j, l, t] = h.bar, u = w / wide * (to - from); if (j - i === 1) choose(all[l.w[i]], l.i[i]); else { jump(() => go(t - u * 6, t + u * 7)); return; } } reveal(panel); };
  const tell = (h, x, y) => {
    if (!h) { tip.hidden = true; return; } let s;
    if (h.events) s = h.events.slice(0, 3).map(e => `${e.when}${e.main ? ': ' + e.main : ''}`).join('\n') + (h.events.length > 3 ? `\nand ${h.events.length - 3} more` : ''); else if (h.s) s = `${titleOf(h.s, h.i)}\n${vague(howOf(h.s, h.i)) ? 'about ' + date(h.s.time[h.i], 0) : date(h.s.time[h.i], 2)}${howOf(h.s, h.i) === 8 ? ', calculated' : ''}${heldOf(h.s, h.i) ? '' : '\nnot held'}`;
    else { const [, , w, , i, j, l, t] = h.bar, u = Math.round(w / wide * (to - from)), c = new Map(); let held = 0; for (let q = i; q < j; q++) { c.set(l.w[q], (c.get(l.w[q]) ?? 0) + 1); held += heldOf(all[l.w[q]], l.i[q]); } s = `${num(j - i)} in ${length(u)} from ${date(t, u < DAYS ? 1 : 0)}\n${num(held)} held, ${num(j - i - held)} not held\n` + [...c].sort((a, b) => b[1] - a[1]).slice(0, 4).map(([k, n]) => `${sign(all[k].name)}: ${num(n)}`).join('\n') + (c.size > 4 ? `\nand ${c.size - 4} more series` : ''); }
    tip.style.whiteSpace = 'pre-line'; tip.textContent = s; tip.hidden = false; tip.style.left = clamp(x + 14, 0, wide - tip.offsetWidth) + 'px'; tip.style.top = (y + 18 + tip.offsetHeight > high ? Math.max(0, y - tip.offsetHeight - 10) : y + 18) + 'px';
  };
  let moved = 0, pinch = null; const spot = e => { const b = canvas.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top]; };
  canvas.onpointerdown = e => { if (e.button) return; canvas.setPointerCapture(e.pointerId); fingers.set(e.pointerId, spot(e)); if (fingers.size === 1) moved = 0; pinch = null; tip.hidden = true; };
  canvas.onpointermove = e => {
    const [x, y] = spot(e), was = fingers.get(e.pointerId); if (!was) { if (e.pointerType === 'mouse') { const h = hit(x, y, 9); stage.classList.toggle('over', !!h); tell(h, x, y); } return; }
    fingers.set(e.pointerId, [x, y]); moved += Math.abs(x - was[0]) + Math.abs(y - was[1]);
    if (fingers.size === 2) { const [a, b] = [...fingers.values()].map(f => f[0]), d = Math.max(20, Math.abs(a - b)), m = (a + b) / 2; if (pinch) { const t = from + (to - from) * pinch.m / wide, s = clamp((to - from) * pinch.d / d, LEAST, HI - LO); go(t - s * m / wide, t - s * m / wide + s); } pinch = { d, m }; moved = 99; }
    else if (moved > 5) { stage.classList.add('drag'); const d = (was[0] - x) / wide * (to - from); go(from + d, to + d); }
  };
  canvas.onpointerup = canvas.onpointercancel = e => { const f = fingers.get(e.pointerId); fingers.delete(e.pointerId); pinch = null; stage.classList.remove('drag'); if (!fingers.size) draw(); if (f && e.type === 'pointerup' && moved <= 5 && !fingers.size) press(hit(...f, e.pointerType === 'mouse' ? 9 : 18)); };
  canvas.onpointerleave = () => { tip.hidden = true; };
  // The wheel scrolls the page until the drawing has been pressed, so that a reader passing by is not caught. A pinch on a trackpad comes as a wheel with Ctrl, or in Safari as a gesture.
  let hint = 0;
  canvas.addEventListener('wheel', e => {
    const k = e.deltaMode ? 30 : 1, sideways = e.shiftKey || Math.abs(e.deltaX) > Math.abs(e.deltaY), forced = e.ctrlKey || e.metaKey;
    if (!sideways && !forced && document.activeElement !== canvas) { const [x, y] = spot(e); tip.textContent = 'To zoom with the wheel, press the drawing first, or hold Ctrl or ⌘'; tip.hidden = false; tip.style.left = clamp(x + 14, 0, wide - tip.offsetWidth) + 'px'; tip.style.top = clamp(y + 18, 0, high - tip.offsetHeight) + 'px'; clearTimeout(hint); hint = setTimeout(() => { tip.hidden = true; }, 1500); return; }
    if (!sideways && !forced && e.deltaY > 0 && to - from >= HI - LO) return;
    e.preventDefault(); tip.hidden = true; if (sideways) pan((e.deltaX || e.deltaY) * k / wide); else zoom(Math.exp(clamp(e.deltaY * k * (e.ctrlKey && Math.abs(e.deltaY) < 50 ? 4 : 1), -150, 150) / 400), spot(e)[0] / wide);
  }, { passive: false });
  let scale = 1; canvas.addEventListener('gesturestart', e => { e.preventDefault(); scale = 1; }); canvas.addEventListener('gesturechange', e => { e.preventDefault(); if (!fingers.size && e.scale > 0) { zoom(scale / e.scale, spot(e)[0] / wide); scale = e.scale; } });
  const middle = () => { const m = (from + to) / 2; let best = null; for (const l of lanes) for (const i of [at(l.t, m) - 1, at(l.t, m)]) if (l.t[i] >= from && l.t[i] < to && (!best || Math.abs(l.t[i] - m) < Math.abs(best[0].t[best[1]] - m))) best = [l, i]; if (best) { choose(all[best[0].w[best[1]]], best[0].i[best[1]]); reveal(panel); } };
  root.addEventListener('keydown', e => { if (e.key === 'Escape' && !panel.hidden && e.target !== field) { close(); canvas.focus({ preventScroll: true }); } });
  canvas.onkeydown = e => { const side = { ArrowLeft: -1, ArrowRight: 1 }[e.key], act = side ? () => e.shiftKey && !panel.hidden ? next(side) : pan(side * .2) : { '+': () => zoom(.6), '=': () => zoom(.6), '-': () => zoom(1 / .6), 0: () => go(LO, HI), Enter: middle }[e.key]; if (act && !e.ctrlKey && !e.metaKey && !e.altKey) { e.preventDefault(); act(); } };
  const slide = e => { const b = strip.getBoundingClientRect(), t = LO + (e.clientX - b.left) / b.width * (HI - LO), s = to - from; go(t - s / 2, t + s / 2); };
  strip.onpointerdown = e => { strip.setPointerCapture(e.pointerId); slide(e); strip.onpointermove = slide; }; strip.onpointerup = strip.onpointercancel = () => { strip.onpointermove = null; };
  let size = 0; new ResizeObserver(() => { if (stage.clientWidth !== size) { size = stage.clientWidth; count(); draw(); } }).observe(stage);
  read(); root.dataset.ready = '1';
  // A link to a view leads to the drawing, not to the top of the page. After Back or Reload the browser keeps its own place.
  if (location.hash && !heading() && performance.getEntriesByType('navigation')[0]?.type === 'navigate') bar.scrollIntoView();
})();
