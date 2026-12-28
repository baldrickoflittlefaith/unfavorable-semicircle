// What every page of the wiki needs: the menu, the search, composites drawn from files with one color per frame, 3D pictures, players and lists of clips.
// It runs before the scripts of single pages (sounds.js, timeline.js, ...), which use the short helpers at its top.
'use strict';
// Old links to the player have the form /#one-offs/lock. The server sends / here, the browser keeps what follows the #, and this goes on to the player.
if (/^\/(wiki\/)?$/.test(location.pathname) && /^#(composites\b|[\w-]+\/)/.test(location.hash)) location.replace('/viewer' + location.hash);
const $ = (q, from = document) => from.querySelector(q), $$ = (q, from = document) => [...from.querySelectorAll(q)];
const sign = s => s.replace(/♐(?!\uFE0E)/g, '♐\uFE0E');   // a letter, not an emoji. Never for commands and file names, which are copied
const make = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
const clamp = (v, low, high) => Math.max(low, Math.min(high, v));
const store = { get(k) { try { return localStorage.getItem(k); } catch { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch {} } };

const side = document.getElementById('side'), menu = document.getElementById('menu');
// A page can be in the menu more than once: in its section, in a family and in a group of another section. The place through which the reader came is open, or else its section.
const cameBy = { get() { try { return sessionStorage.getItem('menu') || ''; } catch { return ''; } }, set(v) { try { sessionStorage.setItem('menu', v); } catch {} } };
const around = a => { const all = []; for (let d = a.closest('details'); d; d = d.parentElement.closest('details')) all.unshift(d); return all; }, trail = a => around(a).map(d => d.firstElementChild.firstChild.textContent.trim()).join(' > ');   // "Twitter > Clips of static"
side.addEventListener('click', e => { const a = e.target.closest('a'); if (a) cameBy.set(trail(a)); });
const place = cameBy.get() && $$('[aria-current]', side).find(a => trail(a) === cameBy.get());
if (place) { for (const d of $$('details[open]', side)) d.open = false; for (const d of around(place)) d.open = true; } else cameBy.set('');   // one group open, not two
const showCurrent = () => { const c = $$('[aria-current]', side).find(a => !a.closest('details:not([open])')); if (c && side.scrollHeight > side.clientHeight) side.scrollTop = c.offsetTop - side.clientHeight / 2; };
menu.onclick = () => { menu.setAttribute('aria-expanded', document.body.classList.toggle('menu')); showCurrent(); };
showCurrent();

// The search box. What it does with the words is in search.js, fetched when the box is first used: first the titles, summaries and headings, then the whole text.
const form = $('.top form'), box = $('input', form), hits = $('#hits'), told = Object.assign(document.createElement('p'), { className: 'unseen' });
told.setAttribute('role', 'status'); form.append(told); box.enterKeyHint = 'search';
{
  let engine, whole = false, failed = '', turn = 0, numbers, only;
  const make = (name, text, kind) => { const e = document.createElement(name); if (text) e.textContent = sign(text); if (kind) e.className = kind; return e; };
  const get = url => fetch(url).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
  const ready = () => engine ??= Promise.all([import(site.U(document.body.dataset.search)), get(document.body.dataset.index)]).then(([{ Search }, index]) => {
    const s = new Search(index);
    get(document.body.dataset.texts).then(t => { s.add(t); whole = true; if (box.value.trim() && !hits.hidden && !hits.contains(document.activeElement)) look(); }).catch(() => { failed = 'Only titles, summaries and headings were searched: the text did not load.'; });
    return s;
  }).catch(e => { engine = null; throw e; });
  const row = (href, kind, title, head, words, marked) => {
    const li = make('li'), a = make('a'), b = make('b', title), small = make('small');
    a.href = href; a.append(make('span', kind, 'kind'), b); if (head) a.append(make('i', head));
    const text = sign(words ?? ''); let of; if (marked?.length) try { of = new RegExp(`(?<![\\p{L}\\p{N}])(${marked.map(w => w.replace(/[^\p{L}\p{N}]/gu, '')).sort((a, b) => b.length - a.length).join('|')})`, 'giu'); } catch {}   // Safari before 16.4 cannot look behind: nothing is marked there
    if (of) text.split(of).forEach((s, i) => small.append(i % 2 ? make('mark', s) : s)); else small.textContent = text;
    a.append(small); li.append(a); return li;
  };
  // One video by its number: "BRILL 40220" opens it on the page of its series. A number alone is looked for among the titles of the original series, and in the other large series.
  const videos = async (typed, all) => {
    const [, name, number] = typed.match(/^[♐⊕]?\uFE0E?\s*(.*?)\s*[♐⊕]?(\d{1,6})$/u) ?? []; if (!number) return [];
    const n = +number, plain = t => t.replace(/[^\p{L}\p{N}]/gu, '').toLowerCase(), all_ = await (numbers ??= get(document.body.dataset.numbers).catch(() => (numbers = null, {}))) ?? {};
    const parts = p => (all_[p.u.slice(6)] ?? []).filter(([, list]) => { let at = 0; for (const d of list) if ((at += d) >= n) return at === n; return false; }).map(([name]) => name.toLowerCase());   // the parts that have the number
    const link = (p, says) => row(`${p.u}?video=${n}`, 'Video', p.u === '/wiki/original-series' ? `♐${n}` : `${p.t} ${n}`, '', says), opens = (p, of) => link(p, p.u === '/wiki/original-series' ? `A numbered video of the first channel, ${of.join(' and ')}` : 'Opens the player of the series at this video');
    if (name) return all.filter(p => p.n && plain(p.t) === plain(name)).map(p => { const of = parts(p); return of.length ? opens(p, of) : link(p, `This number is not held. The numbers held run from ${p.n[0].toLocaleString('en')} to ${p.n[1].toLocaleString('en')}. Opens the nearest`); });
    return all.filter(p => p.n).map(p => [p, parts(p)]).filter(([, of]) => of.length).sort(([a], [b]) => (b.u === '/wiki/original-series') - (a.u === '/wiki/original-series') || b.n[1] - a.n[1]).slice(0, 4).map(x => opens(...x));
  };
  const look = async (kind = only) => {
    only = kind; const mine = ++turn, typed = box.value.trim();
    if (!typed) { hits.hidden = true; told.textContent = ''; return; }
    if (!engine) { hits.replaceChildren(make('li', 'Loading the index …', 'line')); hits.hidden = false; }
    let s;
    try { s = await ready(); } catch { if (mine === turn) { hits.replaceChildren(make('li', 'The index did not load. Check the connection and type again.', 'line')); hits.hidden = false; } return; }
    const film = only ? [] : await videos(typed, s.all.map(e => e.p)); if (mine !== turn) return;
    const r = s.find(typed, only), year = /^20(1[5-9]|2\d)$/.test(typed), rows = r.hits.map(h => row(h.u, h.c, h.t, h.h, h.s, r.words)), lead = r.hits[0]?.exact ? 1 : year ? 3 : 0;
    rows.splice(Math.min(lead, rows.length), 0, ...film);
    const n = r.total + film.length, said = n ? `${n.toLocaleString('en')} result${n === 1 ? '' : 's'}${r.total > r.hits.length ? `, the first ${r.hits.length} shown` : ''}` : whole ? 'Nothing found' : failed ? 'Nothing found' : 'Nothing in the titles. Searching the text …';
    const lines = [r.changed.length && `Not on this wiki: ${r.changed.map(c => c[0]).join(', ')}. Results for: ${r.changed.map(c => c[1]).join(', ')}`, r.some && 'No page has all these words. These have some of them', !n && whole && 'Fewer words, or a part of a word, may help', failed].filter(Boolean).map(t => make('li', t, 'line'));
    const more = make('li', said, 'line more'), files = `/wiki/files#${encodeURIComponent(typed)}`, pick = make('button', only ? 'All results' : 'Tests only');
    if (!only && /[\w-]\.[a-z]\w{0,4}$|_|\w\//i.test(typed)) rows.unshift(row(files, 'File', typed, '', 'Lists the project files with this in their name'));
    pick.type = 'button'; pick.onclick = e => { e.stopPropagation(); look(only ? undefined : 'Test'); box.focus(); };
    if (whole) more.append(pick, Object.assign(make('a', 'File names with these words'), { href: files }));
    hits.replaceChildren(...lines, ...rows, more); hits.scrollTop = 0; hits.hidden = false; told.textContent = said;
  };
  box.onfocus = () => { ready().catch(() => {}); if (box.value.trim() && hits.hidden) look(); };
  box.oninput = () => look(box.value.trim() ? only : undefined);
  form.onsubmit = async e => { e.preventDefault(); if (box.value.trim()) { await look(); $('li:not(.line) a', hits)?.click(); } };
  hits.onclick = e => { if (e.target.closest('a') && !e.ctrlKey && !e.metaKey && !e.shiftKey) { hits.hidden = true; box.blur(); } };
  form.onkeydown = e => {
    if (e.key === 'Escape' && !hits.hidden) { e.preventDefault(); box.focus(); hits.hidden = true; }
    if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && !hits.hidden) {
      const all = [box, ...$$('a, button', hits)], at = all.indexOf(document.activeElement);
      e.preventDefault(); all[(at + (e.key === 'ArrowDown' ? 1 : -1) + all.length) % all.length].focus();
    }
  };
  form.addEventListener('focusout', e => { if (e.relatedTarget && !form.contains(e.relatedTarget)) hits.hidden = true; });
  addEventListener('keydown', e => { if (e.key === '/' && !e.ctrlKey && !e.metaKey && !e.altKey && !e.target.closest('input,textarea,select,dialog')) { e.preventDefault(); box.focus(); box.select(); } });
  addEventListener('click', e => { if (!form.contains(e.target)) hits.hidden = true; });
  const asked = new URLSearchParams(location.search).get('search'); if (asked) { box.value = asked; box.focus({ preventScroll: true }); look(); }   // /wiki/all?search=speech: a name with several meanings opens the search
}

// Composites. fig.show draws another video's.
// Shown in its true proportions. Each pixel covers a whole number of the screen's pixels where there is room for that; otherwise the picture is made smaller smoothly, so that no pixel is left out.
const fitted = canvas => {
  const W = canvas.width, H = canvas.height, d = devicePixelRatio || 1, room = canvas.parentElement.clientWidth || 680, k = Math.min(room / W, innerHeight * .7 / H), whole = Math.floor(k * d) / d, crisp = k * d >= 2 || whole > .8 * k;
  canvas.style.width = Math.max(W * (crisp ? whole : k), Math.min(W, 120)) + 'px'; canvas.style.imageRendering = crisp ? 'pixelated' : 'auto';   // a very narrow one keeps a visible width, and only its top is shown
};
const sized = (canvas, w, n) => { canvas.width = Math.ceil(w); canvas.height = Math.ceil(n / w); fitted(canvas); };
addEventListener('resize', () => $$('.composite canvas').forEach(fitted));
async function composite(fig) {
  const canvas = $('canvas', fig), slider = $('input', fig), out = $('output', fig), link = $('.maker', fig), reset = $('[data-reset]', fig);
  let rgb, best, turn = 0;
  const draw = w => {   // widths can be fractional: row y starts at frame y * w
    const n = rgb.length / 3, W = Math.ceil(w), H = Math.ceil(n / w), img = new ImageData(W, H);
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      const i = Math.round(y * w) + x, o = (y * W + x) * 4;
      if (i < n) { img.data[o] = rgb[i * 3]; img.data[o + 1] = rgb[i * 3 + 1]; img.data[o + 2] = rgb[i * 3 + 2]; img.data[o + 3] = 255; }
    }
    sized(canvas, w, n); canvas.getContext('2d').putImageData(img, 0, 0);
    out.value = w; link.href = `/viewer#composites/${fig.dataset.key}@${w}`; reset.hidden = w === best;
  };
  fig.show = async (key, [src, frames, width], title) => {
    const mine = ++turn;
    let bytes;
    try { const r = await fetch(src); if (!r.ok) throw 0; bytes = new Uint8Array(await r.arrayBuffer()); }
    catch { if (mine === turn) out.value = 'did not load'; return; }
    if (mine !== turn) return;
    rgb = bytes; best = width; fig.dataset.key = key;
    slider.max = Math.max(Math.round(width * 1.1), Math.min(1200, Math.max(40, Math.round(width * 2.5)))); slider.value = Math.round(width);
    canvas.setAttribute('aria-label', `Composite of ${title}`);
    $('.count', fig).textContent = frames.toLocaleString('en');
    draw(width);
  };
  slider.oninput = () => rgb && draw(+slider.value);
  reset.onclick = () => { slider.value = Math.round(best); draw(best); slider.focus(); };
  const first = fig.next ?? [fig.dataset.key, [fig.dataset.src, +$('.count', fig).textContent.replaceAll(',', ''), +fig.dataset.width], fig.dataset.title];
  fig.show(...first);
}
const seen = new IntersectionObserver(list => list.forEach(e => { if (e.isIntersecting) { seen.unobserve(e.target); composite(e.target); } }), { rootMargin: '600px' });
$$('.composite').forEach(f => { sized($('canvas', f), +f.dataset.width, +$('.count', f).textContent.replaceAll(',', '')); seen.observe(f); });   // its room is kept before its colours arrive

// Videos: the picture, its buttons, and beside it the playlist of its series. A list is fetched when it comes near the screen, a video only when it is played.
const cache = {};
const json = url => cache[url] ??= fetch(url).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).catch(e => { delete cache[url]; throw e; });
const wanted = new URLSearchParams(location.search).get('video')?.match(/^\d{1,6}$/)?.[0];   // ?video=40220: the number to open in the page's player
const ROW = 60;   // the height of one row of a playlist, as in wiki.css
for (const fig of $$('figure.video')) {
  const video = $('video', fig), screen = $('.screen', fig), cover = $('.play', fig), badge = $('.badge', fig), queue = $('.queue', fig), status = $('[role=status]', fig);
  const play = () => { cover.hidden = true; video.play().catch(() => {}); };
  const flash = $('.flash', fig); let warned = false;   // a video that flashes does not start from the playlist until the reader has started one here: the warning is on its picture first
  cover.hidden = false; video.controls = false;
  cover.onclick = () => { play(); video.focus(); };
  video.onplay = () => { cover.hidden = true; if (!flash.hidden) warned = true; video.controls = true; for (const v of $$('video, audio')) if (v !== video) v.pause(); };
  video.addEventListener('error', e => { if (status && !window.elsewhere && (e.target === video || e.target === video.lastElementChild)) (status.textContent = "This video didn't load. Check the connection and try again."); }, true);
  if (!queue) continue;
  queue.hidden = false;

  const box = $('[data-go]', queue), on = $('[data-on]', queue), menu = $('[data-part]', queue), pane = $('.list', queue), rows = pane.firstElementChild, note = $('.note-first', fig), picture = $('[data-picture]', fig), follow = $('[data-follow]', fig);
  // A series comes in parts (seasons, or thousands), each with its own list: [name, address of the list, how many, first number, last number].
  const parts = JSON.parse(queue.dataset.parts), lists = [];
  const [part0, at0] = (queue.dataset.start ?? '0,0').split(',').map(Number);   // where the page begins
  let part = part0, list, at = at0, started = false;
  const where = () => !menu ? '' : 'titles' in queue.dataset ? ` in ${parts[part][0].toLowerCase()}` : ' in this part';
  // Both kinds of list, as {title, number, length, thumbnail, sources...}. Short clips are numbers and one address; the player's videos have their own details.
  const says = (d, i) => { const c = d.say[i]; return c === ' ' ? '' : c >= 'a' ? d.kinds[c.charCodeAt(0) - 97] : `the voice says ${c}`; };
  const spot = (i, c, r) => ({ x: c > 1 ? i % c / (c - 1) * 100 : 0, y: r > 1 ? Math.floor(i / c) / (r - 1) * 100 : 0 });
  const fetchPart = async p => lists[p] ??= await json(parts[p][1]).then(d => Array.isArray(d) ? d.map(v => ({ ...v, num: parseInt(v.n) }))
    : d.n.map((n, i) => ({ n: String(n), num: n, hear: `clip/${fig.dataset.clips}/${n}${parts.length > 1 ? `@${p}.${i}` : ''}`, t: d.title === '♐' ? `♐${n}` : `${d.title} ${n}`, s: { [d.end.slice(1).split('?')[0]]: d.base + (d.counted ? i : n) + d.end }, say: says(d, i), f: d.f,
      d: Array.isArray(d.d) ? d.d[i] : d.d, ...(d.sheet && { sheet: d.sheet, ...spot(i, d.sheet[1], d.sheet[2]) }) })));
  const load = async (p = part) => {
    const next = await fetchPart(p), fresh = next !== list; list = next; part = p; if (menu) menu.selectedIndex = p;
    if (!started && fig.dataset.key) at = Math.max(0, list.findIndex(v => v.k === fig.dataset.key));
    if (fresh) { rows.replaceChildren(); rows.style.height = list.length * ROW + 'px'; if (!started) reveal(true); fill(); }
    started = true;
  };
  // Only the rows in sight are made, so a list of 5,000 is as quick as a list of five.
  const reveal = middle => { const top = at * ROW, h = pane.clientHeight; if (middle) pane.scrollTop = top - (h - ROW) / 2; else if (top < pane.scrollTop) pane.scrollTop = top; else if (top + ROW > pane.scrollTop + h) pane.scrollTop = top + ROW - h; };
  const fill = () => {
    if (!list) return;
    const a = Math.max(0, Math.floor(pane.scrollTop / ROW) - 4), z = Math.min(list.length, Math.ceil((pane.scrollTop + pane.clientHeight) / ROW) + 4), have = new Map([...rows.children].map(b => [+b.dataset.i, b]));
    for (const [i, b] of have) if (i < a || i >= z) b.remove();
    for (let i = a; i < z; i++) {
      let b = have.get(i);
      if (!b) {
        const v = list[i], pic = document.createElement('i'), words = document.createElement('span'), name = document.createElement('b'), small = document.createElement('small');
        b = document.createElement('button'); b.dataset.i = i; b.style.top = i * ROW + 'px';
        if (v.x != null) { for (const [k, x] of [['x', v.x + '%'], ['y', v.y + '%'], ...(v.sheet ? [['sheet', `url(${v.sheet[0]})`], ['cols', v.sheet[1]], ['rows', v.sheet[2]]] : [])]) pic.style.setProperty('--' + k, x); pic.className = 'pic'; } else pic.hidden = true;
        if (v.d) pic.append(Object.assign(document.createElement('em'), { textContent: v.d }));
        name.textContent = sign(v.t); small.textContent = v.say ?? ''; words.append(name, small); b.append(pic, words); b.setAttribute('aria-label', [v.t, v.d, v.say].filter(Boolean).join(', '));
        rows.append(b);
      }
      b.toggleAttribute('aria-current', i === at);
    }
  };
  pane.onscroll = fill; new ResizeObserver(fill).observe(pane);
  // Page composites that show one video of this series follow the playlist, as does the one behind "Composite".
  const followers = () => $$('.composite').filter(f => list.some(v => v.k === f.dataset.key));
  const picturing = v => { for (const f of followers()) if (v.p) { if (f.show) f.show(v.k, v.p, v.t); else f.next = [v.k, v.p, v.t]; } if (picture) picture.disabled = !v.p; };
  const pick = (i, say = '', still) => {   // still: show it without starting it
    at = i;
    const v = list[at];
    flash.hidden = !v.f; if (v.f && !warned) still = true;
    video.replaceChildren(...['webm', 'mp4'].filter(k => v.s[k]).map(k => Object.assign(document.createElement('source'), { src: v.s[k], type: `video/${k}` })));
    for (const [k, x] of v.x == null ? [['sheet', 'none']] : [['x', v.x + '%'], ['y', v.y + '%'], ...(v.sheet ? [['sheet', `url(${v.sheet[0]})`], ['cols', v.sheet[1]], ['rows', v.sheet[2]]] : [])]) fig.style.setProperty('--' + k, x);   // its thumbnail, until the video has loaded
    video.load(); if (still) { cover.hidden = false; video.controls = false; } else play();
    $('.now b', fig).textContent = sign(v.t); $('.say', fig).textContent = v.say ?? ''; badge.textContent = v.d ?? ''; cover.setAttribute('aria-label', `Play ${v.t}${v.f ? '. Warning: the picture flashes' : ''}`);
    $('.open', fig).href = v.k ? `/viewer#${v.k}` : Object.values(v.s)[0];
    const deep = $('.deep', fig); if (deep) { deep.href = `/3d#${v.k}`; deep.hidden = !v.p; }
    const maker = $('.keys .maker', fig); if (maker) { maker.href = `/viewer#composites/${v.k}`; maker.hidden = !v.p; }
    const hear = $('.hear', fig); if (hear) { hear.href = `/wiki/sound-viewer#${v.hear ?? v.k}`; hear.hidden = !(v.hear || v.a); }   // silent series have no such link
    if (box) box.value = v.n;
    if (note) note.hidden = fig.dataset.key ? v.k !== fig.dataset.key : part !== part0 || at !== at0;
    status.textContent = sign(say || `${v.t}, ${(at + 1).toLocaleString('en')} of ${list.length.toLocaleString('en')}${where()}`);
    reveal(); fill(); picturing(v);
  };
  const act = f => async e => { e?.preventDefault(); try { await load(); await f(); } catch (x) { console.error(x); status.textContent = "The list didn't load. Check the connection and try again."; } };
  const step = d => act(async () => {   // past the end of a part, on to the next one
    if (!list[at + d]) { await load((part + d + parts.length) % parts.length); return pick(d > 0 ? 0 : list.length - 1); }
    pick(at + d);
  });
  const seek = (typed, still) => act(async () => {
    const n = parseInt(typed().replace(/[^\d]/g, ''));
    if (Number.isNaN(n)) { status.textContent = 'Type a number.'; return; }
    if ('titles' in queue.dataset) {   // titles are in no order and can repeat: look from here to the end, then from the start
      status.textContent = 'Looking…';
      for (let k = 0; k <= parts.length; k++) {
        const p = (part + k) % parts.length, l = await fetchPart(p), i = l.findIndex((v, i) => v.num === n && (k || i > at || !video.played.length));
        if (i >= 0) { await load(p); return pick(i, '', still); }
      }
      status.textContent = `None of these videos is called ♐\uFE0E${n}.`; return;
    }
    const off = ([, , , a, b]) => n < a ? a - n : n > b ? n - b : 0;
    await load(parts.reduce((best, p, i) => off(p) < off(parts[best]) ? i : best, 0));
    let best = 0; list.forEach((v, i) => { if (Math.abs(v.num - n) < Math.abs(list[best].num - n)) best = i; });
    if (list[best].num === n) return pick(best, '', still);
    let c = ''; if (queue.dataset.said) try { c = (await (cache[queue.dataset.said] ??= fetch(queue.dataset.said).then(r => { if (!r.ok) throw new Error(r.status); return r.text(); })))[n]?.trim() ?? ''; } catch { delete cache[queue.dataset.said]; }
    pick(best, `${n} is not held.${c ? ` Its character (calculated, clip lost) is ${c === '?' ? 'an extra sound of unknown content' : c}.` : ''} This is the nearest, ${list[best].t}.`, still);
  }), go = seek(() => box.value);
  const random = act(async () => {
    let r = Math.floor(Math.random() * parts.reduce((n, p) => n + p[2], 0)), p = 0;
    while (r >= parts[p][2]) r -= parts[p++][2];
    await load(p); pick(r);
  });
  fig.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if ('random' in b.dataset) random(); else if (b.dataset.step) step(+b.dataset.step)(); else if (b.dataset.i) act(() => pick(+b.dataset.i))();
  });
  if (menu) { menu.selectedIndex = part; menu.onchange = () => { const p = menu.selectedIndex; act(async () => { await load(p); pick(0); })(); }; }
  if (box) { box.value = $('.now b', fig).textContent.match(/\d+\D*$/)?.[0].trim() ?? ''; box.onfocus = () => box.select(); box.onchange = go; }
  fig.addEventListener('keydown', e => {   // N and P, as in the player; up and down in the number box
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.target === box) { if (e.key === 'Enter') { box.onchange = null; go(e); box.onchange = go; } else if (e.key === 'ArrowUp') step(1)(e); else if (e.key === 'ArrowDown') step(-1)(e); return; }
    if (e.key === 'n') step(1)(e); if (e.key === 'p') step(-1)(e);
  });
  on.checked = store.get('wiki-play-on') === '1';
  on.onchange = () => store.set('wiki-play-on', on.checked ? '1' : '0');
  video.onended = () => { if (on.checked) step(1)(); };
  video.addEventListener('playing', () => { if (on.checked && window.elsewhere) load().then(() => { const n = list[at + 1]; if (n) elsewhere.next(Object.values(n.s)[0]); }, () => {}); });
  if (picture) {   // opens and closes the composite under the video
    picture.hidden = false; picture.disabled = $('.deep', fig).hidden;
    picture.onclick = act(() => { follow.hidden = !follow.hidden; picture.setAttribute('aria-expanded', !follow.hidden); if (!follow.hidden) picturing(list[at]); });
  }
  const close = new IntersectionObserver(l => { if (l.some(e => e.isIntersecting)) { close.disconnect(); load().catch(() => { status.textContent = "The playlist didn't load. Check the connection, then press a button to try again."; }); } }, { rootMargin: '400px' });
  close.observe(fig);
  if (wanted && fig === $('figure.video .queue')?.closest('figure')) { seek(() => wanted, true)(); fig.scrollIntoView({ block: 'center' }); }   // from the search box
}


// 3D composites (::cloud). The engine is only fetched on pages that have one, and only those near the screen are kept running.
const spaces = $$('.cloud');
if (spaces.length) {
  let engine;
  const live = new Map(), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const near = new IntersectionObserver(list => list.forEach(async e => {
    const f = e.target; f.near = e.isIntersecting;
    if (!f.near && !live.has(f)) return;
    engine ??= new Promise((ok, no) => { const s = document.createElement('script'); s.src = document.body.dataset.engine; s.onload = ok; s.onerror = no; document.head.append(s); });
    const { src, dots, start } = f.dataset, picture = 'picture' in f.dataset;
    const got = live.has(f) || picture ? null : fetch(src).then(r => { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); });   // while the engine loads
    got?.catch(() => {});
    const failed = () => { $('.space', f).textContent = "This didn't load. Reload the page to try again."; };
    try { await engine; } catch { failed(); return; }
    const c = live.get(f);
    if (!f.near) return c?.stop();
    if (c) return c.start();
    const spin = $('[data-spin]', f), lit = $('[data-solid]', f), link = $('.maker', f), named = $$('[data-view]', f);
    const press = (b, yes) => b?.setAttribute('aria-pressed', yes);   // a plain one has no buttons and no link
    const cloud = new Cloud($('.space', f), { embedded: true, onstill: () => press(spin, false), onview: () => {
      if (link) link.href = `/3d#${f.dataset.key}@${[cloud.yaw, cloud.pitch, cloud.zoom, ...cloud.pan.some(v => Math.abs(v) >= .005) ? cloud.pan : []].map(x => +x.toFixed(2)).join(',')}${cloud.solid ? '@solid' : ''}`;
      named.forEach(b => press(b, false));
    } });
    live.set(f, cloud); if (cloud.canvas) cloud.canvas.style.opacity = 0;   // until there is something to draw, the still picture behind it is seen
    const light = yes => { cloud.set({ solid: yes }); if (lit) press(lit, yes); };
    const turn = yes => { if (cloud.turning && !yes) cloud.onview(); cloud.spin(yes); press(spin, yes); };
    f.onclick = e => {
      const b = e.target.closest('.turn button'); if (!b) return;
      const d = b.dataset;
      if (d.part) { const yes = b.getAttribute('aria-pressed') !== 'true'; cloud.part(+d.part, yes); press(b, yes); }
      else if ('solid' in d) { light(!cloud.solid); cloud.onview(); }
      else if ('spin' in d) turn(!cloud.turning);
      else if (d.zoom) cloud.look(cloud.yaw, cloud.pitch, cloud.zoom * d.zoom);
      else {
        turn(false);
        if (d.turn) cloud.look(...Cloud.VIEWS[d.turn], 1, [0, 0]);
        else { light('lit' in d); const [y, p, z = 1, ...pan] = d.view.split(',').map(Number); cloud.look(y, p, z, pan.length ? pan : [0, 0]); press(b, true); }
      }
    };
    if (start) { const [y, p, z = 1, ...pan] = start.split(',').map(Number); cloud.home = [y, p]; cloud.look(y, p, z, pan.length ? pan : [0, 0]); }
    cloud.name = `3D picture: ${f.dataset.title ?? $('figcaption b', f)?.textContent ?? ''}`; cloud.canvas?.setAttribute('aria-label', `${cloud.name}. Drag, or use the arrow keys, to turn it. Plus and minus zoom.`);
    try {
      if ('model' in f.dataset) cloud.loadModel(await got);
      else if (dots) cloud.loadDots(await got, +dots);
      else cloud.load(picture ? (await Cloud.picture(src)).rgb : new Uint8Array(await got));
    } catch { cloud.stop(); live.delete(f); failed(); return; }
    cloud.set({ size: cloud.colours < 3000 ? 5 : cloud.colours < 20000 ? 3 : cloud.colours < 150000 ? 2 : 1.2, fit: cloud.near.span < .5, solid: lit?.getAttribute('aria-pressed') === 'true' });
    if (start) cloud.onview();
    if (cloud.canvas) cloud.canvas.style.opacity = '';
    if ('turning' in f.dataset && !calm) turn(true);
  }), { rootMargin: '300px' });
  spaces.forEach(f => near.observe(f));
}

// The file list: show matching files and open their folders.
const find = document.getElementById('find');
if (find && document.getElementById('files')) {
  const said = $('#found'), folders = $$('#files .folder').map(f => { const name = f.firstElementChild.firstChild.textContent.toLowerCase(); return { f, items: $$('li', f).map(li => ({ li, text: `${name.trim()}${li.textContent.toLowerCase()}` })) }; });
  let wait;
  const filter = () => {
    const words = find.value.toLowerCase().split(/\s+/).filter(Boolean); let n = 0, few = 0;
    const found = folders.map(({ f, items }) => { let any = 0; for (const { li, text } of items) { const hit = words.every(w => text.includes(w)); if (li.hidden === hit) li.hidden = !hit; any += hit; } n += any; few += any > 0; return [f, any]; });
    for (const [f, any] of found) { f.hidden = !any; f.open = any > 0 && words.length > 0 && (few === 1 || n <= 300); }   // thousands of names at once are of no use, and slow
    said.textContent = words.length ? `${n.toLocaleString('en')} file${n === 1 ? '' : 's'} in ${few} folder${few === 1 ? '' : 's'}` : '';
    history.replaceState(history.state, '', words.length ? '#' + encodeURIComponent(find.value.trim()).replaceAll('%2F', '/') : location.pathname);
  };
  const asked = () => { let to = ''; try { to = decodeURIComponent(location.hash.slice(1)); } catch {} if (to && !document.getElementById(to)) { find.value = to; filter(); find.scrollIntoView({ block: 'start' }); } };   // a heading of the page is not a file name
  find.oninput = () => { clearTimeout(wait); wait = setTimeout(filter, 120); };
  addEventListener('hashchange', asked); asked();
}
// A link to the sources pane, or to something inside a folded block, opens it.
const pane = document.getElementById('sources');
const aimed = () => { try { return document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch { return null; } };
const openPane = () => { if (location.hash === '#sources' && pane) pane.open = true; const to = aimed(); for (let d = to?.closest('details:not([open])'); d; d = d.parentElement.closest('details:not([open])')) { d.open = true; to.scrollIntoView(); } };
openPane(); addEventListener('hashchange', openPane);
addEventListener('click', e => { const a = e.target.closest('main a[href*="#"]'); if (a && !e.defaultPrevented && a.href === location.href) setTimeout(openPane); });   // the same link a second time, after the block was closed

// The address of a section, a folded block or a citation: a press on the "#" beside it (made by build.py) copies it.
for (const a of [...$$('.mark'), ...$$('.lasting')]) {
  const of = a.matches('.mark') ? a.parentElement.textContent.trim() : a.closest('li').id.slice(5);
  a.title = 'Copy this address'; a.setAttribute('aria-label', `Copy the address of: ${of}`);
  a.onclick = async e => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault(); if (a.matches('.mark')) history.replaceState(history.state, '', a.hash);
    let done = true; try { await navigator.clipboard.writeText(a.href); } catch { done = false; }
    if (!done && a.matches('.lasting')) { location.href = a.href; return; }
    const said = Object.assign(document.createElement('span'), { className: 'marked', textContent: done ? 'Address copied' : 'The address is in the address bar' });
    said.setAttribute('role', 'status'); if (a.nextElementSibling?.matches('.marked')) a.nextElementSibling.remove(); a.after(said); setTimeout(() => said.remove(), 2500);
  };
}

// Commands: a button copies the whole block, ready to paste. Blocks that show what a program printed have none.
for (const code of $$('article pre > code')) {
  if (!/^\s*(\w+=\S+|python3?|PYTHON|node|sh|cd|mkdir|cp|git|curl|ffmpeg|yt-dlp|7z|cc|gcc|pip|export|blender)\b/.test(code.textContent)) continue;
  const box = Object.assign(document.createElement('div'), { className: 'commands' }), b = Object.assign(document.createElement('button'), { type: 'button', textContent: 'Copy' });
  b.setAttribute('aria-label', 'Copy the commands'); b.setAttribute('aria-live', 'polite');
  code.parentElement.replaceWith(box); box.append(code.parentElement, b);
  b.onclick = async () => {
    try { await navigator.clipboard.writeText(code.textContent.replace(/\uFE0E/g, '').trimEnd() + '\n'); b.textContent = 'Copied'; }
    catch { getSelection().selectAllChildren(code); b.textContent = 'Selected'; }
    setTimeout(() => b.textContent = 'Copy', 2000);
  };
}

// Where the reader is. On a wide screen the contents stand beside the text and mark the section; on a smaller one a bar at the top names it, once the contents are out of sight, and opens the list.
const rail = $('.rail');
if (rail) {
  const toc = $('.toc', rail), heads = $$('article > h2[id], article > h3[id], .entry h3[id]'), bar = document.createElement('details'), name = document.createElement('summary'), list = document.createElement('nav');
  bar.className = 'here'; bar.hidden = true; list.setAttribute('aria-label', 'Sections of this page');
  list.append(Object.assign(document.createElement('a'), { href: '#main', textContent: 'Top of the page' }), ...[...toc.children].filter(e => e.matches('a')).map(a => a.cloneNode(true)));
  const big = document.createElement('b'), small = document.createElement('span'); name.append(big, ' ', small); bar.append(name, list); rail.after(bar);
  const words = h => h ? [...h.childNodes].filter(n => !n.matches?.('.mark, .marked')).map(n => n.textContent).join('').trim() : '';
  let due, was;
  const look = () => {
    due = 0;
    const end = innerHeight + scrollY >= document.documentElement.scrollHeight - 4, line = end ? innerHeight * .8 : 90;
    let h2, h3; for (const h of heads) { if (!h.offsetParent) continue; if (h.getBoundingClientRect().top > line) break; if (h.tagName === 'H2') { h2 = h; h3 = null; } else h3 = h; }
    bar.hidden = !(h2 && rail.getBoundingClientRect().bottom < 0); if (bar.hidden) bar.open = false;
    if (was === (h3 ?? h2)) return; was = h3 ?? h2;
    big.textContent = words(h2); small.textContent = words(h3);
    for (const a of [...$$('a', toc), ...$$('a', list)]) { const id = decodeURIComponent(a.hash.slice(1)); if (id === h2?.id || id === h3?.id) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); }
    for (const s of $$('.sub', toc)) s.classList.toggle('now', s.previousElementSibling.hash === '#' + h2?.id);
    const now = $$('[aria-current]', toc).at(-1); if (now && toc.scrollHeight > toc.clientHeight) toc.scrollTop = now.offsetTop - toc.clientHeight / 2;
  };
  const soon = () => due ||= requestAnimationFrame(look);
  addEventListener('scroll', soon, { passive: true }); addEventListener('resize', soon); look();
  list.onclick = e => { if (e.target.closest('a')) bar.open = false; };
  bar.ontoggle = () => { if (bar.open) $('[aria-current]', list)?.scrollIntoView({ block: 'nearest' }); };
  addEventListener('click', e => { if (!bar.contains(e.target)) bar.open = false; });
  bar.onkeydown = e => { if (e.key === 'Escape' && bar.open) { bar.open = false; name.focus(); } };
}

// A table wider than the page can be scrolled with the keyboard too, and its edge shows that there is more.
const spill = new ResizeObserver(l => { for (const { target: t } of l) { const over = t.scrollWidth > t.clientWidth + 1; t.classList.toggle('spills', over); if (over) t.tabIndex = 0; else t.removeAttribute('tabindex'); } });
$$('article table').forEach(t => spill.observe(t));

// Printed pages need their pictures, which are otherwise fetched only when they come near the screen.
addEventListener('beforeprint', () => $$('main img[loading=lazy]').forEach(i => i.loading = 'eager'));

// A page with "filter:" in its header: show only the entries or table rows that have all the words, under their headings.
const sift = document.getElementById('sift');
if (sift) {
  const article = sift.parentElement, words = $('input', sift), all = $('button', sift), said = document.getElementById('sifted'), folds = $$('details.data', article);
  const items = $$('details.entry, tbody tr', article).filter(i => !i.parentElement.closest('details.entry, #sources')).map(el => ({ el, text: el.textContent.toLowerCase() }));
  let open;   // the folded blocks that were open before
  // "filter_with:" names pages that continue this one. Their rows are read once, at the first word typed, and the line below the box says how many match there.
  const others = JSON.parse(sift.dataset.with ?? '[]').map(([to, name]) => ({ to, name })); let asked;
  const read = async o => { const r = await fetch(`/wiki/${o.to}`); if (r.ok) o.rows = $$('article tbody tr', new DOMParser().parseFromString(await r.text(), 'text/html')).filter(i => !i.closest('#sources')).map(e => e.textContent.toLowerCase()); };
  const elsewhere = want => { for (const o of others) if (o.rows) said.append(' · ', Object.assign(document.createElement('a'), { href: `/wiki/${o.to}?filter=${encodeURIComponent(words.value.trim())}`, textContent: `${o.name}: ${o.rows.filter(t => want.every(w => t.includes(w))).length} of ${o.rows.length}` })); };
  sift.hidden = false;
  words.oninput = () => {
    const want = words.value.toLowerCase().split(/\s+/).filter(Boolean), on = want.length > 0, hits = items.filter(i => !(i.el.hidden = !want.every(w => i.text.includes(w))));
    if (on) open ??= folds.filter(f => f.open);
    for (const x of $$('.hit', article)) x.classList.remove('hit');
    for (const { el } of on ? hits : []) {
      let top = el; while (top.parentElement !== article) top = top.parentElement;
      if (top.classList.contains('hit')) continue;
      top.classList.add('hit');
      for (let h = top.previousElementSibling, level = 4; h && level > 2; h = h.previousElementSibling) {
        const l = /^H[23]$/.test(h.tagName) ? +h.tagName[1] : 9;
        if (l < level) { h.classList.add('hit'); level = l; }
      }
    }
    article.classList.toggle('sifting', on);
    for (const f of folds) f.open = on ? f.classList.contains('hit') : (open ?? []).includes(f);
    if (!on) open = null;
    said.textContent = on ? `${others.length ? 'This page: ' : ''}${hits.length} of ${items.length}${hits.length || others.length ? '' : '. This filter reads only what is on this page. The search box at the top reads every page and test.'}` : '';
    if (on && others.length) { elsewhere(want); if (!asked) { asked = true; Promise.allSettled(others.map(read)).then(() => words.oninput()); } }
  };
  if (all) all.onclick = () => { const o = all.textContent === 'Open all'; for (const e of $$('details.entry, details.whole', article)) e.open = o; all.textContent = o ? 'Close all' : 'Open all'; };
  addEventListener('hashchange', () => { if (words.value) { words.value = ''; words.oninput(); openPane(); } });
  words.value ||= new URLSearchParams(location.search).get('filter') ?? '';   // a link from a page that this one continues
  if (words.value) words.oninput();   // kept by the browser when going back
}

// "Find a page": show the pages that match.
const every = document.getElementById('every');
if (every) {
  const play = document.getElementById('playable'), which = document.getElementById('which'), found = document.getElementById('found'), picks = $$('#tags input'), how = document.getElementById('how');
  const filter = () => {
    const words = find.value.toLowerCase().split(/\s+/).filter(Boolean), tags = picks.filter(b => b.checked).map(b => b.value); let n = 0;
    document.getElementById('chosen').textContent = tags.length ? `: ${tags.join(how.value ? ' or ' : ', ')}` : '';
    for (const li of $$('li', every)) {   // the name of the section counts too: "twitter" finds the pages of that section
      const own = li.dataset.tags.split('|'), t = `${li.textContent} ${li.dataset.more ?? ''} ${own.join(' ')} ${$('h2', li.closest('section')).textContent}`.toLowerCase();
      li.hidden = !(words.every(w => t.includes(w)) && (how.value && tags.length ? tags.some(w => own.includes(w)) : tags.every(w => own.includes(w))) && (!play.checked || 'play' in li.dataset) && (!which.value || (which.value === 'ask' ? $('.ask', li) : li.dataset.state === which.value)));
      n += !li.hidden;
    }
    for (const u of $$('ul', every)) { u.hidden = !$('li:not([hidden])', u); if (u.previousElementSibling.tagName === 'H3') u.previousElementSibling.hidden = u.hidden; }
    for (const s of $$('section', every)) s.hidden = !$('li:not([hidden])', s);
    const on = words.length || tags.length || play.checked || which.value, to = new URLSearchParams();
    found.textContent = on ? n ? `${n} page${n === 1 ? '' : 's'}` : 'No page. This list has only titles and summaries. ' : '';
    if (on && !n && words.length) found.append(Object.assign(document.createElement('button'), { type: 'button', textContent: 'Search the whole text', onclick: e => { e.stopPropagation(); box.value = find.value; scrollTo(0, 0); box.focus(); box.oninput(); } }));
    const pane = document.getElementById('tags'); if (n && tags.length && pane.open) found.append(Object.assign(document.createElement('button'), { type: 'button', textContent: 'Show the list', onclick: () => { pane.open = false; every.scrollIntoView(); found.lastChild.remove(); } }));   // the open tags stand between this line and the pages
    clear.hidden = !on; $('.toc', every.parentElement).hidden = on;
    // The choice stands in the address, so that it can be shared.
    if (words.length) to.set('q', find.value.trim()); if (play.checked) to.set('videos', '1'); if (which.value) to.set('show', which.value); for (const t of tags) to.append('tag', t); if (how.value && tags.length) to.set('tags', 'any');
    history.replaceState(history.state, '', location.pathname + (`${to}` && `?${to}`) + (on ? '' : location.hash));
  };
  const clear = $('#clear'), given = new URLSearchParams(location.search);
  clear.onclick = () => { find.value = which.value = how.value = ''; play.checked = false; for (const b of picks) b.checked = false; filter(); find.focus(); };
  if (`${given}`) { find.value = given.get('q') ?? ''; play.checked = given.has('videos'); how.value = given.get('tags') === 'any' ? 'any' : ''; which.value = given.get('show') ?? ''; if (which.selectedIndex < 0) which.value = ''; for (const b of picks) b.checked = given.getAll('tag').some(t => t === b.value || t === b.dataset.was); }
  find.oninput = play.onchange = which.onchange = document.getElementById('tags').onchange = filter;
  filter();
}

// "Recent activity": what is new since the last visit from this browser. Visits less than half an hour apart count as one.
const since = $('#since');
if (since) {
  const lines = $$('.entry[data-t]'), newest = +(lines[0]?.dataset.t ?? 0), now = Date.now() / 1000;
  let seen = {}; try { seen = JSON.parse(store.get('wiki-activity')) ?? {}; } catch {}
  if (!(now - seen.at < 1800)) seen = { from: seen.last, last: newest };
  store.set('wiki-activity', JSON.stringify({ ...seen, last: newest, at: now }));
  if (seen.from) {
    const fresh = lines.filter(l => +l.dataset.t > seen.from), old = lines[fresh.length];
    since.textContent = fresh.length ? `${fresh.length} change${fresh.length === 1 ? '' : 's'} since the last visit to this page from this browser. ` : 'No change since the last visit to this page from this browser.';
    for (const l of fresh) l.classList.add('fresh');
    if (fresh.length && old) { old.id = 'seen'; since.append(Object.assign(document.createElement('a'), { href: '#seen', textContent: 'Go to the end of them' })); }
    since.hidden = false;
  }
}

// Pictures open on top of the page. Close with the button, Escape, a press outside the picture, or the browser's back button.
const isPicture = a => a && a.origin === location.origin && /\/wiki\/(file|picture|thumb)\//.test(a.pathname) && ($('img', a) || /\.(png|jpe?g|gif|webp|bmp)$/i.test(a.pathname));
const large = document.createElement('dialog');
large.className = 'large'; large.setAttribute('aria-label', 'Picture');
large.innerHTML = `<div class="bar"><span role="status"></span><button data-by="-1" aria-label="Previous picture">‹</button><button data-by="1" aria-label="Next picture">›</button>
<button data-zoom=".5" aria-label="Zoom out">−</button><button data-zoom="2" aria-label="Zoom in">+</button><button data-fit>1:1</button><button data-close aria-label="Close" title="Close (Esc)">×</button></div>
<div class="stage"></div><p class="words"></p>`;
document.body.append(large);
{
  const stage = $('.stage', large), words = $('.words', large), count = $('[role=status]', large), fitButton = $('[data-fit]', large);
  let set = [], at = 0, art, W, H, scale = 1, x = 0, y = 0, fitted = 1, from;
  const collect = () => $$('main img, main .composite:not([hidden]) canvas').filter(e => !e.closest('.gallery')).map(e => ({ e, a: e.closest('a') })).filter(({ e, a }) => e.matches('canvas') ? e.width > 1 : !a || isPicture(a));
  const place = () => {
    const w = stage.clientWidth, h = stage.clientHeight, over = (size, room) => Math.max(0, (size * scale - room) / 2);
    x = Math.max(-over(W, w), Math.min(over(W, w), x)); y = Math.max(-over(H, h), Math.min(over(H, h), y));
    Object.assign(art.style, { width: W * scale + 'px', height: H * scale + 'px', left: w / 2 + x - W * scale / 2 + 'px', top: h / 2 + y - H * scale / 2 + 'px', imageRendering: scale > 1 ? 'pixelated' : 'auto' });
    stage.classList.toggle('loose', scale > fitted * 1.01);
    const whole = Math.abs(scale - fitted) < .001 && Math.abs(scale - 1) > .001; fitButton.textContent = whole ? '1:1' : 'Fit'; fitButton.title = whole ? 'One pixel of the picture to one of the page' : 'The whole picture';
    const say = (set.length > 1 ? `${at + 1} of ${set.length}\n` : '') + `${scale * 100 < 10 ? (scale * 100).toFixed(1) : Math.round(scale * 100)}%`; if (count.textContent !== say) count.textContent = say;
  };
  const fit = () => { const k = Math.min(stage.clientWidth / W, stage.clientHeight / H); scale = fitted = k > 1 ? Math.min(16, Math.floor(k * devicePixelRatio) / devicePixelRatio) : k; x = y = 0; place(); };
  const zoom = (by, px = 0, py = 0) => {   // about a point measured from the middle of the stage
    const next = Math.max(Math.min(fitted, 1), Math.min(Math.max(32, fitted * 4), scale * by)), k = next / scale;
    x = px - (px - x) * k; y = py - (py - y) * k; scale = next; place();
  };
  const STEPS = [.03125, .0625, .125, .25, .5, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64];   // the buttons go by whole sizes, so that every pixel is equally large
  const stepTo = up => { const next = up ? STEPS.find(s => s > scale * 1.01) : STEPS.findLast(s => s < scale * .99); if (next) zoom((!up && next < fitted && fitted < scale ? fitted : next) / scale); };
  const mid = e => { const b = stage.getBoundingClientRect(); return [e.clientX - b.left - b.width / 2, e.clientY - b.top - b.height / 2]; };
  const show = i => {
    at = (i + set.length) % set.length;
    const { e, a } = set[at], full = a?.href ?? e?.currentSrc ?? e?.src;
    words.replaceChildren();
    if (e?.matches('canvas')) {
      art = document.createElement('canvas'); [W, H] = [art.width, art.height] = [e.width, e.height]; art.getContext('2d').drawImage(e, 0, 0);
    } else {
      art = new Image(); art.draggable = false; art.alt = e?.alt ?? a.textContent;
      const mine = art, known = +e?.getAttribute('width');
      W = known || e?.naturalWidth || 1; H = (known && +e.getAttribute('height')) || e?.naturalHeight || 1;
      if (known && e.complete && e.naturalWidth) { mine.src = e.currentSrc; const big = new Image(); big.onload = () => { if (art === mine) mine.src = full; }; big.src = full; }   // the page's copy first, then the original
      else { mine.onload = () => { if (art === mine) { W = mine.naturalWidth; H = mine.naturalHeight; fit(); } }; mine.src = full; }
      mine.onerror = () => { if (art === mine) words.prepend('This picture did not load. '); };
    }
    stage.replaceChildren(art); fit();
    const cap = e?.closest('figure') && $('figcaption', e.closest('figure'));
    if (e?.matches('canvas')) words.append(sign(`${e.getAttribute('aria-label')}, ${$('output', e.closest('figure')).value} frames wide. `), $('.maker', cap).cloneNode(true));
    else {
      if (cap) words.append(...[...cap.cloneNode(true).childNodes], ' '); else if (e?.alt) words.append(e.alt, ' ');
      words.append(Object.assign(document.createElement('a'), { href: full, textContent: 'Open the original file' }));
    }
    $$('[data-by]', large).forEach(b => b.hidden = set.length < 2);
  };
  const open = (i, again) => {
    from = document.activeElement;
    if (!again) history.pushState({ picture: i }, '');
    large.showModal(); show(i); $('[data-close]', large).focus();
  };
  const close = () => { if (history.state && 'picture' in history.state) history.back(); else large.close(); };
  const move = by => { if (set.length > 1) { show(at + by); history.replaceState({ picture: at }, ''); } };
  addEventListener('popstate', e => {
    if (e.state && 'picture' in e.state) { if (!large.open) { set = collect(); if (set[e.state.picture]) open(e.state.picture, true); } }
    else if (large.open) large.close();
  });
  large.addEventListener('cancel', e => { e.preventDefault(); close(); });
  large.addEventListener('close', () => { stage.replaceChildren(); from?.focus({ preventScroll: true }); });
  document.addEventListener('click', e => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || e.button || large.contains(e.target)) return;
    const button = e.target.closest('[data-large]'), a = e.target.closest('main a');
    const el = button ? $('canvas', button.closest('figure')) : e.target.closest('main img, main .composite canvas') ?? (isPicture(a) && $('img', a));
    if (!el && !isPicture(a)) return;
    set = collect(); let i = set.findIndex(s => s.e === el);
    if (i < 0) { if (!isPicture(a)) return; set = [{ a }]; i = 0; }   // a link in the text to a picture file
    e.preventDefault(); open(i, false);
  });
  large.onclick = e => {
    const d = e.target.closest('button')?.dataset;
    if (!d) return;
    if ('close' in d) close(); else if (d.by) move(+d.by); else if (d.zoom) stepTo(d.zoom > 1); else if (fitButton.textContent === '1:1') zoom(1 / scale); else fit();
  };
  large.onkeydown = e => {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const pan = { ArrowLeft: [80, 0], ArrowRight: [-80, 0], ArrowUp: [0, 80], ArrowDown: [0, -80] }[e.key];
    if (pan && (e.shiftKey || !pan[0])) { x += pan[0]; y += pan[1]; place(); }
    else if (pan) move(pan[0] > 0 ? -1 : 1);
    else if (e.key === '+' || e.key === '=') stepTo(true); else if (e.key === '-') stepTo(false); else if (e.key === '1') zoom(1 / scale); else if (e.key === '0') fit(); else return;
    e.preventDefault();
  };
  // Drag to move, two fingers or the wheel to zoom, a double press to zoom in or back, a sideways swipe for the next picture.
  const touches = new Map(); let moved = 0, start, wide = false;
  stage.onpointerdown = e => { stage.setPointerCapture(e.pointerId); touches.set(e.pointerId, [e.clientX, e.clientY]); if (touches.size === 1) { moved = 0; wide = false; start = { x: e.clientX, on: e.target === art }; } else wide = true; };
  stage.onpointermove = e => {
    const p = touches.get(e.pointerId); if (!p) return;
    if (touches.size === 2) {
      const o = [...touches].find(([id]) => id !== e.pointerId)[1], gap = (a, b) => Math.hypot(a - o[0], b - o[1]) || 1;
      zoom(gap(e.clientX, e.clientY) / gap(...p), ...mid({ clientX: (e.clientX + o[0]) / 2, clientY: (e.clientY + o[1]) / 2 }));
    } else { x += e.clientX - p[0]; y += e.clientY - p[1]; place(); }
    moved += Math.hypot(e.clientX - p[0], e.clientY - p[1]);
    touches.set(e.pointerId, [e.clientX, e.clientY]);
  };
  stage.onpointerup = e => {
    if (!touches.delete(e.pointerId) || touches.size) return;
    const across = e.clientX - start.x;
    if (moved < 8) { if (!start.on) close(); }
    else if (!wide && e.pointerType === 'touch' && !stage.classList.contains('loose') && Math.abs(across) > 60) move(across > 0 ? -1 : 1);
  };
  stage.onpointercancel = e => touches.delete(e.pointerId);
  stage.ondblclick = e => { if (!start.on) return; if (stage.classList.contains('loose')) fit(); else zoom(Math.max(2, 1 / scale), ...mid(e)); };
  stage.addEventListener('wheel', e => { e.preventDefault(); zoom(Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0015)), ...mid(e)); }, { passive: false });
  addEventListener('resize', () => { if (large.open) fit(); });
  // Coming back from a link in the viewer, or reloading, opens the same picture again.
  if (history.state && 'picture' in history.state) { set = collect(); if (set[history.state.picture]) open(history.state.picture, true); else history.replaceState(null, ''); }
}

// The small sound players in articles look the same in every browser: a flat dark bar. Without this script the browser's own player stays.
// Many of these sounds are harsh, so they begin at two fifths of the volume, and one stops when another starts.
const heard = $$('figure.sound audio'), minutes = s => { s = Math.floor(s || 0); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };
const DRAWN = { play: 'M3 1.6v12.8c0 .7.8 1.1 1.4.7l9.6-6.3c.5-.4.5-1.2 0-1.6L4.4.9C3.8.5 3 .9 3 1.6z', pause: 'M3 1h3.6v14H3zM9.4 1H13v14H9.4z',
  loud: 'M1 5.5v5h2.8L8 14.5v-13L3.8 5.5zM9.8 4.2a4.3 4.3 0 0 1 0 7.6V10a2.6 2.6 0 0 0 0-4zM9.8.9a7.5 7.5 0 0 1 0 14.2v-1.7a5.9 5.9 0 0 0 0-10.8z', still: 'M1 5.5v5h2.8L8 14.5v-13L3.8 5.5zM10 5.3l1-1 2 2 2-2 1 1-2 2 2 2-1 1-2-2-2 2-1-1 2-2z' };
for (const a of heard) {
  a.volume = .4; a.addEventListener('play', () => { for (const b of $$('video, audio')) if (b !== a) b.pause(); });
  const bar = document.createElement('div'), name = a.getAttribute('aria-label') || 'Sound'; bar.className = 'soundbar'; bar.setAttribute('role', 'group'); bar.setAttribute('aria-label', name);
  bar.innerHTML = '<button type="button" class="go"><svg viewBox="0 0 16 16" aria-hidden="true"><path/></svg></button><input type="range" class="at" min="0" max="1" step="any" value="0" aria-label="Position"><span class="clock"><b>0:00</b> / <span></span></span><input type="range" class="vol" min="0" max="1" step=".05" aria-label="Volume"><button type="button" class="mute"><svg viewBox="0 0 16 16" aria-hidden="true"><path/></svg></button>';
  const long = () => Number.isFinite(a.duration) ? a.duration : +a.dataset.long || 0;   // the page says how long it is: nothing is loaded before it is played
  const go = $('.go', bar), at = $('.at', bar), now = $('.clock b', bar), whole = $('.clock span', bar), vol = $('.vol', bar), mute = $('.mute', bar); let held = false;
  const show = () => {
    const d = long(), silent = a.muted || !a.volume;
    $('path', go).setAttribute('d', a.paused ? DRAWN.play : DRAWN.pause); go.setAttribute('aria-label', a.paused ? 'Play' : 'Pause');
    if (!held) at.value = d ? a.currentTime / d : 0; at.style.setProperty('--done', at.value * 100 + '%');
    at.setAttribute('aria-valuetext', `${minutes(held ? at.value * d : a.currentTime)} of ${minutes(d)}`);
    now.textContent = minutes(held ? at.value * d : a.currentTime); whole.textContent = d ? minutes(Math.round(d)) : '–:––';
    $('path', mute).setAttribute('d', silent ? DRAWN.still : DRAWN.loud); mute.setAttribute('aria-label', silent ? 'Sound on' : 'Sound off'); vol.value = silent ? 0 : a.volume; vol.style.setProperty('--done', vol.value * 100 + '%');
  };
  let frame; const run = () => { show(); if (!a.paused) frame = requestAnimationFrame(run); };
  go.onclick = () => a.paused ? a.play().catch(() => { whole.textContent = 'not available'; }) : a.pause();
  at.oninput = () => { held = true; show(); }; at.onchange = () => { if (long()) a.currentTime = at.value * long(); held = false; show(); };
  at.onkeydown = e => { const by = { ArrowLeft: -5, ArrowDown: -5, ArrowRight: 5, ArrowUp: 5 }[e.key]; if (by && long()) { e.preventDefault(); a.currentTime = Math.min(long(), Math.max(0, a.currentTime + by)); show(); } };
  vol.oninput = () => { a.muted = false; a.volume = +vol.value; }; mute.onclick = () => { if (a.muted || !a.volume) { a.muted = false; a.volume ||= .4; } else a.muted = true; };
  for (const e of ['pause', 'ended', 'loadedmetadata', 'durationchange', 'seeked', 'volumechange']) a.addEventListener(e, show);
  a.addEventListener('play', () => { cancelAnimationFrame(frame); run(); });
  a.controls = false; a.after(bar); show();
}

// "Take out one video", on the page about missing videos: the squares are read from the drawing just before the box, and the buttons take its place.
for (const box of $$('.tear')) {
  const fig = box.previousElementSibling, img = $('img', fig), W = 100, H = 60, N = W * H, cv = document.createElement('canvas'), bar = document.createElement('div'), said = document.createElement('p');
  const order = [...Array(N).keys()]; for (let i = N - 1, r = 7; i; i--) { r = r * 48271 % 2147483647; const j = r % (i + 1); [order[i], order[j]] = [order[j], order[i]]; }   // the same order every time
  let rgb, out = 0, room = false;
  const button = (text, act) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = text; b.onclick = () => { act(); draw(); }; bar.append(b); return b; };
  const more = [1, 10, 100].map(n => button(n === 1 ? 'Take out one video' : `Take out ${n}`, () => { out = Math.min(N / 2, out + n); })), make = button('Make room for them', () => { room = !room; }), back = button('Put all back', () => { out = 0; room = false; });
  const draw = () => {
    const gone = new Set(order.slice(0, out)), pic = new ImageData(W, H), put = (at, c) => pic.data.set([...c, 255], at * 4); let at = 0;
    for (let i = 0; i < N; i++) { if (!gone.has(i)) put(at++, rgb.subarray(i * 3, i * 3 + 3)); else if (room) put(at++, [255, 0, 200]); }
    while (at < N) put(at++, [12, 12, 12]);
    cv.getContext('2d').putImageData(pic, 0, 0); make.setAttribute('aria-pressed', room); make.disabled = back.disabled = !out; more.forEach(b => b.disabled = out >= N / 2);
    said.textContent = !out ? 'All 6,000 videos are in place.' : `${out.toLocaleString('en-GB')} of 6,000 taken out. ` + (room ? 'Every other video is back in its place. Pink marks the empty places.' : `The last video now stands ${out.toLocaleString('en-GB')} place${out > 1 ? 's' : ''} too early.`);
  };
  const size = () => { const d = devicePixelRatio || 1; cv.style.width = Math.max(1, Math.floor(Math.min(700, fig.clientWidth) * d / W)) * W / d + 'px'; };   // whole pixels
  const start = () => {
    const c = Object.assign(document.createElement('canvas'), { width: img.naturalWidth, height: img.naturalHeight }).getContext('2d'); c.drawImage(img, 0, 0);
    const all = c.getImageData(0, 0, 700, 480).data; rgb = new Uint8Array(N * 3); for (let i = 0; i < N; i++) { const q = ((52 + 3 + 7 * Math.floor(i / W)) * 700 + 3 + 7 * (i % W)) * 4; rgb.set(all.subarray(q, q + 3), i * 3); }
    cv.width = W; cv.height = H; cv.style.imageRendering = 'pixelated'; cv.style.display = 'block'; cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', 'The example picture, with the chosen number of videos taken out');
    bar.className = 'g-bar'; bar.style.paddingInline = 0; said.setAttribute('aria-live', 'polite'); fig.prepend(cv, bar, said); $('a', fig).hidden = true; size(); draw(); new ResizeObserver(size).observe(fig);
  };
  if (img.complete && img.naturalWidth) start(); else img.addEventListener('load', start, { once: true });
}
