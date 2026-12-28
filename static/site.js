// The static copy of the wiki: what the server did, done in the browser. Loaded first on every page, before the wiki's own scripts.
// Those scripts keep the server's addresses, such as /wiki/lock or /c/brine.rgb. Here each becomes a file below the folder of this site.
// Videos are not part of the site. They come from archive.org or YouTube, and nothing is asked of either before somebody presses play.
'use strict';
const site = (() => {
  const ROOT = new URL('../', document.currentScript.src).href, OURS = /^\/(?:$|wiki\b|viewer\b|3d\b|review\b|c\/|spoken\/|sprite)/, FILM = /^\/(?:v|wiki\/clip)\//, PACKED = /\.(?:rgb|dots|model|sym|col)$/;
  const nativeFetch = window.fetch.bind(window), film = u => typeof u === 'string' && FILM.test(u);
  // The same rules as in make-static.py, static_name()
  const U = u => {
    if (typeof u !== 'string' || !OURS.test(u)) return u;
    const [, path, rest] = u.match(/^([^?#]*)(.*)$/s); let p = path.slice(1);
    if (p === '' || p === 'wiki' || p === 'wiki/') p = '';
    else if (/^(viewer|3d|review)\/?$/.test(p)) p = p.replace('/', '') + '.html';
    else if (/^wiki\/(code|original|tag|cite)\//.test(p) || /^wiki\/[^/.]+$/.test(p)) p += '.html';
    else if (/^wiki\/(raw|version)\//.test(p) && !/\.(txt|csv|tsv|json|gz)$/.test(p) || /^wiki\/file\/.*\.html?$/i.test(p)) p += '.txt';
    return ROOT + p + rest;
  };
  const inText = html => typeof html === 'string' ? html.replace(/\b(href|src)="(\/[^"]*)"/g, (m, a, u) => OURS.test(u) ? `${a}="${U(u)}"` : m) : html;
  const inStyle = css => typeof css === 'string' ? css.replace(/url\((["']?)(\/[^)"']*)\1\)/g, (m, q, u) => `url("${U(u)}")`) : css;

  // ---- Where the videos are
  const ITEMS = {
    a: { page: 'https://archive.org/details/unfavorablesemicircle_201912', at: n => 'unfavorablesemicircle_201912/' + n.split('/').map(encodeURIComponent).join('/') },
    b: { page: 'https://archive.org/details/unfavorable-semicircle-archive', at: n => 'unfavorable-semicircle-archive/Unfavorable%20Semicircle%20Archive.rar/' + encodeURIComponent('Unfavorable Semicircle Archive/' + n) },
  };
  const public_ = (place, name, size, tube) => ({ place, name, size, tube, page: ITEMS[place]?.page, url: place && 'https://archive.org/download/' + ITEMS[place].at(name), open: place && 'https://archive.org/cors/' + ITEMS[place].at(name) });   // open: the same file, given out so that a page may read it. Whole files only
  const lists = new Map();
  // What is known of a video at once (undefined: its list has yet to be fetched; null: no public copy), and the same as a promise.
  const parse = u => { const p = u.split(/[?#]/)[0], m = p.match(/^\/v\/([^/]+)\/(.+?)(-original)?\.\w+$/); return m ? { key: `${m[1]}/${m[2]}` } : { base: p.slice(0, p.lastIndexOf('/')), name: p.slice(p.lastIndexOf('/') + 1).replace(/\.\w+$/, '') }; };
  const now = u => {
    const { key, base, name } = parse(u);
    if (key) { const x = window.siteSources?.[key]; return x && (x[1] || x[2] || x[3]) ? public_(x[1] ? 'a' : x[2] ? 'b' : '', x[1] || x[2], x[0], x[3]) : null; }
    const l = lists.get(base); if (!l || l.then) return undefined;
    const e = l.e[name]; return !e ? null : Array.isArray(e) ? public_('', '', 0, e[0]) : public_(l.i, l.p + e);
  };
  const know = async u => {
    const { base } = parse(u);
    if (base && !lists.has(base)) { const get = nativeFetch(ROOT + 'wiki/names/' + base.slice(11).replace(/\//g, '-') + '.json').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }); lists.set(base, get); get.then(l => lists.set(base, l), () => lists.delete(base)); }
    if (base) await lists.get(base);
    return now(u);
  };
  const size = n => n >= 1e6 ? `${Math.round(n / 1e6)} MB` : `${Math.max(1, Math.round(n / 1e3))} KB`;
  const make = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };

  // A whole video file, for what needs its bytes: the sound viewer, exact frames and "Look closer". The last three are kept.
  const whole = new Map();
  const grab = (i, progress) => {
    if (!whole.has(i.open)) {
      let halt; const get = (async () => {
        const stop = halt = new AbortController(), quiet = () => { clearTimeout(quiet.t); quiet.t = setTimeout(() => stop.abort(), 60000); }, parts = []; let n = 0; quiet();   // a minute without any bytes is a failure
        try {
          const r = await nativeFetch(i.open, { credentials: 'omit', signal: stop.signal }); if (!r.ok) throw new Error(`answer ${r.status}`);
          const from = r.body.getReader(); for (;;) { const { done, value } = await from.read(); if (done) break; quiet(); parts.push(value); n += value.length; get.told?.(n); }
        } catch (e) { throw new Error(e.name === 'AbortError' ? 'no bytes for a minute' : /^answer/.test(e.message) ? e.message : 'no permission or no connection'); } finally { clearTimeout(quiet.t); }
        if (i.size && n !== i.size) throw new Error('another file than expected');
        return new Blob(parts, { type: /webm$/.test(i.name) ? 'video/webm' : /mkv$/.test(i.name) ? 'video/x-matroska' : 'video/mp4' });
      })();
      get.stop = () => halt?.abort(); whole.set(i.open, get); get.catch(() => whole.delete(i.open));
      while (whole.size > 3) whole.delete(whole.keys().next().value);
    }
    const get = whole.get(i.open); if (progress) get.told = progress; return get;
  };

  // archive.org/cors/ is not described anywhere, and may end. Then a sentence says so, and the reader can download the file and hand it to the page.
  const offer = (i, why, then) => {
    const name = i.name.split('/').pop(), p = make('span', { className: 'site-lost' }), pick = make('input', { type: 'file', accept: 'video/*,.mkv,.webm,.mp4' }), said = make('span');
    pick.onchange = () => { const f = pick.files[0]; if (!f) return; if (i.size && f.size !== i.size) { said.textContent = ` This is another file: it has ${f.size.toLocaleString('en')} bytes, and ${name} has ${i.size.toLocaleString('en')}.`; return; } whole.set(i.open, Promise.resolve(f)); then(); };
    p.append(`The Internet Archive did not hand this file to the page (${why}). It can be `, make('a', { href: i.url, rel: 'noreferrer', target: '_blank', textContent: `downloaded there in the ordinary way${i.size ? ` (${size(i.size)})` : ''}` }), ' and then opened here: ', make('label', {}, 'the saved file ', pick), ' ', make('button', { type: 'button', textContent: 'Try again', onclick: () => then() }), said); return p;
  };

  // The sound viewer asks for parts of a video file. The file is fetched at once, unless it is very large: then the reader is asked first, once for each file.
  const agreed = new Set(), jobs = new Map(), host = () => document.querySelector('.sounds') ?? document.querySelector('main') ?? document.body;
  const ahead = job => { for (const j of jobs.values()) if (j !== job && !j.busy) j.bar.remove(); if (!job.bar.isConnected) (host().querySelector('.s-stage') ?? host()).append(job.bar); };
  const fetched = async (i, clip, job) => {
    const id = clip ? 'clips' : i.open, title = i.name.split('/').pop(), of = i.size ? ` of ${size(i.size)}` : '';
    if (i.size > 100e6 && !agreed.has(id) && !whole.has(i.open)) await new Promise(ok => {
      job.bar.append(make('b', { textContent: 'This view needs the sound itself. ' }), `It is in the video file ${title}${i.size ? ` (${size(i.size)})` : ''} at the Internet Archive. `, make('button', { type: 'button', textContent: 'Load it', onclick: ok })); ahead(job);
    });
    for (;;) {
      agreed.add(id); job.busy = true; if (clip) job.bar.remove(); else { job.bar.textContent = `Loading ${title} from the Internet Archive`; if (!whole.has(i.open)) ahead(job); }
      try { const b = await grab(i, n => { job.bar.textContent = `Loading ${title} from the Internet Archive: ${size(n)}${of}`; }); job.bar.remove(); return b; }
      catch (e) { agreed.delete(id); job.busy = false; await new Promise(ok => { job.bar.replaceChildren(offer(i, e.message, ok)); ahead(job); }); }
    }
  };
  const heard = async u => {
    const i = await know(u);
    if (!i?.place) { for (const o of host().querySelectorAll('.site-ask')) o.remove(); host().prepend(make('p', { className: 'site-ask note', textContent: `The sound of this video cannot be loaded here: ${i?.tube ? 'the only public copy is on YouTube, which gives no page access to it' : 'no public copy of it is known as a single file'}. Pictures made in advance are still shown.` })); throw new Error('no public copy that a page may read'); }
    if (!jobs.has(i.open)) { const bar = make('p', { className: 'site-ask note' }), job = { bar }; bar.setAttribute('role', 'status'); for (const e of ['pointerdown', 'pointerup', 'click', 'dblclick', 'keydown', 'wheel']) bar.addEventListener(e, x => x.stopPropagation());   // it lies in the picture, where a press plays
    jobs.set(i.open, job); job.get = fetched(i, u.startsWith('/wiki/clip/'), job).finally(() => jobs.delete(i.open)); }
    else if (!jobs.get(i.open).busy) ahead(jobs.get(i.open));
    return jobs.get(i.open).get;
  };

  // ---- Files of this site
  // Colors, points and drawings are stored packed: one byte for the way, then a deflate stream. 0: as it is. 1: red, green and blue apart, each as steps. 2: the same after green is taken from red and blue.
  const inflate = async (part, how = 'deflate-raw') => new Uint8Array(await new Response(new Blob([part]).stream().pipeThrough(new DecompressionStream(how))).arrayBuffer());
  const unpack = async raw => {
    const way = raw[0], a = await inflate(raw.subarray(1)); if (!way) return a;
    const n = a.length / 3, out = new Uint8Array(a.length); let r = 0, g = 0, b = 0;
    for (let i = 0, o = 0; i < n; i++, o += 3) { r = r + a[i] & 255; g = g + a[n + i] & 255; b = b + a[2 * n + i] & 255; if (way === 2) { out[o] = r + g; out[o + 1] = g; out[o + 2] = b + g; } else { out[o] = r; out[o + 1] = g; out[o + 2] = b; } }
    return out;
  };
  // The two packed parts of a sound's .bin, as make-static.py, sound(), writes them. picture: the length of the outline, the outline, the picture. table: where the packets of sound lie, as gaps and lengths.
  const picture = async buf => { const b = new Uint8Array(buf), n = b[0] | b[1] << 8, e = await inflate(b.subarray(2, 2 + n)), w = e.length / 2, out = new Uint8Array(2 * w + b.length - 2 - n); for (let i = 0; i < w; i++) { out[2 * i] = e[i]; out[2 * i + 1] = e[w + i]; } out.set(b.subarray(2 + n), 2 * w); return out.buffer; };
  const table = async buf => { const b = await inflate(buf), n = b.length / 6, out = new DataView(new ArrayBuffer(b.length)); let at = 0; for (let i = 0; i < n; i++) { at += b[i] | b[n + i] << 8 | b[2 * n + i] << 16 | b[3 * n + i] << 24; const long = b[4 * n + i] | b[5 * n + i] << 8; out.setUint32(6 * i, at, true); out.setUint16(6 * i + 4, long, true); at += long; } return out.buffer; };
  const save = (blob, name) => { const a = make('a', { download: name }); native.set.call(a, 'href', URL.createObjectURL(blob)); a.click(); setTimeout(() => URL.revokeObjectURL(a.getAttribute('href')), 60000); };
  const slice = (h, n) => { const m = /bytes=(\d+)-(\d*)/.exec(h); return m && [+m[1], m[2] ? +m[2] + 1 : n]; }, uncut = new Map();
  window.fetch = async (u, how) => {
    const own = typeof u === 'string' && new URL(u, location.href);
    if (own && own.origin === location.origin && own.pathname.endsWith('.z')) {   // the pages name packed files by their place in the folder of the site
      const r = await nativeFetch(u, how); if (!r.ok) return r;
      return new Response(await unpack(new Uint8Array(await r.arrayBuffer())), { status: 200, headers: { 'Content-Type': 'application/octet-stream' } });
    }
    if (typeof u !== 'string' || !u.startsWith('/')) return nativeFetch(u, how);
    const range = new Headers(how?.headers).get('Range');
    if (film(u)) { const b = await heard(u), cut = range && slice(range, b.size); return new Response(cut ? b.slice(...cut) : b, { status: cut ? 206 : 200 }); }
    if (PACKED.test(u.split(/[?#]/)[0])) {
      const r = await nativeFetch(ROOT + u.slice(1).replace(/(\?|$)/, '.z$1'), how); if (!r.ok) return r;
      return new Response(await unpack(new Uint8Array(await r.arrayBuffer())), { status: 200, headers: { 'Content-Type': 'application/octet-stream' } });
    }
    if (!range) return nativeFetch(U(u), how);
    if (!uncut.has(u)) { const r = await nativeFetch(U(u), how); if (r.status !== 200) return r; const b = r.blob(); uncut.set(u, b); b.catch(() => uncut.delete(u)); }   // a host that knows no ranges sends the whole file: keep it and cut it here
    const b = await uncut.get(u); return new Response(b.slice(...slice(range, b.size)), { status: 206 });
  };

  // ---- Addresses given to elements
  const swap = (proto, name, set, get) => { const d = Object.getOwnPropertyDescriptor(proto, name); Object.defineProperty(proto, name, { ...d, get() { return get ? get.call(this, () => d.get.call(this)) : d.get.call(this); }, set(v) { set.call(this, v, x => d.set.call(this, x)); } }); return d; };
  const E = Element.prototype, M = HTMLMediaElement.prototype, native = { set: E.setAttribute, get: E.getAttribute, drop: E.removeAttribute, play: M.play, load: M.load };
  const toFilm = (a, u) => { native.set.call(a, 'href', ITEMS.b.page); know(u).then(i => native.set.call(a, 'href', i?.url || (i?.tube ? `https://www.youtube.com/watch?v=${i.tube}` : U('/wiki/downloading')))).catch(() => {}); };
  swap(HTMLAnchorElement.prototype, 'href', function (v, set) { if (film(v)) toFilm(this, v); else set(U(v)); });
  for (const p of [HTMLImageElement, HTMLScriptElement]) swap(p.prototype, 'src', (v, set) => set(U(v)));
  swap(HTMLLinkElement.prototype, 'href', (v, set) => set(U(v)));
  swap(HTMLSourceElement.prototype, 'src', function (v, set) { if (film(v)) this.dataset.address = v; else set(U(v)); });
  swap(E, 'innerHTML', (v, set) => set(inText(v)));
  const insert = E.insertAdjacentHTML; E.insertAdjacentHTML = function (at, html) { insert.call(this, at, inText(html)); };
  const property = CSSStyleDeclaration.prototype.setProperty; CSSStyleDeclaration.prototype.setProperty = function (n, v, p) { property.call(this, n, inStyle(v), p ?? ''); };
  swap(CSSStyleDeclaration.prototype, 'cssText', (v, set) => set(inStyle(v)));
  E.setAttribute = function (n, v) { if ((n === 'href' || n === 'src') && typeof v === 'string' && v.startsWith('/') && n in this) this[n] = v; else native.set.call(this, n, v); };

  // ---- Players. A video that lies elsewhere is held: the element has no address until play is pressed.
  const held = new WeakMap(), srcOf = Object.getOwnPropertyDescriptor(M, 'src');
  const clear = v => { const h = held.get(v); if (h?.whole) whole.get(h.i.open)?.stop?.(); if (h?.frame) { h.frame.remove(); v.controls = h.had; } h?.button?.remove(); if (h?.blob) URL.revokeObjectURL(h.blob); held.delete(v); };
  const hold = (v, address) => {
    clear(v); const h = { address }; held.set(v, h); native.drop.call(v, 'poster');
    if (native.get.call(v, 'src') !== null || v.firstElementChild) { v.replaceChildren(); native.drop.call(v, 'src'); native.load.call(v); }
    if (v.autoplay) queueMicrotask(() => held.get(v) === h && v.play().catch(() => {}));
    else queueMicrotask(() => held.get(v) === h && show(v, h));
  };
  const show = (v, h) => { if (!v.isConnected) return; know(h.address).then(i => { if (held.get(v) !== h) return; h.i = i; cover(v, h); tell(v, h); }).catch(() => {}); };
  const cover = (v, h) => {   // pages of the wiki have a button of their own over the picture
    if (h.on || h.button || v.closest('figure.video') || !h.i) return;
    h.button = make('button', { type: 'button', className: 'site-play', ariaLabel: 'Play', title: 'Play', onclick: () => { v.play().catch(() => {}); v.focus({ preventScroll: true }); } }); v.after(h.button);
  };
  const line = v => { const unit = v.closest('.unit')?.querySelector('.deck') ?? v.closest('#player')?.querySelector('.deck'), at = unit ?? v.parentElement; let p = at.querySelector(':scope > .site-from'); if (!p) { p = make('p', { className: 'site-from dim' }); p.setAttribute('role', 'status'); if (unit) unit.append(p); else v.after(p); } return p; };
  const link = (href, textContent) => make('a', { href, textContent, rel: 'noreferrer' });
  const tell = (v, h, more) => {
    if (!v.isConnected) return; const i = h.i, viewer = !!v.closest('#player'), p = line(v);
    if (more) return p.replaceChildren(more);
    if (!i) return p.replaceChildren('This video cannot be played here. No public copy of it is known as a single file. ', link(U('/wiki/downloading'), 'Where the videos can be had'), '.');
    const says = h.blob ? h.mine ? ['Opened from the saved file.'] : ['Loaded whole from the ', link(i.page, 'Internet Archive'), '.']
      : !i.place ? [`${h.on ? 'Playing' : 'Plays'} in YouTube's own player, from the channel that posted it: `, link(`https://www.youtube.com/watch?v=${i.tube}`, 'page of the video'), '.']
      : i.place === 'a' ? [`${h.on ? 'Playing' : 'Plays'} from the `, link(i.page, 'Internet Archive'), ', archive of 2019.']
      : [`${h.on ? 'Playing' : 'Plays'} from the `, link(i.page, 'Internet Archive'), ', out of the large file of 2023. It begins after about five seconds. A jump loads the whole file first.'];
    if (!h.on) says.push(' Nothing is loaded from there before play is pressed.');
    if (i.place && i.tube) says.push(' It is also ', link(`https://www.youtube.com/watch?v=${i.tube}`, 'on YouTube'), '.');
    if (h.lost && !h.blob) says.push(' ', offer(i, h.lost, () => all(v, h)));
    else if (viewer && i.place && !h.blob) says.push(' ', make('button', { type: 'button', textContent: `Load the whole file (${size(i.size)})`, title: 'Needed for exact frames and for reading colors', onclick: () => all(v, h) }), ' for exact frames and colors.');
    p.replaceChildren(...says);
  };
  const fail = (v, h) => { if (held.get(v) !== h || !h.i || h.blob) return; h.on = false; h.button?.remove(); h.button = null; const b = v.closest('figure.video')?.querySelector('.play'); if (b) { b.hidden = false; v.controls = false; } else cover(v, h);   // play can be pressed again
    tell(v, h, make('span', {}, 'This video did not load from the Internet Archive, which is sometimes out of reach. Press play to try again, or ', link(h.i.url, 'open the file there'), '.')); };
  const all = (v, h, to) => { if (to !== undefined) h.to = to; return h.whole ??= bring(v, h).finally(() => { h.whole = null; }); };
  const bring = async (v, h) => {   // the whole file into memory: then the page may read its colors, and every jump is exact
    const was = !v.paused; h.lost = ''; tell(v, h, 'Loading from the Internet Archive');
    try { const b = await grab(h.i, n => held.get(v) === h && tell(v, h, `Loading from the Internet Archive: ${size(n)}${h.i.size ? ` of ${size(h.i.size)}` : ''}`)); if (held.get(v) !== h) return;
      const t = h.to ?? v.currentTime; if (h.frame) { h.frame.remove(); h.frame = null; v.controls = h.had; } h.button?.remove(); h.on = true; h.mine = b instanceof File; h.blob = URL.createObjectURL(b); v.preload = 'auto';
      if (t) v.addEventListener('loadedmetadata', () => { v.currentTime = t; }, { once: true });
      srcOf.set.call(v, h.blob); tell(v, h); if (was || h.go) native.play.call(v).catch(() => {}); h.go = false; h.to = undefined;
      return true;
    } catch (e) { if (held.get(v) === h) { h.lost = e.message; tell(v, h); } return false; }
  };
  // The videos in the file of 2023 come as a stream without places to jump to: the browser would go back to the start. A jump brings the whole file first, and then goes there.
  const far = (v, h, t) => {
    if (h.i.size > 100e6 && !h.whole) return tell(v, h, make('span', {}, 'A jump in this video needs the whole file. ', make('button', { type: 'button', textContent: `Load it (${size(h.i.size)})`, onclick: () => all(v, h, t) })));
    all(v, h, t); if (!v.paused) v.pause(), h.go = true;
  };
  const stream = h => h?.i?.place === 'b' && !h.blob && !h.frame;
  // A short clip takes seconds to begin: until then its small picture, from the sheet of its playlist, is shown.
  const small = async (v, h) => {
    const { base, name } = parse(h.address); if (!base) return;
    const l = await nativeFetch(`${ROOT}wiki/series/${base.slice(11).replace(/\//g, '-')}.json`, { cache: 'force-cache' }).then(r => r.json()), at = l.counted ? +name : l.n.indexOf(+name); if (at < 0 || !l.sheet) return;
    const [src, cols, rows] = l.sheet, im = new Image(); im.src = src; await im.decode(); if (held.get(v) !== h || v.readyState > 1) return;
    const w = im.naturalWidth / cols, tall = im.naturalHeight / rows, c = make('canvas', { width: 200, height: 200 }), g = c.getContext('2d'); g.imageSmoothingEnabled = false;
    g.drawImage(im, at % cols * w, Math.floor(at / cols) * tall, w, tall, 0, 0, 200, 200); v.poster = c.toDataURL();
  };
  const start = async (v, h) => {
    if (h.i === undefined) h.i = now(h.address); if (h.i === undefined) h.i = await know(h.address); if (held.get(v) !== h) return;
    const i = h.i; if (!i) { tell(v, h); throw new DOMException('No public copy', 'NotSupportedError'); }
    if (h.on) return h.frame ? undefined : native.play.call(v);
    if (i.place === 'b' && !h.lost && (!(i.size > 8e6) || h.to && i.size < 100e6)) { if (await all(v, h)) return native.play.call(v); if (held.get(v) !== h) return; }   // small: whole at once, so that frames work
    h.on = true; h.button?.remove(); tell(v, h); small(v, h).catch(() => {});
    if (!i.place) {
      h.frame = make('iframe', { className: 'site-tube', title: 'YouTube player', allow: 'autoplay; encrypted-media; fullscreen; picture-in-picture', referrerPolicy: 'strict-origin-when-cross-origin', src: `https://www.youtube-nocookie.com/embed/${i.tube}?autoplay=1&rel=0` });
      v.parentElement.classList.add('site-holder'); v.after(h.frame); h.had = v.controls; v.controls = false; h.frame.focus({ preventScroll: true }); return;
    }
    v.addEventListener('error', () => fail(v, h), { once: true });
    if (i.place === 'b' && !h.watched) {   // the browser's own slider
      h.watched = true; let last = 0; v.addEventListener('timeupdate', () => { if (!v.seeking && held.get(v) === h) last = v.currentTime; });
      v.addEventListener('seeking', () => { if (held.get(v) !== h || !stream(h) || h.zero) { h.zero = false; return; } if (last > 1 && v.currentTime < .5) far(v, h, last); });
    }
    v.addEventListener('playing', () => { if (document.activeElement === document.body) v.focus({ preventScroll: true }); }, { once: true });   // the button that was pressed is gone: a reader with a keyboard stays at the video
    srcOf.set.call(v, i.url); return native.play.call(v);
  };
  swap(M, 'src', function (v, set) { if (film(v)) hold(this, v); else { clear(this); set(U(v)); } }, function (get) { return held.get(this)?.address ?? get(); });
  swap(M, 'currentTime', function (t, set) {
    const h = held.get(this); if (!stream(h)) return set(t); if (!(t > .05)) { h.zero = h.on; return set(t); }
    if (h.on) { if (Math.abs(t - this.currentTime) > .01) far(this, h, t); } else { h.to = t; set(t); }
  });
  M.load = function () { const s = this.querySelector('source[data-address]'); if (s) hold(this, s.dataset.address); else native.load.call(this); };
  M.play = function () { if (!held.has(this) && this.dataset.address) hold(this, this.dataset.address); const h = held.get(this); return h ? start(this, h) : native.play.call(this); };
  M.getAttribute = function (n) { return n === 'src' && held.has(this) ? held.get(this).address : native.get.call(this, n); };
  M.removeAttribute = function (n) { if (n === 'src') clear(this); native.drop.call(this, n); };

  // For the wiki's own scripts: the videos lie elsewhere. next: a short clip that will probably be played next is fetched while the present one plays.
  window.elsewhere = { next: u => know(u).then(i => i?.place === 'b' && !(i.size > 8e6) && grab(i)).catch(() => {}) };

  addEventListener('DOMContentLoaded', () => {
    for (const e of document.querySelectorAll('[data-sheet]')) e.style.setProperty('--sheet', `url(${e.dataset.sheet})`);
    for (const v of document.querySelectorAll('video[data-address]')) if (!held.has(v)) hold(v, v.dataset.address);
    for (const b of document.querySelectorAll('button[data-save]')) { b.hidden = false; b.onclick = () => save(new Blob([document.querySelector('.code pre').textContent]), b.dataset.save); }   // the page holds the whole file, byte for byte
  });
  addEventListener('click', async e => {   // a long table is stored packed. It is saved under its own name, unpacked
    const a = e.target.closest?.('a[data-save]'); if (!a) return; e.preventDefault(); const was = a.textContent; a.textContent = 'Loading';
    try { const r = await nativeFetch(a.href); if (!r.ok) throw new Error(r.status); const b = new Uint8Array(await r.arrayBuffer()); save(new Blob([b[0] === 31 && b[1] === 139 ? await inflate(b, 'gzip') : b]), a.dataset.save); a.textContent = was; } catch { a.textContent = 'The file did not load. Press to try again'; }
  });
  // For the player: true while the picture may not be read, with a button in the element given.
  const closed = (v, at) => {
    const h = held.get(v); if (!h || h.blob) return false;
    const state = `${h.address} ${h.lost} ${!!h.i?.place}`; if (at.siteState === state && at.siteNode === at.firstChild && at.firstChild) return true;   // asked again and again: keep what is there
    at.replaceChildren(...h.lost ? [offer(h.i, h.lost, () => all(v, h))] : !h.i?.place ? ['The colors of this video cannot be read here: no copy is public that a page may read.'] : ['Reading the colors needs the whole file. ', make('button', { type: 'button', textContent: `Load it from the Internet Archive (${size(h.i.size)})`, onclick: () => all(v, h) })]); at.siteState = state; at.siteNode = at.firstChild;
    return true;
  };
  const here = a => { const p = a.pathname, top = new URL(ROOT).pathname; return '/' + (p.startsWith(top) ? p.slice(top.length) : p.slice(1)).replace(/(^|\/)index\.html$/, '$1').replace(/\.html$/, ''); };   // the server's address of a page
  return { U, here, closed, know, grab, picture, table };
})();
