// The gallery: choose any composite, in any version, alone, beside another, or on top of another. Everything on show is in the address, so a view can be shared.
'use strict';
for (const root of document.querySelectorAll('.gallery')) (async () => {
  let list;
  try { const r = await fetch(root.dataset.list); if (!r.ok) throw 0; list = await r.json(); } catch { root.textContent = "The gallery didn't load. Reload the page to try again."; return; }
  const KINDS = { flat: 'Flat pictures', '3d': '3D', sound: 'From sound', bars: 'From moving bars', words: 'From spoken letters' };
  const WHO = { community: 'Drawn by the community', ours: 'Drawn by this project', 2022: 'Posted by @unfavorablesem in 2022', live: 'Drawn here from our copy of the videos' };
  const STATES = { solved: 'Form recovered', 'partly solved': 'Partly recovered', open: 'Open' };
  const day = d => new Date(d + 'T00:00Z').toLocaleDateString('en-US', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }), sum = n => n.toLocaleString('en');
  const held = s => Math.max(0, ...s.made.filter(m => m.unit === 'videos' && m.kind === 'flat').map(m => m.n));
  const amount = s => { if (s.frames) return `${sum(s.frames)} frames`; const n = held(s); return n ? `${sum(n)} videos held` : ''; };
  const WALL = /^(season-\d+|brill|el|ria|lee|cab|mul|nil|point|april-10|fmi)$/;   // the parts of the wall of clips
  const credited = m => sign(m.label) + (m.who === 'ours' && m.first ? `. ${m.first}` : '');   // who found it is part of the name of every drawing of this project
  const find = (page, id) => { const s = list.find(s => s.id === page); return s && { s, m: s.made.find(m => m.id === id) ?? s.made[0] }; };

  // ---- one side of the viewer
  const data = new Map(), get = src => { if (!data.has(src)) { data.set(src, fetch(src).then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }).catch(e => { data.delete(src); throw e; })); if (data.size > 6) data.delete(data.keys().next().value); } return data.get(src); };
  const view = { x: .5, y: .5, k: 1 };   // shared by both sides while they move together: the middle, as a part of the picture, and the zoom from "fits"
  class Side {
    constructor(name) {
      this.name = name; this.view = { ...view }; this.turn = 0;
      this.stage = make('div', { className: 'g-stage', tabIndex: 0 }); this.stage.setAttribute('aria-label', 'Picture. Drag to move, press + and − to zoom, 0 to fit, N and P for the next and the previous picture');
      this.subject = make('select', { onchange: () => { chosen(); this.show(this.subject.value); } }); this.version = make('select', { onchange: () => { chosen(); this.show(this.subject.value, this.version.value); } });
      this.slide = make('input', { type: 'range', min: 2, step: 1, oninput: () => this.widen(+this.slide.value) }); this.exact = make('input', { type: 'number', min: 2, step: 'any', onchange: () => this.widen(Math.max(2, +this.exact.value || 2)) });
      this.exact.setAttribute('aria-label', 'Width'); this.slide.setAttribute('aria-label', 'Width');
      this.reset = make('button', { textContent: 'Reset', onclick: () => this.widen(this.m.width) });
      this.boost = make('input', { type: 'checkbox', checked: true, onchange: () => { this.colour(); this.widen(this.width); } });
      this.live = make('div', { className: 'g-live' }, make('span', { textContent: 'Width' }), this.slide, this.exact, this.reset, make('label', {}, this.boost, 'Boost contrast'));
      this.words = make('p', { className: 'dim g-words' }); this.spot = make('p', { className: 'g-spot', hidden: true }); this.spot.setAttribute('role', 'status');
      const by = new Map(); for (const s of list) { if (!by.has(s.group)) by.set(s.group, make('optgroup', { label: s.group })); by.get(s.group).append(make('option', { value: s.id, textContent: sign(s.title) })); } this.subject.append(...by.values());
      this.box = make('section', { className: 'g-side' }, make('div', { className: 'g-pick' }, make('label', {}, 'Video ', this.subject), make('label', {}, 'Version ', this.version)), this.stage, this.spot, this.live, this.words);
      this.box.setAttribute('aria-label', name); this.box.addEventListener('pointerdown', () => aim(this)); this.box.addEventListener('focusin', () => aim(this));
      this.gestures(); new ResizeObserver(() => this.place()).observe(this.stage);
    }
    get W() { return this.art?.w ?? 1; } get H() { return this.art?.h ?? 1; }
    get solid() { return !!this.m?.space; }

    async show(page, id, width, at) {
      const f = find(page, id) ?? { s: list[0], m: list[0].made[0] }, mine = ++this.turn, { s, m } = f;
      if (this.s !== s && !(together() && other(this).art)) this.view = { ...view };   // another video begins whole; another version of the same one keeps the place
      this.s = s; this.m = m; this.rgb = this.pixels = null; this.subject.value = s.id;
      const groups = Object.entries(KINDS).map(([k, name]) => [name, s.made.filter(x => x.kind === k)]).filter(([, l]) => l.length);
      this.version.replaceChildren(...groups.map(([name, l]) => { const g = make('optgroup', { label: name }); g.append(...l.map(x => make('option', { value: x.id, textContent: credited(x) + (x.space ? x.who === 'ours' ? ' (this project, turns)' : ' (turns)' : x.who === 'ours' ? ' (this project)' : x.who === 'live' ? ' (any width)' : '') }))); return g; })); this.version.value = m.id;
      this.raw = m.id.startsWith('series/dual') || m.id === 'all/dual'; this.boost.disabled = this.raw; this.boost.parentNode.title = this.raw ? 'DUAL is always shown in its own colors: they are places, and stretching them changes its shape' : '';
      this.live.hidden = !m.n || !!m.space; this.words.replaceChildren(...this.about(width)); this.note('Loading…'); this.spot.hidden = true;
      this.cloud?.stop(); this.cloud = null;
      const missed = () => { if (mine === this.turn) { this.art = null; this.stage.replaceChildren(); this.note("This one didn't load. Choose it again to retry."); } };
      try {
        if (m.space) {
          const { dots, src, model, picture, n } = m.space, buf = picture ? await Cloud.picture(src) : await get(model ?? dots ?? src);
          if (mine !== this.turn) return;
          this.art = null; this.stage.replaceChildren(); const c = this.cloud = new Cloud(this.stage, { embedded: true, onview: () => { if (this.cloud === c) moved(this); } });
          if (model) c.loadModel(buf); else if (dots) c.loadDots(buf, n); else c.load(picture ? buf.rgb : new Uint8Array(buf));
          if (!model) c.set({ size: c.colours < 3000 ? 5 : c.colours < 20000 ? 3 : c.colours < 150000 ? 2 : 1.2, fit: c.near.span < .5 });
          const o = other(this); if (at ?? (m.space.view && !(together() && o.cloud))) c.look(...(at ?? m.space.view)); else if (together() && o.cloud) c.look(o.cloud.yaw, o.cloud.pitch, o.cloud.zoom);
        } else if (m.film) { this.art = null; this.stage.replaceChildren(make('video', { src: m.src, controls: true, loop: true, playsInline: true, onerror: missed })); }
        else if (m.n) {
          const raw = new Uint8Array(await get(m.src)); if (mine !== this.turn) return;
          if (m.kind === 'words') { this.rgb = new Uint8Array(m.n * 3); for (let i = 0; i < m.n; i++) if (raw[i] < 36) this.rgb.fill(raw[i] * 7, i * 3, i * 3 + 3); else this.rgb[i * 3] = 110; } else this.rgb = raw;
          this.colour(); this.slide.max = Math.min(4000, Math.max(40, Math.round(m.width * 2.5))); this.art = null; this.widen(width || m.width);
        } else {
          const img = new Image(); img.draggable = false; img.alt = `${s.title}: ${m.label}`; img.src = m.show ?? m.src; await img.decode(); if (mine !== this.turn) return;
          this.art = { e: img, w: img.naturalWidth, h: img.naturalHeight }; this.stage.replaceChildren(img);
        }
        if (this.art) {
          if (at) { [this.view.x, this.view.y] = at; this.view.k = Math.max(1, at[2]); } else if (together() && other(this).art) this.view = { ...other(this).view };
          this.place();
        }
        this.note('');
      } catch (e) { console.error(e); return missed(); }
      arrange(); remember(); mark();
    }
    note(t) { this.stage.querySelector('.g-note')?.remove(); if (t) this.stage.append(make('p', { className: 'g-note', textContent: t })); }
    about(width) {
      const { s, m } = this, w = m.n && !m.space ? `${sum(m.n)} ${m.unit}, one pixel each. ` : m.w ? `${sum(m.w)} × ${sum(m.h)} pixels${m.reduced ? ', shown reduced' : ''}. ` : '', link = (textContent, href) => make('a', { textContent, href });
      const flat = m.n && !m.space ? m : null, whole = f => s.made.find(x => x.who === 'live' && f(x)), played = m.end ? m : whole(x => x.end), clips = [m.id.match(/season-\d+$/)?.[0], s.id].find(x => WALL.test(x)), turns = m.space && !m.space.model ? m : m.space ? null : whole(x => x.space);
      const drawn = flat ?? whole(x => x.n && !x.space); this.maker = drawn && !drawn.id.startsWith('flat/') ? link('Composite maker', `/viewer#composites/${drawn.id}@${flat && width || drawn.width}`) : null; this.maker && (this.maker.own = drawn === m);
      const links = [link('Page', `/wiki/${s.id}`), played && link('Video', `/viewer#${played.id}`), clips && link('Wall of clips', `/wiki/clip-wall#${clips}`), this.maker, m.space?.model ? link('3D viewer', `/3d#${m.id.slice(3)}`) : turns && link('3D viewer', `/3d#${turns.id.slice(3)}`), !m.space && !m.n && link('Original file', m.src), flat && make('button', { textContent: 'Save as PNG', onclick: () => this.save() })].filter(Boolean);
      const known = [s.date && `First posted ${day(s.date)}`, amount(s)].filter(Boolean).join(', ');
      const facts = make('span', { className: 'g-facts' }, known && known + '. ', ...(s.shows ? [`Content: ${s.shows.replace(/\.$/, '')}. `] : []), ...(s.state ? [link('State', '/wiki/series'), `: ${s.told}.`] : []));
      return [make('b', { textContent: sign(s.title) }), ` ${sign(m.label)}. ${m.space?.model ? 'Drawn by this project. The colors were added to tell the parts apart, unless its article says otherwise' : WHO[m.who]}. ${w}${m.first ? m.first + '. ' : ''}${m.even ? 'Nearly all of it is one color. ' : ''}`, facts, make('span', { className: 'g-links' }, ...links)];
    }
    save() {   // the picture as drawn: this width, and with the contrast boosted if the box is ticked
      this.art?.e.toBlob?.(b => { const a = make('a', { href: URL.createObjectURL(b), download: `${this.m.id.replace(/\W+/g, '-')}-${this.width}.png` }); a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 10000); });
    }
    colour() {   // stretch between the darkest and lightest half percent, as in the composite maker
      let lo = 0, hi = 255; const { rgb } = this; if (!rgb) return;
      if (this.boost.checked && !this.raw) { const h = new Uint32Array(256); for (const b of rgb) h[b]++; const cut = rgb.length * .005; for (let n = 0; lo < 255 && (n += h[lo]) <= cut;) lo++; for (let n = 0; hi > 0 && (n += h[hi]) <= cut;) hi--; if (hi <= lo) { lo = 0; hi = 255; } }
      const lut = Uint8ClampedArray.from({ length: 256 }, (_, i) => (i - lo) * 255 / (hi - lo)), out = new Uint8ClampedArray(rgb.length / 3 * 4);
      for (let i = 0, j = 0; i < rgb.length; i += 3, j += 4) { out[j] = lut[rgb[i]]; out[j + 1] = lut[rgb[i + 1]]; out[j + 2] = lut[rgb[i + 2]]; out[j + 3] = 255; }
      this.pixels = new Uint32Array(out.buffer);
    }
    widen(w) {   // widths can be fractional: row y starts at frame y * w
      if (!this.pixels) return;
      w = Math.max(2, Math.min(+w.toFixed(3), 8000)); const n = this.pixels.length, W = Math.ceil(w), H = Math.ceil(n / w), img = new ImageData(W, H), out = new Uint32Array(img.data.buffer);
      for (let y = 0; y < H; y++) { const a = Math.round(y * w); out.set(this.pixels.subarray(a, Math.min(n, a + W)), y * W); }
      const c = this.art?.e instanceof HTMLCanvasElement ? this.art.e : make('canvas'); c.width = W; c.height = H; c.getContext('2d').putImageData(img, 0, 0);
      this.width = w; this.art = { e: c, w: W, h: H }; if (c.parentNode !== this.stage) this.stage.replaceChildren(c);
      this.slide.value = w; this.exact.value = w; this.reset.disabled = w === this.m.width; if (this.maker?.own) this.maker.href = `/viewer#composites/${this.m.id}@${w}`; this.place(); if (mode === 'top') arrange(); remember();
    }

    place() {
      if (!this.art) return;
      const w = this.stage.clientWidth, h = this.stage.clientHeight, v = this.view, fit = Math.min(w / this.W, h / this.H), s = fit * v.k; if (!w || !h) return;
      const half = (room, size) => size <= room ? .5 : room / size / 2, X = half(w, this.W * s), Y = half(h, this.H * s); v.x = Math.max(X, Math.min(1 - X, v.x)); v.y = Math.max(Y, Math.min(1 - Y, v.y));
      const dpr = devicePixelRatio || 1, snap = x => Math.round(x * dpr) / dpr + 'px', box = { width: this.W * s + 'px', height: this.H * s + 'px', left: snap(w / 2 - v.x * this.W * s), top: snap(h / 2 - v.y * this.H * s), imageRendering: s * dpr > 1 && !smooth.checked ? 'pixelated' : 'auto' };
      for (const e of [this.art.e, this.over]) if (e) Object.assign(e.style, box);
      this.scale = s * dpr; this.stage.style.touchAction = v.k > 1.01 ? 'none' : 'pan-y'; tell();   // a picture shown whole does not stop a thumb that scrolls the page
    }
    fit() { if (this.cloud) this.cloud.look(...(this.m.space.view ?? [-.62, .42, 1])); else this.move(0, 0, 1 / this.view.k); }
    whole() {   // the next zoom at which every pixel covers the same whole number of screen pixels
      if (!this.art) return;
      const to = Math.max(1, Math.abs(this.scale - Math.round(this.scale)) < .01 ? Math.round(this.scale) + 1 : Math.ceil(this.scale)); this.move(0, 0, to / this.scale);
    }
    async point(px, py) {   // which frame a pressed pixel is, and when it comes in the video. px, py from the middle of the stage
      const { m } = this, mine = this.asked = (this.asked ?? 0) + 1; if (!this.art || !this.rgb || m.space) return;
      const s = Math.min(this.stage.clientWidth / this.W, this.stage.clientHeight / this.H) * this.view.k, x = Math.floor(this.view.x * this.W + px / s), y = Math.floor(this.view.y * this.H + py / s), i = Math.round(y * this.width) + x;
      if (x < 0 || y < 0 || x >= this.W || y >= this.H || i >= m.n) return;
      const [r, g, b] = this.rgb.subarray(i * 3, i * 3 + 3), dab = make('i'), clock = t => [t / 3600, t / 60 % 60, t % 60].map(Math.floor).filter((v, k, a) => k || a[0]).map((v, k) => k ? String(v).padStart(2, '0') : v).join(':'); dab.style.background = `rgb(${r},${g},${b})`;
      const one = m.unit === 'videos' ? 'Video' : 'Frame', out = [dab, ` ${one} ${(i + (one === 'Video')).toLocaleString('en')} of ${m.n.toLocaleString('en')}, ${m.kind === 'words' ? '' : `red ${r}, green ${g}, blue ${b}, `}column ${x + 1}, row ${y + 1}. `];
      if (m.end) { const t = i / m.n * m.end; out.push(make('a', { href: `/viewer#${m.id}@f${i}`, textContent: `Watch at ${clock(t)}` })); }
      if (m.list) { try { const d = await (await fetch(m.list)).json(); if (d.n.length === m.n) out.push(make('a', { href: `${d.base}${i}${d.end}`, textContent: `Watch ${sign(d.title)}${d.n[i]}` })); } catch {} }
      if (this.m === m && mine === this.asked) { this.spot.replaceChildren(...out); this.spot.hidden = false; }
    }
    move(dx, dy, by = 1, px = 0, py = 0) {   // by pixels on the screen, then a zoom about a point measured from the middle
      if (!this.art) return;
      const v = this.view, fit = Math.min(this.stage.clientWidth / this.W, this.stage.clientHeight / this.H), s = fit * v.k, k = Math.max(1, Math.min(Math.max(60, 24 / fit), v.k * by)), t = fit * k;
      v.x += -dx / (this.W * s) + px / this.W * (1 / s - 1 / t); v.y += -dy / (this.H * s) + py / this.H * (1 / s - 1 / t); v.k = k; this.place(); moved(this);
    }
    gestures() {
      let far = 0, start; const T = new Map(), st = this.stage, mid = e => { const b = st.getBoundingClientRect(); return [e.clientX - b.left - b.width / 2, e.clientY - b.top - b.height / 2]; };
      st.addEventListener('pointerdown', e => { if (!this.art) return; st.setPointerCapture(e.pointerId); T.set(e.pointerId, [e.clientX, e.clientY]); far = T.size > 1 ? 99 : 0; start = T.size === 1 && e.pointerType === 'touch' && this.view.k <= 1.01 && [e.clientX, e.clientY]; });
      st.addEventListener('pointermove', e => {
        const p = T.get(e.pointerId); if (!p || !this.art) return;
        if (T.size === 2) { const o = [...T].find(([i]) => i !== e.pointerId)[1], gap = (a, b) => Math.hypot(a - o[0], b - o[1]) || 1; this.move(0, 0, gap(e.clientX, e.clientY) / gap(...p), ...mid({ clientX: (e.clientX + o[0]) / 2, clientY: (e.clientY + o[1]) / 2 })); }
        else this.move(e.clientX - p[0], e.clientY - p[1]);
        far += Math.hypot(e.clientX - p[0], e.clientY - p[1]); T.set(e.pointerId, [e.clientX, e.clientY]);
      });
      st.addEventListener('pointerup', e => {
        if (T.size !== 1) return;
        if (far < 6) this.point(...mid(e)); else if (start && mode === 'one') { const dx = e.clientX - start[0]; if (Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(e.clientY - start[1])) step(dx < 0 ? 1 : -1); }   // a sideways swipe over a whole picture
      });
      for (const k of ['pointerup', 'pointercancel']) st.addEventListener(k, e => T.delete(e.pointerId));
      st.addEventListener('wheel', e => { if (!this.art || !e.ctrlKey && !e.metaKey && !full() && document.activeElement !== st) return; e.preventDefault();   // the page scrolls past a picture that has not been pressed
        this.move(0, 0, Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0015)), ...mid(e)); }, { passive: false });
      st.addEventListener('dblclick', e => { if (this.art) this.move(0, 0, this.view.k > 1.01 ? 1 / this.view.k : 4, ...mid(e)); });
      st.addEventListener('keydown', e => {
        if (!this.art || e.target !== st || e.ctrlKey || e.metaKey || e.altKey) return;
        const pan = { ArrowLeft: [60, 0], ArrowRight: [-60, 0], ArrowUp: [0, 60], ArrowDown: [0, -60] }[e.key];
        if (pan) this.move(...pan); else if (e.key === '+' || e.key === '=') this.move(0, 0, 1.5); else if (e.key === '-') this.move(0, 0, 1 / 1.5); else if (e.key === '0') this.fit(); else return;
        e.preventDefault();
      });
    }
  }

  // ---- both sides
  let mode = 'one', active, fresh = false, quiet = true;
  const smooth = make('input', { type: 'checkbox', onchange: () => { for (const s of [A, B]) s.place(); remember(); } });
  const A = new Side('Left'), B = new Side('Right'), other = s => s === A ? B : A, lock = make('input', { type: 'checkbox', checked: true, onchange: () => { if (lock.checked) moved(A); } }), together = () => mode === 'side' && lock.checked;
  let busy = false;
  function moved(from) {
    if (!busy && together()) { busy = true; const o = other(from); if (from.cloud && o.cloud) o.cloud.look(from.cloud.yaw, from.cloud.pitch, from.cloud.zoom); else if (from.art && o.art) { o.view = { ...from.view }; o.place(); } busy = false; }
    remember();
  }
  function aim(s) { active = s; strip(); A.box.classList.toggle('aimed', mode !== 'one' && s === A); B.box.classList.toggle('aimed', mode !== 'one' && s === B); mark(); }
  const modes = [['one', 'One'], ['side', 'Side by side'], ['top', 'One over the other']].map(([k, t]) => make('button', { textContent: t, onclick: () => { chosen(); setMode(k); } })), names = ['one', 'side', 'top'];
  const fade = make('input', { type: 'range', min: 0, max: 100, value: 50, oninput: () => { blend(); remember(); } }); fade.setAttribute('aria-label', 'How much of the second picture shows');
  const how = make('select', { onchange: () => { blend(); remember(); } }, ...[['mix', 'Mixed'], ['wipe', 'Divided'], ['difference', 'Difference']].map(([value, textContent]) => make('option', { value, textContent }))); how.setAttribute('aria-label', 'How the two pictures are laid over each other');
  function blend() {   // mixed, the first beside the second at a dividing line, or the difference of the colours: black where both are equal
    const v = fade.value / 100, k = how.value; mix.hidden = mode !== 'top' || k === 'difference'; how.hidden = mode !== 'top'; if (!A.over) return;
    Object.assign(A.over.style, { opacity: k === 'mix' ? v : 1, clipPath: k === 'wipe' ? `inset(0 0 0 ${100 - fade.value}%)` : 'none', mixBlendMode: k === 'difference' ? 'difference' : 'normal' });
  }
  const both = make('label', {}, lock, 'Move both together'), mix = make('label', { className: 'g-mix' }, 'First', fade, 'Second'), swap = make('button', { textContent: 'Swap', onclick: () => { chosen(); const [a, b] = [state(A), state(B)]; A.show(...b); B.show(...a); } });
  const full = () => document.fullscreenElement === viewer || viewer.classList.contains('g-full');
  const big = make('button', { textContent: 'Full screen', onclick: () => { if (document.fullscreenElement) document.exitFullscreen(); else if (viewer.requestFullscreen) viewer.requestFullscreen(); else { document.documentElement.style.overflow = viewer.classList.toggle('g-full') ? 'hidden' : ''; named(); } } }), named = () => { big.textContent = full() ? 'Leave full screen' : 'Full screen'; }; document.addEventListener('fullscreenchange', named);   // phones without this command: the viewer covers the page
  const hint = make('p', { className: 'dim g-hint' }), press = (t, name, onclick) => { const b = make('button', { textContent: t, title: name, onclick }); b.setAttribute('aria-label', name); return b; }, moving = () => together() || mode !== 'side' ? [A] : [active];
  const zooms = [['−', 1 / 1.5, 'Zoom out'], ['+', 1.5, 'Zoom in']].map(([t, by, n]) => press(t, n, () => { for (const s of moving()) if (s.cloud) s.cloud.look(s.cloud.yaw, s.cloud.pitch, s.cloud.zoom * by); else s.move(0, 0, by); }));
  const steps = [['◀', -1, 'Previous picture in the list (P)'], ['▶', 1, 'Next picture in the list (N)']].map(([t, by, n]) => press(t, n, () => step(by))), place = make('span', { className: 'dim g-place' }), scale = make('span', { className: 'dim g-scale', title: 'Screen pixels to one pixel of the picture' });
  const fits = make('button', { textContent: 'Fit', title: 'Show the whole picture (0)', onclick: () => { for (const s of moving()) s.fit(); } }), whole = make('button', { textContent: 'Whole pixels', title: 'Enlarge until each pixel covers a whole number of screen pixels. Press again for the next size', onclick: () => { for (const s of moving()) s.whole(); } }), soft = make('label', { title: 'Off: enlarged pixels are shown as squares. A reduced picture is always averaged' }, smooth, 'Smoothed');
  const down = make('button', { textContent: 'All pictures', onclick: () => { if (full()) big.onclick(); setTimeout(() => document.getElementById('all').scrollIntoView({ block: 'start' }), 60); } });
  const row = make('div', { className: 'g-row' }), rowName = make('p', { className: 'dim g-rowname' });
  const viewer = make('div', { className: 'g-viewer' }, make('div', { className: 'g-bar' }, make('div', { className: 'g-modes' }, ...modes), both, how, mix, swap, make('span', { className: 'g-gap' }), make('span', { className: 'g-steps' }, steps[0], place, steps[1])), make('div', { className: 'g-bar g-tools' }, zooms[0], scale, zooms[1], fits, whole, soft, make('span', { className: 'g-gap' }), down, big), hint, make('div', { className: 'g-sides' }, A.box, B.box), make('div', { className: 'g-strip' }, rowName, row));
  function tell() { const s = moving()[0] ?? A, flat = !!s?.art; scale.textContent = flat ? '× ' + (s.scale >= 10 ? s.scale.toFixed(1) : s.scale?.toFixed(2)) : ''; scale.hidden = whole.hidden = soft.hidden = !flat; }
  function strip() {   // every version of the video on show, as small pictures
    const s = active; if (!s?.s) return;
    rowName.textContent = `${s.s.made.length} ${s.s.made.length === 1 ? 'version' : 'versions'} of ${sign(s.s.title)}${mode === 'one' ? '' : `, for the ${mode === 'top' ? s === A ? 'first' : 'second' : s === A ? 'left' : 'right'} picture`}`;
    if (row.of !== s.s) { row.of = s.s; row.scrollLeft = 0; row.replaceChildren(...s.s.made.map(m => { const c = make('button', { className: 'g-small', title: credited(m), onclick: () => { chosen(); active.show(row.of.id, m.id); } }, m.t ? make('img', { src: m.t, alt: '', loading: 'lazy' }) : make('i', { textContent: m.film ? 'Video' : '3D' }), make('small', { textContent: sign(m.label) })); c.dataset.id = m.id; return c; })); }
    for (const c of row.children) { const on = c.dataset.id === s.m.id; c.setAttribute('aria-pressed', on); if (on && (c.offsetLeft < row.scrollLeft || c.offsetLeft + c.offsetWidth > row.scrollLeft + row.clientWidth)) row.scrollLeft = c.offsetLeft - 12; }
  }
  function arrange() {   // the second picture laid over the first, stretched to the same outline
    A.over?.remove(); A.over = null;
    hint.textContent = ''; blend(); tell();
    if (mode !== 'top') return;
    if (!A.art || !B.art) { if (A.solid || B.solid || A.m?.film || B.m?.film) hint.textContent = 'Only flat pictures can be laid over each other. Choose a flat version for both.'; return; }
    const e = B.art.e, c = make('canvas'), k = Math.min(1, 3000 / Math.max(B.W, B.H)); c.width = B.W * k; c.height = B.H * k; c.getContext('2d').drawImage(e, 0, 0, c.width, c.height);
    c.className = 'g-over'; A.over = c; A.stage.append(c); blend(); A.place();
    if (Math.abs(A.W * B.H / (A.H * B.W) - 1) > .03) hint.textContent = `The second picture has another shape (${sum(B.W)} × ${sum(B.H)}, the first ${sum(A.W)} × ${sum(A.H)}) and is stretched to the outline of the first.`;
  }
  function setMode(m) {
    mode = m; viewer.dataset.mode = m; modes.forEach((b, i) => b.setAttribute('aria-pressed', names[i] === m)); both.hidden = m !== 'side'; swap.hidden = m === 'one'; B.box.hidden = m === 'one';
    if (m !== 'one' && !B.s) { const whole = x => x !== A.m && x.kind === A.m.kind && /^(Flat|3D|All)\b/.test(x.label); B.show(A.s.id, (A.s.made.find(x => whole(x) && x.who !== A.m.who && (m !== 'top' || !x.space)) ?? A.s.made.find(whole) ?? A.s.made.find(x => x !== A.m) ?? A.m).id); }   // another version of the whole picture, not of one panel
    aim(m === 'one' ? A : active ?? B); arrange(); if (together()) moved(A); remember();
  }

  // ---- the address: #lock~3d/one-offs/lock~~yaw,pitch,zoom | second side | mode
  const state = s => [s.s.id, s.m.id, s.m.n && !s.m.space ? s.width : undefined, s.cloud ? [s.cloud.yaw, s.cloud.pitch, s.cloud.zoom] : s.art && s.view.k > 1.01 ? [s.view.x, s.view.y, s.view.k] : undefined];   // of a flat picture: the middle, from 0 to 1, and the zoom from "fits"
  const hash = () => { try { return decodeURIComponent(location.hash.slice(1)); } catch { return ''; } }, isView = h => list.some(s => s.id === h.split(/[~|]/)[0]);
  // The filters of the list, the smoothing and the way of laying over are in the part after "?". Choosing a picture adds a step to the browser's history; moving, zooming and filtering do not.
  function write() {
    clearTimeout(remember.t); remember.t = 0; if (!A.s || quiet) return;
    const one = s => state(s).map((x, i) => i === 3 && x ? x.map((v, k) => +v.toFixed(!s.cloud && k < 2 ? 4 : 2)).join(',') : x ?? '').join('~').replace(/~+$/, ''), q = new URLSearchParams();
    for (const [k, c] of Object.entries(kept)) { const v = c.type === 'checkbox' ? c.checked ? '1' : '' : c.value.trim(); if (v && v !== c.usual) q.set(k, v); }
    const to = (String(q) && '?' + q) + '#' + encodeURI([one(A), ...(mode === 'one' || !B.s ? [] : [one(B), mode])].join('|')), push = fresh; fresh = false;
    if (to !== location.search + location.hash) history[push ? 'pushState' : 'replaceState'](push ? null : history.state, '', location.pathname + to); seen = location.search + location.hash;
  }
  let seen = null;
  function remember() { clearTimeout(remember.t); remember.t = setTimeout(write, 300); }
  function chosen() { if (remember.t) write(); quiet = false; fresh = true; }
  for (const k of ['pointerdown', 'keydown', 'wheel', 'input']) root.addEventListener(k, () => { quiet = false; }, { capture: true, passive: true });
  function restore() {
    clearTimeout(remember.t); remember.t = 0; fresh = false; seen = location.search + location.hash;
    const q = new URLSearchParams(location.search); for (const [k, c] of Object.entries(kept)) { const v = q.get(k); if (c.type === 'checkbox') c.checked = v === '1'; else c.value = v ?? c.usual ?? ''; if (c.options && c.selectedIndex < 0) c.selectedIndex = 0; } draw();
    const h = hash(), [a, b, m] = h.split('|'), open = (s, t) => { const [page, id, w, at] = t.split('~'), v = at?.split(',').map(Number); return s.show(page, id, +w || undefined, v?.length === 3 && v.every(Number.isFinite) ? v : undefined); };
    if (!isView(h)) { A.show('harvest'); return setMode('one'); }
    mode = b && names.includes(m) ? m : 'one'; open(A, a); if (b) open(B, b); setMode(mode);
  }

  // ---- the wall of pictures below
  const search = make('input', { type: 'search', placeholder: 'Name or content', oninput: () => filter() }); search.setAttribute('aria-label', 'Find by name or content');
  const pick = (name, entries, ...first) => { const s = make('select', { onchange: () => filter() }, ...first, ...entries.map(([v, t]) => make('option', { value: v, textContent: t }))); s.setAttribute('aria-label', name); return s; }, any = t => make('option', { value: '', textContent: t });
  const channel = pick('Channel', [...new Set(list.map(s => s.group))].map(g => [g, g]), any('Every channel')), year = pick('Year of the first video', [...new Set(list.map(s => s.date?.slice(0, 4)).filter(Boolean))].sort().map(y => [y, y]), any('Every year')), kind = pick('Kind of picture', Object.entries(KINDS), any('Every kind')), who = pick('Maker', Object.entries(WHO), any('Drawn by anyone')), known = pick('State', Object.entries(STATES), any('Every state'));
  const sort = pick('Order', [['channel', 'By channel'], ['old', 'Oldest first'], ['new', 'Newest first'], ['large', 'Most frames first'], ['name', 'By name']]), every = make('input', { type: 'checkbox', onchange: () => filter() }), all = make('button', { textContent: 'Remove filters', onclick: () => { for (const c of [search, channel, year, kind, who, known]) c.value = ''; filter(); } });
  sort.usual = 'channel'; how.usual = 'mix'; fade.usual = '50'; const kept = { find: search, channel, year, kind, by: who, state: known, sort, every, smooth, over: how, at: fade };
  const wall = make('div', { className: 'g-wall' }), count = make('p', { className: 'dim' }), cards = () => [...wall.querySelectorAll('.g-card')]; count.setAttribute('role', 'status');
  function filter() { draw(); remember(); }
  function draw() {
    const q = search.value.toLowerCase().trim(), fits = m => (!kind.value || m.kind === kind.value) && (!who.value || m.who === who.value), out = [];
    let n = 0, videos = 0, group; const size = s => s.frames ?? held(s);
    const by = { old: (a, b) => (a.date ?? '9').localeCompare(b.date ?? '9'), new: (a, b) => (b.date ?? '0').localeCompare(a.date ?? '0'), large: (a, b) => size(b) - size(a), name: (a, b) => a.title.replace(/^[^\w]+/, '').localeCompare(b.title.replace(/^[^\w]+/, ''), 'en', { numeric: true }) }[sort.value];
    for (const s of by ? [...list].sort(by) : list) {
      if (channel.value && s.group !== channel.value || year.value && !s.date?.startsWith(year.value) || known.value && s.state !== known.value || q && !`${s.title} ${s.id} ${s.shows}`.toLowerCase().includes(q)) continue;
      const made = s.made.filter(fits); if (!made.length) continue; n += made.length; videos++;
      if (!by && s.group !== group) out.push(make('h3', { textContent: group = s.group }));
      for (const m of every.checked ? made : [made[0]]) {
        const facts = every.checked ? [credited(m), m.w ? `${sum(m.w)} × ${sum(m.h)}` : m.n ? `${sum(m.n)} ${m.unit}, any width` : m.space ? 'Turns' : ''] : [[s.date?.slice(0, 4), amount(s)].filter(Boolean).join(' · '), STATES[s.state], made.length + (made.length === 1 ? ' version' : ' versions')];
        const card = make('button', { className: 'g-card', title: s.shows, onclick: () => { chosen(); (mode === 'one' ? A : active).show(s.id, m.id); viewer.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); } }, m.t ? make('img', { src: m.t, alt: '', loading: 'lazy' }) : make('i', { textContent: m.film ? 'Video' : '3D' }), make('b', { textContent: sign(s.title) }), ...facts.filter(Boolean).map(t => make('small', { textContent: t })), ...(m.even ? [make('small', { textContent: 'Nearly one color' })] : []));
        card.dataset.page = s.id; card.dataset.id = m.id; out.push(card);
      }
    }
    wall.replaceChildren(...out); all.hidden = ![search, channel, year, kind, who, known].some(c => c.value);
    count.textContent = videos ? `${sum(n)} ${n === 1 ? 'version' : 'versions'} of ${videos} ${videos === 1 ? 'video or series' : 'videos and series'}. A picture that is pressed opens in the viewer above.` : 'No picture has all these properties.'; mark();
  }
  const here = (c, s) => c.dataset.page === s?.s?.id && (!every.checked || c.dataset.id === s.m.id);
  function step(by) {   // the next picture of the wall as it is filtered now, without going down to it
    const s = mode === 'one' ? A : active, list = cards(), at = list.findIndex(c => here(c, s)), c = list[at < 0 ? 0 : (at + by + list.length) % list.length];
    if (c) { quiet = false; s.show(c.dataset.page, c.dataset.id); }
  }
  function mark() {
    const s = mode === 'one' ? A : active, list = cards(); let at = -1; list.forEach((c, i) => { const on = here(c, s); if (on) at = i; c.setAttribute('aria-pressed', on); });
    place.textContent = at < 0 ? `– of ${list.length}` : `${at + 1} of ${list.length}`; strip(); tell();
  }

  viewer.addEventListener('keydown', e => { const by = { n: 1, p: -1 }[e.key.toLowerCase()]; if (by && !e.ctrlKey && !e.metaKey && !e.altKey && !/^(SELECT|INPUT)$/.test(e.target.tagName)) step(by); });
  root.addEventListener('click', e => { if (e.target.closest('a[href]')) e.stopPropagation(); });   // wiki.js would open a picture file in its own viewer
  const away = location.hash && !isView(hash()) && document.getElementById(hash()), phone = matchMedia('(max-width: 620px)').matches && isView(hash());
  root.replaceChildren(viewer, make('h2', { id: 'all', textContent: 'All pictures' }), make('div', { className: 'filter g-filter' }, search, channel, year, kind, who, known, sort, make('label', {}, every, 'Every version'), all), count, wall);
  restore(); (away || hash() === 'all' ? document.getElementById(hash()) : phone ? viewer : null)?.scrollIntoView();
  addEventListener('popstate', () => { if (location.search + location.hash === seen || location.hash && !isView(hash())) return; quiet = true; restore(); });
})();
