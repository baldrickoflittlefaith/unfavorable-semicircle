// The wall of clips: every short clip held, one square each, in rows of any width. viewer/timeline.py and viewer/wall.py make the data and wiki/views.py hands it over. The view is in the address.
'use strict';
for (const root of document.querySelectorAll('.clipwall')) (async () => {
  const num = n => n.toLocaleString('en');
  const get = async (u, how) => { const r = await fetch(u); if (!r.ok) throw Error(r.status); return r[how](); };
  let info, colour;
  try { [info, colour] = await Promise.all([get(root.dataset.list, 'json'), get(root.dataset.colours, 'arrayBuffer')]); colour = new Uint8Array(colour); }
  catch { root.textContent = "The wall didn't load. Reload the page to try again."; return; }
  const walls = info.walls, SIZES = [.25, .5, 1, 2, 3, 4, 6, 8, 12, 16, 25, 50], HEAD = 30, PICTURES = 12, LETTERS = 16;   // from PICTURES pixels up a square shows the clip's own picture, from LETTERS up there is room for its character
  const season = w => w.id.startsWith('season'), YOUTUBE = w => season(w) || w.id.startsWith('brill');
  let sum = 0;
  for (const w of walls) {   // held[cell]: which clip of the section it is, or -1
    w.start = sum; w.held = new Int32Array(w.n).fill(-1); let h = 0; for (const [a, c] of w.runs) for (let i = a; i < a + c; i++) w.held[i] = h++; w.count = h; sum += h;
    w.cells = new Int32Array(h); w.held.forEach((q, i) => { if (q >= 0) w.cells[q] = i; });
  }

  // --- Data fetched when it is needed ---
  const lists = {}, asking = {}, sheets = {};
  const askList = (name, part) => { const k = name + '/' + part, u = info.parts[name]?.[part]; return asking[k] ??= u ? get(u, 'json').then(l => { l.where = new Map(l.n.map((n, i) => [n, i])); lists[k] = l; draw(); return l; }).catch(e => { setTimeout(() => delete asking[k], 3000); throw e; }) : Promise.reject(Error('no list')); };
  const list = (name, part) => { const l = lists[name + '/' + part]; if (!l) askList(name, part).then(() => { if (cursor && !picked) tell(cursor); }, () => {}); return l; };
  const partOf = (w, i) => { const n = w.first + i; return w.clips[1] ?? (n === 37067 ? '37067' : String(Math.floor(n / 5000))); };
  const placeIn = (w, i, l) => w.first === undefined ? w.order ? w.order[w.held[i]] : w.held[i] : l.where.get(w.first + i);
  const clipOf = (w, i) => { const l = list(w.clips[0], partOf(w, i)); if (!l) return null; const at = placeIn(w, i, l); return at === undefined ? null : { l, at, n: l.n[at] }; };
  const allLists = w => Promise.all((w.clips[1] === null ? [...new Set([...w.cells].map(i => partOf(w, i)))] : [w.clips[1]]).map(p => askList(w.clips[0], p)));
  const picture = l => { if (!l.sheet) return null; const [u] = l.sheet; if (!sheets[u]) { const im = sheets[u] = new Image(); im.onload = draw; im.src = u; } return sheets[u].complete && sheets[u].naturalWidth ? sheets[u] : null; };
  const once = f => { let p; return () => p ??= f().catch(e => { p = null; throw e; }); };
  const getTimes = once(async () => {   // when each clip was posted, and how that is known
    const b = new Uint8Array(await get(info.more.times, 'arrayBuffer')); let p = 0; const varint = () => { let r = 0, k = 1, c; do { c = b[p++]; r += (c & 127) * k; k *= 128; } while (c > 127); return r; };
    for (const w of walls) { const time = new Float64Array(w.n), how = new Uint8Array(w.n); let t = 0; for (let i = 0; i < w.n; i++) { const v = varint(); time[i] = t += v % 2 ? -(v + 1) / 2 : v / 2; } for (let i = 0; i < w.n;) { const c = varint(); how.fill(b[p++], i, i += c); } w.time = time; w.how_ = how; }
  });
  let dots = null; const getDots = once(async () => { dots = new Uint8Array(await get(info.more.dots, 'arrayBuffer')); });
  let made = null; const getMade = once(async () => {   // BRILL clips not held whose frames stand in longer videos: number -> colour, source, dots
    const v = new DataView(await get(info.more.made, 'arrayBuffer')), m = new Map(); for (let p = 0; p < v.byteLength;) { const n = v.getUint16(p, true), c = { rgb: [v.getUint8(p + 2), v.getUint8(p + 3), v.getUint8(p + 4)], from: v.getUint8(p + 5), dots: [] }; let k = v.getUint8(p + 6); p += 7; for (; k--; p += 4) c.dots.push([v.getUint16(p, true), v.getInt16(p + 2, true)]); m.set(n, c); } made = m;
  });
  const names = {}, getNames = w => names[w.id] ??= w.ids ? get(w.ids, 'text').catch(e => { delete names[w.id]; throw e; }) : Promise.resolve('');
  // The characters of clips that are not held, calculated from the random number generator that selected them: one sign for each number, or for each place on 10 April.
  const said = {}, getSaid = w => said[w.id] ??= w.said ? get(w.said, 'text').then(t => { w.calc = t.trim(); draw(); }).catch(e => { delete said[w.id]; throw e; }) : Promise.resolve();
  const calculated = (w, i) => { if (!w.said || w.held[i] >= 0) return ''; if (w.calc === undefined) getSaid(w).then(() => { if (cursor) tell(cursor); }, () => {}); return w.calc?.[i] ?? ''; };
  const madeOf = (w, i) => w.made && w.held[i] < 0 ? made?.get(i) : undefined;

  // --- The page ---
  const button = (text, act, label) => { const b = make('button', { type: 'button', textContent: text, onclick: act }); if (label) { b.setAttribute('aria-label', label); b.title = label; } return b; };
  const option = (value, textContent) => make('option', { value, textContent }), group = (label, ws) => make('optgroup', { label }, ...ws.map(w => option(w.id, `${w.name} (${num(w.count)})`)));
  const originals = walls.filter(season), brills = walls.filter(w => w.id.startsWith('brill')), tweets = walls.filter(w => !YOUTUBE(w)), count = ws => num(ws.reduce((a, w) => a + w.count, 0));
  const which = make('select', {}, option('', `Everything (${num(sum)})`), option('original', `Original series, all seasons (${count(originals)})`), option('twitter', `Twitter, every series (${count(tweets)})`), group('YouTube, original series', originals), group('YouTube, BRILL', brills), group('Twitter', tweets));
  const number = make('input', { type: 'number', min: 1, max: 1200, inputMode: 'numeric' }), slide = make('input', { type: 'range', min: 2, max: 300 }), best = button('', () => { width = shown[0].width; refit(); }), order = make('select'); slide.setAttribute('aria-label', 'Clips in a row, slider');
  const tick = (text, act) => { const box = make('input', { type: 'checkbox', onchange: act }); return [box, make('label', {}, box, text)]; };
  const [gaps, gapsL] = tick('Space for missing numbers', () => layout()), [fill, fillL] = tick('Show lost BRILL clips from longer videos', () => refill()), [letters, lettersL] = tick('Characters on the squares', () => { if (letters.checked && cell < LETTERS) zoomTo(25); else draw(); }); gaps.checked = true;
  const known = make('p', { className: 'c-note dim' }), links = make('p', { className: 'c-links' }), note = make('p', { className: 'c-note dim', hidden: true });
  const field = make('input', { type: 'search', placeholder: 'Number, title or YouTube address' }), finding = make('span', { className: 'dim' }), form = make('form', { className: 'c-find' }, field, make('button', { type: 'submit', textContent: 'Find' }), finding); field.setAttribute('aria-label', 'Find a clip by number, title or YouTube address'); finding.setAttribute('role', 'status');
  const letter = make('select', { onchange: () => sift() }, option('', 'any'), ...[...'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'].map(c => option(c, c)), option('*', 'other sounds'), option('-', 'silence or not known')), DOTS = { '': [0, 255], 0: [0, 0], 1: [1, 1], '2-5': [2, 5], '6-10': [6, 10], '11-': [11, 254] };
  const spots = make('select', { onchange: () => sift() }, option('', 'any'), option('0', 'none found'), option('1', '1'), option('2-5', '2 to 5'), option('6-10', '6 to 10'), option('11-', '11 or more')), [hue, hueL] = tick('Near this color', () => sift()), tone = make('input', { type: 'color', value: '#ffffff', oninput: () => { hue.checked = true; sift(); } }), near = make('input', { type: 'range', min: 4, max: 100, value: 32, oninput: () => { if (hue.checked) sift(); } }); tone.setAttribute('aria-label', 'Color'); near.setAttribute('aria-label', 'How far a color may differ');
  const total = make('span', { className: 'dim' }); total.setAttribute('role', 'status'); const earlier = button('◀', () => seek(-1), 'Previous match'), later = button('▶', () => seek(1), 'Next match'), filters = make('details', {}, make('summary', { textContent: 'Highlight clips, and other options' }), make('div', { className: 'c-bar' }, gapsL, lettersL), make('div', { className: 'c-bar' }, 'Highlight:', make('label', {}, 'Character', letter), make('label', {}, 'Dots', spots), hueL, tone, make('label', {}, 'closer', near, 'wider')), make('div', { className: 'c-bar' }, earlier, later, button('Clear', () => { clearSift(); sift(); }), total));
  const canvas = make('canvas'), space = make('div', { className: 'c-room' }), view = make('div', { className: 'c-view', tabIndex: 0 }, space, canvas), tip = make('p', { className: 'c-tip dim' }), panel = make('div', { className: 'c-panel', hidden: true });
  view.setAttribute('role', 'application'); view.setAttribute('aria-label', 'The wall. Arrow keys choose a clip, Enter plays it, plus and minus change the size of the squares.'); tip.setAttribute('role', 'status');
  const whole = button('Fill the window', () => full(!root.classList.contains('c-full'))), full = on => { if (root.classList.contains('c-full') === on) return; root.classList.toggle('c-full', on); document.documentElement.style.overflow = on ? 'hidden' : ''; whole.textContent = on ? 'Back to the page' : 'Fill the window'; refit(); if (picked) show(picked.w, picked.i, true); };
  const orderL = make('label', {}, 'Order', order), madeKey = make('li', {}, make('i', { className: 'c-made' }), 'lost clip, color taken from a longer video');
  const empty = make('span');
  root.replaceChildren(make('div', { className: 'c-bar' }, make('label', { className: 'c-wide' }, 'Show', which), orderL, make('span', { className: 'c-row' }, make('label', {}, 'Clips in a row', number), slide), best), known,
    make('div', { className: 'c-bar' }, button('−', () => bigger(-1), 'Smaller squares'), button('+', () => bigger(1), 'Larger squares'), button('Fit', () => refit(true), 'Fit the row to the frame'), whole, fillL, form), filters, note, view, tip, panel,
    make('ul', { className: 'c-key' }, make('li', {}, make('i', { className: 'c-one' }), 'one clip, in its main color'), make('li', {}, make('i'), empty), madeKey), make('div', { className: 'c-bar' }, button('Save as PNG', () => save()), button('Reset the view', () => reset())), links);

  let shown = walls, width = 100, cell = 4, rows = [], picked = null, asked = 0, own = '', cursor = null, mask = null;
  const fit = () => [...SIZES].reverse().find(s => s * width <= view.clientWidth) ?? SIZES[0];
  const opening = () => { const f = fit(), high = shown.reduce((a, w) => a + w.n, 0) / width; return SIZES.find(s => s >= f && s * high >= 80 && s >= 1 || s >= Math.max(f, 4)) ?? f; };   // a row too long for the frame opens larger than it fits, or a few rows would be a thin strip
  const usual = () => shown.length > 1 ? 100 : shown[0].open || shown[0].width || Math.ceil(Math.sqrt(shown[0].n));
  function choose(v) {
    shown = v === '' ? walls : v === 'original' ? originals : v === 'twitter' ? tweets : walls.filter(w => w.id === v); which.value = v; const was = order.value, one = shown.length === 1 && shown[0];
    order.replaceChildren(option('', one ? season(one) ? 'as posted' : one.places ? 'as posted, the order of the picture' : 'by number' : 'usual for each series'), ...shown.some(w => w.first === undefined) ? [option('number', 'by number')] : [], ...info.more.times && shown.some(w => !season(w)) ? [option('time', 'by time of posting')] : [], ...one && one.straight ? [option('straight', 'straightened, an estimate')] : []);
    order.value = [...order.options].some(o => o.value === was) ? was : ''; orderL.hidden = order.options.length < 2; fillL.hidden = madeKey.hidden = !shown.some(w => w.made); madeKey.hidden ||= !fill.checked;
    const id = one && !/^(fmi|brill-50000)$/.test(one.id) ? one.id : ''; links.replaceChildren(...id ? ['The same series in the ', ...season(one) ? [make('a', { href: `/viewer#composites/clips/${maker(id)}`, textContent: 'composite maker' }), ', in the '] : [], make('a', { href: `/3d#clips/${id}`, textContent: '3D viewer' }), ' and in ', make('a', { href: `/wiki/${pageOf(one)}`, textContent: 'its article' }), '.'] : []);
    more_ = one && season(one) && links.querySelector('a');   // the composite maker has the seasons only
  }
  const maker = id => id === 'season-7' ? 'season-7b' : id;   // the composite maker has the two parts of season 7 apart
  let more_ = null; const pageOf = w => ['season-7', 'season-15', 'season-16', 'season-17'].includes(w.id) ? w.id : w.clips[0];

  // --- Which clip stands where: slots[place in the rows] = cell or -1, and back ---
  const mode = w => order.value === 'number' ? w.first === undefined ? 'number' : '' : order.value === 'time' ? season(w) ? '' : 'time' : order.value === 'straight' && w.straight ? 'straight' : '';
  function arrange(w) {
    const m = mode(w), all = gaps.checked, key = `${m}|${all}|${w.made && fill.checked && made ? 1 : 0}`; if (w.key === key) return; w.key = key; let s;
    if (m === 'straight') { let p = 0; const at = w.straight.steps.map(d => p += d); s = new Int32Array(Math.max(...at) + 1).fill(-1); at.forEach((q, h) => { s[q] = w.cells[h]; }); }
    else {
      s = m === 'number' ? w.cells.slice() : Int32Array.from({ length: w.n }, (_, i) => i);
      if (m === 'number') { const l = w.numbers ?? w.titles; s.sort((a, b) => l[w.held[a]] - l[w.held[b]] || a - b); }
      if (m === 'time') { if (w.places) s = s.filter(i => w.how_[i] !== 255); s.sort((a, b) => w.time[a] - w.time[b] || a - b); }
      if (!all) s = s.filter(i => w.held[i] >= 0 || fill.checked && madeOf(w, i));
    }
    w.slots = s; w.slotAt = new Int32Array(w.n).fill(-1); s.forEach((i, k) => { if (i >= 0) w.slotAt[i] = k; });
  }
  let turn = 0;
  async function ready() {   // the data that the chosen order needs. False if the reader has chosen something else meanwhile, or it did not load
    const t = ++turn; note.hidden = true;
    try {
      if (order.value === 'number') await Promise.all(shown.filter(season).map(async w => { const [l] = await allLists(w); w.titles = Array.from({ length: w.count }, (_, h) => l.n[w.order ? w.order[h] : h]); }));
      if (order.value === 'time') await getTimes();
      if (fill.checked && shown.some(w => w.made)) await getMade();
    } catch { if (t === turn) { order.value = ''; fill.checked = false; note.textContent = "The data for this view didn't load. Try again."; note.hidden = false; } }
    return t === turn;
  }
  order.onchange = async () => { if (!await ready()) return; width = order.value === 'straight' ? shown[0].straight.width : usual(); refit(); if (picked) show(picked.w, picked.i, true); };
  async function refill() { if (!await ready()) return; madeKey.hidden = !fill.checked || fillL.hidden; layout(); if (picked) pick(picked.w, picked.i, false); }
  which.onchange = async () => { choose(which.value); if (!await ready()) return; if (order.value === 'straight') width = shown[0].straight.width; else width = usual(); closePanel(); view.scrollTop = view.scrollLeft = 0; refit(); sift(); };
  number.onchange = () => { width = clamp(Math.round(+number.value) || 100, 1, 1200); refit(); }; slide.oninput = () => { width = +slide.value; layout(); };
  const refit = strict => { cell = fit(); if (cell <= 1 && strict !== true) cell = opening(); layout(); };
  const inView = p => { const q = p && rows.find(r => r.w === p.w), k = q ? p.w.slotAt[p.i] : -1; if (k < 0) return false; const x = k % width * cell - view.scrollLeft, y = q.y + Math.floor(k / width) * cell - view.scrollTop; return x > -cell && y > -cell && x < view.clientWidth && y < view.clientHeight; };
  function zoomTo(size, x = view.clientWidth / 2, y = view.clientHeight / 2) { const keep = inView(picked) ? picked : place(x, y, true); cell = size; layout(); if (keep) show(keep.w, keep.i, true); }
  const bigger = (d, x, y) => zoomTo(SIZES[clamp(SIZES.indexOf(cell) + d, 0, SIZES.length - 1)], x, y);
  const reset = async () => { order.value = ''; gaps.checked = true; fill.checked = letters.checked = false; clearSift(); closePanel(); choose(which.value); await ready(); width = usual(); view.scrollTop = view.scrollLeft = 0; refit(); sift(); };
  const WIDTHS = { measured: 'measured', weak: 'weakly supported by measurement', guess: 'an estimate by eye', stated: 'probably stated by the channel itself', count: 'at which the numbers fill a square exactly', nil: 'that of the picture of NIL, in which these clips have their places', tried: 'the nearest to a square. A clip of POINT holds 44 colors, which are corners of a 3D model, so one color a clip gives no picture' };
  function layout() {
    const one = shown.length === 1 && shown[0], fixed = order.value === 'straight';
    number.value = width; slide.value = width; number.disabled = slide.disabled = gaps.disabled = fixed; best.hidden = fixed || !one || !one.width || one.width === width; if (!best.hidden) best.textContent = `Use ${num(one.width)}`;
    known.textContent = !one ? 'Each series has a row length of its own. Choose one series to see its picture.' : fixed ? `Places and gaps are this project's estimate, ${num(width)} to a row. Large areas are more reliable than outlines.${one.id === 'season-4' ? ' The picture of season 4 is unconfirmed.' : ''}${one.id === 'season-7' ? ' The first 270 clips, part 7a, lie on top as posted.' : ''}` : !one.width || !WIDTHS[one.how] ? one.width ? '' : 'No row length is known for these clips.' : `Row length of the picture: ${num(one.width)}, ${WIDTHS[one.how]}.`;
    empty.textContent = fixed ? 'place left empty, a video is probably missing' : 'number not held';
    if (order.value === 'time') known.textContent += ' Where no time is recorded, the clip stands between its neighbors in number.';
    if (more_ && one) more_.href = `/viewer#composites/clips/${maker(one.id)}@${width}`;
    let y = 0; rows = shown.map(w => { arrange(w); const n = w.slots.length, r = { w, y: y + HEAD, n, rows: Math.ceil(n / width) }; y += HEAD + r.rows * cell + 10; return r; });
    space.style.width = width * cell + 'px'; space.style.height = y + 'px'; view.style.maxHeight = Math.max(140, y + 20) + 'px'; draw();
  }
  const draw = () => { asked ||= requestAnimationFrame(paint); };
  function image(q, l, m, a, b, c = make('canvas')) {   // columns l to m and rows a to b, one point for each clip, enlarged when drawn
    c.width = m - l; c.height = b - a; const g = c.getContext('2d'), im = g.createImageData(m - l, b - a), d = im.data, { w } = q, sifted = mask?.get(w); let o = 0;
    for (let y = a; y < b; y++) for (let x = l; x < m; x++, o += 4) {
      const k = y * width + x; if (k >= q.n) continue; const i = w.slots[k], h = i < 0 ? -1 : w.held[i], stripe = !((x + y) % 4); d[o + 3] = 255;
      if (h < 0) { const f = i >= 0 && fill.checked && madeOf(w, i); if (f) { const s = stripe ? .45 : 1; d[o] = f.rgb[0] * s; d[o + 1] = f.rgb[1] * s; d[o + 2] = f.rgb[2] * s; if (mask) d[o] *= .2, d[o + 1] *= .2, d[o + 2] *= .2; } else d[o] = d[o + 1] = d[o + 2] = stripe && !mask ? 60 : 23; continue; }
      const p = (w.start + h) * 3, s = mask && !sifted?.[h] ? .2 : 1; d[o] = colour[p] * s; d[o + 1] = colour[p + 1] * s; d[o + 2] = colour[p + 2] * s;
    }
    g.putImageData(im, 0, 0); return c;
  }
  function rebuilt(g, f, x, y, size) {   // a frame put together again: its colour, and its dots as levels above or below it
    const css = (c, v = 0) => `rgb(${c.map(z => clamp(z + v, 0, 255)).join()})`, one = size / 50; g.fillStyle = css(f.rgb); g.fillRect(x, y, size, size);
    for (const [p, v] of f.dots) { g.fillStyle = css(f.rgb, v); g.fillRect(x + p % 50 * one, y + Math.floor(p / 50) * one, Math.max(1, one), Math.max(1, one)); }
  }
  let W = 0, H = 0; const tiny = make('canvas');
  function paint() {
    asked = 0; W = view.clientWidth; H = view.clientHeight; const r = Math.min(3, devicePixelRatio || 1); if (canvas.width !== Math.round(W * r) || canvas.height !== Math.round(H * r)) { canvas.width = Math.round(W * r); canvas.height = Math.round(H * r); canvas.style.width = W + 'px'; canvas.style.height = H + 'px'; }
    const g = canvas.getContext('2d'), X = view.scrollLeft, Yy = view.scrollTop; g.setTransform(r, 0, 0, r, 0, 0); g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.imageSmoothingEnabled = cell < 1; g.textBaseline = 'middle';
    for (const q of rows) {
      const top = q.y - Yy, { w } = q; if (top - HEAD > H || top + q.rows * cell < 0) continue;
      const a = Math.max(0, Math.floor(-top / cell)), b = Math.min(q.rows, Math.ceil((H - top) / cell)), l = Math.floor(X / cell), m = Math.min(width, Math.ceil((X + W) / cell));
      if (b > a && m > l) g.drawImage(image(q, l, m, a, b, tiny), l * cell - X, top + a * cell, (m - l) * cell, (b - a) * cell);
      if (cell >= PICTURES) for (let y = a; y < b; y++) for (let x = l; x < m; x++) {
        const k = y * width + x; if (k >= q.n) break; const i = w.slots[k], h = i < 0 ? -1 : w.held[i], px = x * cell - X, py = top + y * cell; let sign = '', faint = false;
        if (h < 0) {
          const f = i >= 0 && fill.checked && madeOf(w, i);
          if (f) { rebuilt(g, f, px, py, cell); g.fillStyle = '#ffb13d'; g.beginPath(); g.moveTo(px, py); g.lineTo(px + cell / 4, py); g.lineTo(px, py + cell / 4); g.fill(); }
          else { g.fillStyle = '#17171a'; g.fillRect(px, py, cell - 1, cell - 1); g.strokeStyle = '#55555c'; g.lineWidth = 1; g.beginPath(); g.moveTo(px, py + cell - 1); g.lineTo(px + cell - 1, py); g.stroke(); if (letters.checked && i >= 0) { sign = calculated(w, i); faint = true; } }
        } else { const c = clipOf(w, i), im = c && picture(c.l); if (im) g.drawImage(im, c.at % c.l.sheet[1] * 25, Math.floor(c.at / c.l.sheet[1]) * 25, 25, 25, px, py, cell, cell); if (c && letters.checked) sign = /[A-Z0-9]/.test(c.l.say?.[c.at]) ? c.l.say[c.at] : ''; }
        if (mask && !(h >= 0 && mask.get(w)?.[h])) { g.fillStyle = '#000c'; g.fillRect(px, py, cell, cell); }
        if (sign && cell >= LETTERS) { g.font = `600 ${Math.round(cell * .62)}px system-ui, sans-serif`; g.textAlign = 'center'; g.strokeStyle = '#000'; g.lineWidth = 3; g.lineJoin = 'round'; g.strokeText(sign, px + cell / 2, py + cell / 2 + 1); g.fillStyle = faint ? '#a5a5a2' : '#fff'; g.fillText(sign, px + cell / 2, py + cell / 2 + 1); g.textAlign = 'left'; }
      }
      if (picked?.w === w) mark(q, picked.i, '#fff'); if (cursor?.w === w && cursor.i !== picked?.i) mark(q, cursor.i, '#ffb13d');
      const y = Math.min(Math.max(top - HEAD, 0), top + q.rows * cell - HEAD); g.font = '600 14px system-ui, sans-serif'; const text = `${w.name}: ${num(w.count)} held${w.places ? '' : w.count < w.n ? ` of ${num(w.n)}` : ''}${w.made && fill.checked && made && W > 480 ? `, ${num(made.size)} from longer videos` : ''}`; g.fillStyle = '#000d'; g.fillRect(0, y, g.measureText(text).width + 16, HEAD - 4); g.fillStyle = '#f3f3f1'; g.fillText(text, 6, y + 13);
      function mark(q, i, c) { const k = q.w.slotAt[i], x = k % width * cell - X, y = top + Math.floor(k / width) * cell; if (k < 0) return; g.strokeStyle = '#000'; g.lineWidth = 4; g.strokeRect(x - 2, y - 2, cell + 4, cell + 4); g.strokeStyle = c; g.lineWidth = 2; g.strokeRect(x - 2, y - 2, cell + 4, cell + 4); }
    }
    clearTimeout(paint.keep); paint.keep = setTimeout(keep, 250);
  }
  const place = (x, y, close) => { x += view.scrollLeft; y += view.scrollTop; for (const q of rows) { const r = Math.floor((y - q.y) / cell), c = close ? clamp(Math.floor(x / cell), 0, width - 1) : Math.floor(x / cell), k = r * width + c; if (y >= q.y && r < q.rows && c < width && k < q.n) return q.w.slots[k] < 0 ? close ? nearest(q, k) : { w: q.w, i: -1 } : { w: q.w, i: q.w.slots[k] }; } return null; };
  const nearest = (q, k) => { for (let d = 1; d < q.n; d++) for (const j of [k - d, k + d]) if (q.w.slots[j] >= 0) return { w: q.w, i: q.w.slots[j] }; return null; };
  const titleOf = (w, n) => `♐\uFE0E${season(w) || w.numbers ? '' : w.id.startsWith('brill') ? 'BRILL ' : w.name + ' '}${n}`;
  const label = (w, i) => { const c = w.held[i] >= 0 ? clipOf(w, i) : null, n = c ? c.n : w.first !== undefined ? w.first + i : w.held[i] < 0 ? w.gone?.[i] : w.numbers?.[w.held[i]]; return n !== undefined ? titleOf(w, n) : w.held[i] < 0 && w.places ? `Place ${num(i)} of the picture` : w.held[i] < 0 ? 'A video listed in the old database and not saved' : `clip ${num(w.held[i] + 1)}`; };
  const rgb = (w, i) => { const p = (w.start + w.held[i]) * 3, f = madeOf(w, i); return w.held[i] >= 0 ? [...colour.subarray(p, p + 3)] : f?.rgb; }, hex = c => '#' + c.map(v => v.toString(16).padStart(2, '0')).join('');
  const HOW = ['the time stored with the saved file', "the community's old video database", "the tweet's number, which holds its time", 'YouTube', "the saved file's name", "the community's notes", 'only the date is known', 'estimated from its neighbors, no time is recorded', 'calculated from the title'];
  const when = (w, i, long) => { if (!w.time || w.how_[i] === 255) return ''; const h = w.how_[i], loose = h === 6 || h === 7, d = new Date(w.time[i] * 1e3).toLocaleString('en-US', { hourCycle: 'h23', timeZone: 'UTC', day: 'numeric', month: 'long', year: 'numeric', ...loose ? {} : { hour: '2-digit', minute: '2-digit', second: '2-digit' } }).replace(' at ', ', '); return `${loose ? 'about ' : ''}${d}${loose ? '' : ' UTC'}${long ? ` (${HOW[h]})` : ''}`; };
  const heard = c => { const s = c.l.say?.[c.at]; return !s || s === ' ' ? '' : s >= 'a' ? c.l.kinds[s.charCodeAt(0) - 97] : `the voice says ${s}`; };
  const counted = (w, i) => { const n = dots?.[w.start + w.held[i]] ?? 255; return n === 255 ? '' : n ? `${n} dot${n > 1 ? 's' : ''}` : 'no dot found'; };
  const state = (w, i) => { const c = w.held[i] < 0 ? calculated(w, i) : ''; return w.held[i] >= 0 ? 'held' : madeOf(w, i) ? `lost, color taken from ${w.made[madeOf(w, i).from].split(',')[0]}` : `not held${c ? `, calculated character ${c === '?' ? 'unknown' : c}` : ''}`; };
  function tell(p) {
    if (!p) { tip.textContent = ''; return; } const { w, i } = p; if (i < 0) { tip.textContent = 'Empty place: videos are probably missing here'; return; }
    const c = w.held[i] >= 0 ? clipOf(w, i) : null, t = rgb(w, i); tip.textContent = [label(w, i), state(w, i), when(w, i), c && heard(c), w.held[i] >= 0 && counted(w, i), t && hex(t)].filter(Boolean).join(' · ');
  }
  function show(w, i, middle) {   // bring a square into view
    const q = rows.find(r => r.w === w), k = q ? w.slotAt[i] : -1; if (k < 0) return; const x = k % width * cell, y = q.y + Math.floor(k / width) * cell;
    if (middle || y < view.scrollTop + HEAD || y + cell > view.scrollTop + view.clientHeight) view.scrollTop = y - view.clientHeight / 2; if (middle || x < view.scrollLeft || x + cell > view.scrollLeft + view.clientWidth) view.scrollLeft = x - view.clientWidth / 2;
  }

  // --- One clip ---
  const phone = matchMedia('(max-width: 760px)'), film = make('video', { controls: !phone.matches, playsInline: true, onclick: () => { if (!film.controls) play(); } }), sign = make('p', { className: 'c-said', hidden: true }), still = make('canvas', { width: 200, height: 200, hidden: true }), title = make('h3'), facts = make('dl'), more = make('div'), on = make('input', { type: 'checkbox' }); still.setAttribute('role', 'img'); still.setAttribute('aria-label', 'The frame put together again');
  const play = () => { film.currentTime = 0; film.play().catch(() => {}); }; phone.onchange = () => { film.controls = !phone.matches; };   // the browser's own controls do not fit a small frame
  film.onerror = () => { if (film.getAttribute('src')) facts.append(make('p', { textContent: "The clip didn't load." })); };
  panel.append(make('div', { className: 'c-media' }, film, sign, still), make('div', { className: 'c-about' }, title, more, facts)); film.onended = () => { if (on.checked) step(1); };
  const closePanel = () => { latest++; panel.hidden = true; film.pause(); picked = cursor = null; tell(null); draw(); };
  const step = (d, any) => { const { w, i } = picked; let k = w.slotAt[i]; do k += d; while (k >= 0 && k < w.slots.length && (w.slots[k] < 0 || !any && w.held[w.slots[k]] < 0)); if (k >= 0 && k < w.slots.length) pick(w, w.slots[k], true); };
  const fact = (name, ...what) => facts.append(make('div', {}, make('dt', { textContent: name }), make('dd', {}, ...what)));
  let latest = 0, flashes = false, warned = false;   // a clip that flashes does not start by itself until the reader has started one: the warning is beside it first
  film.onplaying = () => { warned ||= flashes; };
  async function pick(w, i, play) {
    const t = ++latest; if (i < 0) { closePanel(); tell({ w, i }); return; } picked = cursor = { w, i }; draw(); show(w, i); const held = w.held[i] >= 0;
    if (!held) film.pause();
    const part = held ? askList(w.clips[0], partOf(w, i)) : w.made ? getMade().catch(() => {}) : null; let c = null; try { if (part) await part; } catch { if (t === latest) { panel.hidden = false; film.hidden = sign.hidden = still.hidden = true; title.textContent = "The clip's details didn't load"; facts.replaceChildren(); more.replaceChildren(button('Try again', () => pick(w, i, play))); } return; } if (t !== latest) return;
    if (held) { c = clipOf(w, i); film.hidden = false; sign.hidden = still.hidden = true; const src = c.l.base + (c.l.counted ? c.at : c.n) + c.l.end; if (film.getAttribute('src') !== src) film.src = src; flashes = !!c.l.f; if (play && !(flashes && !warned)) film.play().catch(() => {}); }
    const describe = youtube => {
      const f = madeOf(w, i), l = calculated(w, i), k = rgb(w, i); title.textContent = label(w, i); facts.replaceChildren(); tell(picked);
      if (!held) { film.hidden = true; still.hidden = !f; sign.hidden = !!f; sign.textContent = l || '–'; if (f) rebuilt(still.getContext('2d'), f, 0, 0, 200); }
      fact('Series', w.name + (held ? `, ${num(w.held[i] + 1)} of ${num(w.count)} held` : '') + (!w.places ? '' : i < w.places ? `, place ${num(i)} of the picture` : ', place in the picture unknown'));
      fact('State', held ? 'held' : f ? `lost. The frame is put together from ${w.made[f.from].split(',')[0]}, ${w.made[f.from].includes('only') ? 'which gives its color only' : 'a longer video that shows it'}. It is not a copy of the clip` : l ? 'not held. It may never have been online' : 'not held');
      if (held && c.l.f) fact('Warning', 'flashing picture');
      const d = when(w, i, true); if (d) fact('Posted', d);
      if (held) { const s = heard(c); if (s) fact('Sound', s); } else if (l) fact('Sound', l === '?' ? 'a sound file of unknown content, by calculation' : `the character ${l}, by calculation (`, ...l === '?' ? [] : [make('a', { href: '/wiki/posting-machine#random-numbers', textContent: 'method' }), ')']); else if (f) fact('Sound', 'not recovered');
      if (k) { const s = make('i'); s.style.background = hex(k); fact('Main color', s, `${hex(k)} `, button('Highlight similar', () => { tone.value = hex(k); hue.checked = true; filters.open = true; sift(); })); }
      if (held) { const n = counted(w, i); if (n) fact('Dots', n); } else if (f && !w.made[f.from].includes('only')) fact('Dots', `${f.dots.length} recovered. In tests about 41% of the dots were missed and 9% of those given were false`);
      if (held && film.error) facts.append(make('p', { textContent: "The clip didn't load." }));
      if (youtube?.trim()) fact('YouTube address', make('code', { textContent: youtube }), ', removed');
    };
    panel.hidden = false; let youtube = ''; describe(youtube);
    more.replaceChildren(button('◀', () => step(-1, !held), held ? 'The clip before' : 'The number before'), button('▶', () => step(1, !held), held ? 'The clip after' : 'The number after'), ...held ? [button('Play again', () => { film.currentTime = 0; film.play().catch(() => {}); }), make('label', {}, on, 'Play the next one'), make('a', { href: film.src, download: `${label(w, i).replace(/[^\w ]/g, '').trim()}.mp4`, textContent: 'Download' }), make('a', { href: `/wiki/timeline-viewer#at=${w.id}:${nameOf(w, i)}`, textContent: 'On the timeline' })] : [], make('a', { href: `/wiki/${madeOf(w, i) ? 'brill-49999' : pageOf(w)}`, textContent: madeOf(w, i) ? 'The longer video' : 'Article' }), button('Close', closePanel));
    if (play) panel.scrollIntoView({ block: 'nearest' });
    const again = () => { if (t === latest && !panel.hidden) describe(youtube); };
    for (const p of [info.more.times && getTimes(), info.more.dots && getDots(), YOUTUBE(w) && getNames(w).then(s => { youtube = s.slice(i * 11, i * 11 + 11); }), !held && getSaid(w)]) if (p) p.then(again, () => {});
  }
  // A clip in an address, here and on the timeline: its number, or in the seasons, where numbers repeat, its place in the list.
  const nameOf = (w, i) => w.first !== undefined ? w.first + i : w.held[i] < 0 ? w.places ? 'place-' + i : 'missing' : w.numbers?.[w.held[i]] ?? w.order?.[w.held[i]] ?? w.held[i];
  const byName = (w, n) => { if (w.first !== undefined) return +n - w.first; if (n === 'missing') return w.held.indexOf(-1); if (w.places && /^place-\d+$/.test(n)) return +n.slice(6); const a = w.numbers ?? w.order; return w.cells[a ? a.indexOf(+n) : +n]; };

  // --- Find a clip ---
  let found = null;
  form.onsubmit = async e => {
    e.preventDefault(); const text = field.value.trim(); if (!text) return;
    if (found?.text !== text) { finding.textContent = 'Searching'; try { found = { text, hits: await search(text), k: -1 }; } catch { found = null; finding.textContent = "The lists didn't load. Try again."; return; } if (field.value.trim() !== text) { finding.textContent = ''; return; } }
    const { hits } = found; if (!hits.length) { finding.textContent = 'No short clip has this number, title or address.'; found = null; return; }
    found.k = (found.k + 1) % hits.length; const [w, i] = hits[found.k]; finding.textContent = hits.length > 1 ? `${found.k + 1} of ${hits.length} with this number. Press Find for the next.` : '';
    if (!shown.includes(w) || shown.length > 1) { choose(w.id); order.value = ''; if (!await ready()) return; width = usual(); refit(); sift(); }
    if (w.slotAt[i] < 0) { order.value = ''; gaps.checked = true; layout(); } if (cell < 4) { cell = 4; layout(); } show(w, i, true); pick(w, i, true);
  };
  async function search(text) {
    const link = text.match(/(?:[?&]v=|youtu\.be\/|\/shorts\/|\/embed\/|\/v\/)([\w-]{11})(?![\w-])/)?.[1], bare = link ?? (/^[\w-]{11}$/.test(text) ? text : null), hits = [];
    if (bare) { await Promise.all(walls.filter(w => w.ids).map(async w => { const s = await getNames(w); for (let p = s.indexOf(bare); p >= 0; p = s.indexOf(bare, p + 1)) if (p % 11 === 0) { hits.push([w, p / 11]); break; } })); if (hits.length || link) return hits; }
    const m = text.replace(/[^\w ]/g, ' ').trim().match(/^([a-z]*)\s*(\d+)$/i); if (!m) return []; const name = m[1].toUpperCase(), n = +m[2], at = w => { const i = n - w.first; if (i >= 0 && i < w.n) hits.push([w, i]); };
    if (name) { walls.filter(w => w.first !== undefined && (w.id.startsWith('brill') ? 'BRILL' : w.name) === name).forEach(at); return hits; }
    if (shown.length === 1 && shown[0].first !== undefined) { at(shown[0]); if (hits.length) return hits; }
    await Promise.all(originals.map(allLists));   // clips whose whole title is a number
    for (const w of [...shown, ...walls.filter(w => !shown.includes(w))]) if (w.first === undefined) { for (const i of w.cells) if ((w.numbers ? w.numbers[w.held[i]] : clipOf(w, i).n) === n) hits.push([w, i]); for (const [i, g] of Object.entries(w.gone ?? {})) if (g === n) hits.push([w, +i]); }
    return hits;
  }

  // --- Highlight: the other clips are darkened, and the picture stays as it is ---
  const sifting = () => letter.value || spots.value || hue.checked, clearSift = () => { letter.value = spots.value = ''; hue.checked = false; };
  let sieve = 0;
  async function sift() {
    const t = ++sieve; earlier.disabled = later.disabled = true; if (!sifting()) { mask = null; total.textContent = ''; draw(); return; }
    total.textContent = 'Loading'; try { await Promise.all([letter.value && Promise.all(shown.map(allLists)), spots.value && getDots()]); } catch { if (t === sieve) total.textContent = "The lists didn't load. Try again."; return; } if (t !== sieve) return;
    const m = new Map(), [lo, hi] = DOTS[spots.value], want = [1, 3, 5].map(k => parseInt(tone.value.slice(k, k + 2), 16)), far = +near.value; let hits = 0, of = 0, blind = 0;
    for (const w of shown) {
      const s = new Uint8Array(w.count); m.set(w, s); of += w.count;
      for (let h = 0; h < w.count; h++) {
        const p = (w.start + h) * 3; if (hue.checked && Math.max(Math.abs(colour[p] - want[0]), Math.abs(colour[p + 1] - want[1]), Math.abs(colour[p + 2] - want[2])) > far) continue;
        if (spots.value) { const d = dots[w.start + h]; if (d === 255) { blind++; continue; } if (d < lo || d > hi) continue; }
        if (letter.value) { const c = clipOf(w, w.cells[h]), v = c?.l.say?.[c.at] ?? ' ', k = v === ' ' ? '-' : v < 'a' ? v : c.l.kinds[v.charCodeAt(0) - 97] === 'silence' ? '-' : '*'; if (k !== letter.value) continue; }
        s[h] = 1; hits++;
      }
    }
    mask = m; total.textContent = `${num(hits)} of ${num(of)} clips held match${blind ? '. Dots are counted for BRILL and the original series only' : ''}.`; earlier.disabled = later.disabled = !hits; draw();
  }
  function seek(d) { if (!mask) return; let r = Math.max(0, rows.findIndex(q => q.w === cursor?.w)), k = cursor ? rows[r].w.slotAt[cursor.i] : d > 0 ? -1 : rows[0].n; for (let left = rows.reduce((a, q) => a + q.n, 0) + rows.length; left-- > 0;) { k += d; if (k < 0 || k >= rows[r].n) { r = (r + d + rows.length) % rows.length; k = d > 0 ? -1 : rows[r].n; continue; } const { w } = rows[r], i = w.slots[k]; if (i >= 0 && w.held[i] >= 0 && mask.get(w)?.[w.held[i]]) return pick(w, i, true); } }

  // --- Save: the whole of what is shown, not only the part in the frame ---
  function save() {
    note.hidden = true;
    const high = rows.reduce((a, q) => a + q.rows, 0) + rows.length - 1, s = [...SIZES].reverse().find(s => s >= 1 && s <= Math.max(1, cell) && s * width * s * high <= 16e6 && s * high <= 16000) ?? 0; if (!s) { note.textContent = 'The picture is too tall to save. Use more clips in a row or fewer series.'; note.hidden = false; return; }
    const c = make('canvas', { width: width * s, height: high * s }), g = c.getContext('2d'); g.imageSmoothingEnabled = false; let y = 0; for (const q of rows) { if (q.rows) g.drawImage(image(q, 0, width, 0, q.rows), 0, y, width * s, q.rows * s); y += (q.rows + 1) * s; }
    c.toBlob(b => { if (!b) return; const href = URL.createObjectURL(b); make('a', { href, download: `wall-${which.value || 'everything'}-${width}-to-a-row.png` }).click(); setTimeout(() => URL.revokeObjectURL(href), 1000); });
  }

  // --- The address: #season-4&w=68&cell=8&at=123 ---
  const keep = () => { own = '#' + [which.value || 'all', `w=${width}`, `cell=${cell}`, ...gaps.checked ? [] : ['close=1'], ...order.value ? ['order=' + order.value] : [], ...fill.checked && !fillL.hidden ? ['made=1'] : [], ...letters.checked ? ['letters=1'] : [], ...letter.value ? ['says=' + letter.value] : [], ...spots.value ? ['dots=' + spots.value] : [], ...hue.checked ? [`like=${tone.value.slice(1)}`, `within=${near.value}`] : [], ...picked ? [`at=${shown.length > 1 ? picked.w.id + ':' : ''}${nameOf(picked.w, picked.i)}`] : view.scrollTop ? [`y=${Math.round(view.scrollTop / space.offsetHeight * 1e4) / 1e4}`] : []].join('&'); if (location.hash !== own) history.replaceState(null, '', own); };
  const hash = () => { try { return decodeURIComponent(location.hash.slice(1)); } catch { return ''; } }, heading = () => hash() && document.getElementById(hash());   // a link to a heading of the page is no choice of clips
  async function read() {
    const h = (heading() ? '' : hash()) || 'season-17&w=95', id = h.split('&')[0], q = new URLSearchParams(h.replace(/^[^&]*&?/, '')), o = q.get('order') ?? ''; choose(id !== 'all' && [...which.options].some(o => o.value === id) ? id : '');
    gaps.checked = !q.get('close'); fill.checked = !!q.get('made'); letters.checked = !!q.get('letters'); order.value = o === 'title' ? 'number' : o; if (order.selectedIndex < 0) order.value = ''; madeKey.hidden = fillL.hidden || !fill.checked;
    letter.value = q.get('says') ?? ''; spots.value = q.get('dots') ?? ''; for (const s of [letter, spots]) if (s.selectedIndex < 0) s.value = ''; hue.checked = /^[\da-f]{6}$/i.test(q.get('like') ?? ''); if (hue.checked) { tone.value = '#' + q.get('like'); near.value = +q.get('within') || 32; }
    if (!await ready()) return;
    width = order.value === 'straight' ? shown[0].straight.width : clamp(Math.round(+q.get('w')) || usual(), 1, 1200); cell = SIZES.includes(+q.get('cell')) ? +q.get('cell') : fit() <= 1 ? opening() : fit(); closePanel(); layout(); view.scrollTop = view.scrollLeft = 0; if (sifting() || letters.checked || !gaps.checked) filters.open = true; sift();
    const at = q.get('at'); if (at) { const [name, n] = at.includes(':') ? at.split(':') : [shown[0].id, at], w = shown.find(w => w.id === name), i = w ? byName(w, n) : -1; if (w && w.held[i] !== undefined) { pick(w, i, false); show(w, i, true); } } else if (q.get('y')) view.scrollTop = +q.get('y') * space.offsetHeight;
  }
  addEventListener('hashchange', () => { if (location.hash !== own && !heading()) read(); });
  view.onscroll = draw; const spot = e => { const b = canvas.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top]; };
  canvas.onpointermove = e => { if (e.pointerType === 'mouse') tell(place(...spot(e))); }; canvas.onpointerleave = () => tell(picked);
  canvas.onclick = e => { const p = place(...spot(e)); if (p) pick(p.w, p.i, true); };
  view.addEventListener('wheel', e => { if (!e.ctrlKey) return; e.preventDefault(); if (Math.abs(e.deltaY) > 2) bigger(e.deltaY < 0 ? 1 : -1, ...spot(e)); }, { passive: false });
  let apart = 0; const span = e => Math.hypot(e.touches[0].clientX - e.touches[1].clientX, e.touches[0].clientY - e.touches[1].clientY);   // two fingers change the size of the squares
  view.addEventListener('touchstart', e => { if (e.touches.length === 2) { e.preventDefault(); apart = span(e); } }, { passive: false });
  view.addEventListener('touchmove', e => { if (e.touches.length !== 2 || !apart) return; e.preventDefault(); const s = span(e) / apart; if (s > 1.3 || s < .77) { bigger(s > 1 ? 1 : -1, ...spot({ clientX: (e.touches[0].clientX + e.touches[1].clientX) / 2, clientY: (e.touches[0].clientY + e.touches[1].clientY) / 2 })); apart = span(e); } }, { passive: false });
  view.onkeydown = e => {
    if (e.ctrlKey || e.metaKey || e.target !== view) return; const d = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -width, ArrowDown: width }[e.key];
    if (d) { e.preventDefault(); const q = rows.find(r => r.w === cursor?.w) ?? rows[0], n = q.n - 1; let k = cursor ? clamp(q.w.slotAt[cursor.i] + d, 0, n) : 0; while (q.w.slots[k] < 0 && k + Math.sign(d) >= 0 && k < n) k += Math.sign(d); if (!(q.w.slots[k] >= 0)) return; cursor = { w: q.w, i: q.w.slots[k] }; show(cursor.w, cursor.i); tell(cursor); draw(); } else if (e.key === 'Enter' && cursor) pick(cursor.w, cursor.i, true); else if (e.key === '+' || e.key === '=') bigger(1); else if (e.key === '-') bigger(-1);
  };
  root.addEventListener('keydown', e => { if (e.key !== 'Escape' || e.target === field) return; if (!panel.hidden) { closePanel(); view.focus({ preventScroll: true }); } else full(false); });
  let size = 0; new ResizeObserver(() => { if (view.clientWidth !== size) { const first = !size; size = view.clientWidth; first ? 0 : layout(); } else draw(); }).observe(view);
  await read(); root.dataset.ready = '1';
  if (info.more.times) setTimeout(() => { getTimes().catch(() => {}); getDots().catch(() => {}); }, 400);   // so that pointing at a square gives its time and dots
})();
