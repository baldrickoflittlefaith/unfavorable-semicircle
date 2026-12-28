// What the 3D viewer (/3d) and the sound viewer (/wiki/sound-viewer) have in common with the player: the list to choose from, the search in the header, the description of an item,
// the signs on the buttons. The looks are in shared.css; the player has its own, inside its page (viewer/web/index.html).
'use strict';
const Shared = (() => {
const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
const groupBy = (xs, key) => xs.reduce((m, x) => m.set(key(x), [...(m.get(key(x)) ?? []), x]), new Map());
const count = (n, word = 'video') => `${n} ${word}${n === 1 ? '' : 's'}`;
const sign = s => s.replace(/♐(?!\uFE0E)/g, '♐\uFE0E'), small = matchMedia('(max-width:760px)');
// ---- The list to choose from: a field and a list that look like one element.
// groups: [{ name, items }]. An item has a title, a key (absent if it only holds others), more (a dim remark), words (further words that find it) and
// of (the items folded away in it, with ofName for the line that unfolds them). now() gives the key shown at present, go(item) opens one.
// The player does not use the last two: label() names what is shown, where that says more than the list, and also(typed) promises further items from elsewhere, as { name, items }, or gives nothing.
const bare = s => s.normalize('NFKD').toLowerCase().replace(/[♐⊕\uFE0E\uFE0F*“”"(),:·]/g, ' ').replace(/\s+/g, ' ').trim();
function chooser(box, { id, name, unit, groups, now, go, nothing, label, also }) {
  const input = el('input', { type: 'text', id, title: 'Opens the list. Typing part of a name or a number shortens it.', autocomplete: 'off', spellcheck: false, enterKeyHint: 'go', placeholder: 'Type a name' });
  const list = el('div', { id: `${id}-list`, role: 'listbox', ariaLabel: name }), fits = el('div', { className: 'fits', role: 'status' }), pop = el('div', { className: 'pop', hidden: true }, fits, list);
  for (const [k, x] of Object.entries({ role: 'combobox', 'aria-expanded': 'false', 'aria-controls': list.id, 'aria-autocomplete': 'list', autocapitalize: 'off', autocorrect: 'off' })) input.setAttribute(k, x);
  pop.tabIndex = -1; box.append(input, pop);
  const all = groups.flatMap(g => g.items.flatMap(x => [x, ...x.of ?? []].map(y => { y.group = g; y.home = y === x ? null : x; return y; }))).filter(x => x.key);
  const opened = new Set(), find = key => all.find(x => x.key === key);
  let rows = [], at = -1, read = false, sought = '', eager = false;
  const prepare = () => { if (!read) for (const x of all) { x.plain = bare(x.title); x.text = bare(`${x.title} ${x.words?.() ?? ''} ${x.group.name}`); x.split = x.text.split(/[^\p{L}\p{N}]+/u); } read = true; };
  function search(typed) {   // every word must fit. A number means that number, or, if there is none, numbers that begin with it
    prepare();
    const said = bare(typed), asked = said.split(' ').filter(Boolean);
    const fit = whole => all.filter(x => asked.every(w => /^\d+$/.test(w) ? x.split.some(y => whole ? y === w : y.startsWith(w)) : w.length < 4 ? x.split.some(y => y.startsWith(w)) : x.text.includes(w) || w.length > 5 && x.file?.includes(w)));
    const exact = fit(true), found = exact.length ? exact : fit(false);
    const rank = x => x.plain === said ? 0 : x.plain.startsWith(said) ? 1 : ` ${x.plain}`.includes(` ${said}`) ? 2 : asked.every(w => x.plain.includes(w)) ? 3 : 4;
    const by = groupBy(found.map(x => ({ x, r: rank(x) })), f => f.x.group);
    return { count: found.length, groups: [...by].map(([g, fs]) => ({ name: g.name, best: Math.min(...fs.map(f => f.r)), rows: fs.sort((a, b) => a.r - b.r).map(f => ({ x: f.x })) })).sort((a, b) => a.best - b.best) };
  }
  const folded = () => groups.map(g => ({ name: g.name, rows: g.items.flatMap(x => [...x.key ? [{ x }] : [], ...x.of?.length ? [{ x, fold: true }, ...opened.has(x) ? x.of.map(y => ({ x: y, in: true })) : []] : []]) }));
  function show(typed, further) {
    if (sought !== typed) eager = false; sought = typed; const given = typed.trim() ? search(typed) : { groups: folded(), count: 0 }, present = now(), moved = at > 0; rows = [];
    if (further?.items.length) { given.count += further.items.length; given.groups[moved ? 'push' : 'unshift']({ name: further.name, rows: further.items.map(x => ({ x })) }); }
    const waiting = !further && typed.trim() ? also?.(typed) : null;
    list.replaceChildren(...given.groups.map((g, i) => {
      const head = el('div', { className: 'head', id: `${id}-g${i}`, textContent: g.name }), part = el('div', { role: 'group' }, head);
      part.setAttribute('aria-labelledby', head.id);
      for (const r of g.rows) {
        const k = rows.push(r) - 1, open = r.fold && opened.has(r.x);
        r.node = el('div', { id: `${id}-${k}`, role: 'option', className: r.fold ? `fold${open ? ' open' : ''}` : r.in ? 'in' : '' }, el('span', { textContent: r.fold ? r.x.ofName : r.x.title }));
        if (!r.fold && r.x.more) r.node.append(el('small', { textContent: r.x.more }));
        if (r.fold) r.node.setAttribute('aria-label', `${r.x.ofName}${r.x.key ? ` of ${r.x.title}` : ''}, ${open ? 'shown; choosing this line folds them away' : 'folded away; choosing this line shows them'}`);
        r.node.setAttribute('aria-selected', !r.fold && r.x.key === present); r.node.onclick = () => take(k); part.append(r.node);
      }
      return part;
    }));
    fits.replaceChildren(...typed.trim() ? given.count ? [waiting || further?.items.length ? `${given.count} found${waiting ? ', searching the numbers…' : ''}` : `${given.count} of ${all.length} ${unit}`] : waiting ? ['Searching the numbers…'] : nothing : [`${all.length} ${unit}`]);
    pop.hidden = false; input.setAttribute('aria-expanded', 'true'); room();
    waiting?.catch(() => null).then(found => { if (sought === typed && !pop.hidden) { const was = at; show(typed, found ?? { items: [] }); if (was > 0) mark(was); else if (eager) take(0); } });
    const here = typed.trim() ? 0 : Math.max(0, rows.findIndex(r => !r.fold && r.x.key === present));
    if (typed.trim()) pop.scrollTop = 0;
    mark(here); if (!typed.trim() && rows[here]) {   // the present one in the middle, and a whole line under the heading
      const top = rows[here].node.offsetTop - pop.clientHeight / 2 - 10, first = rows.find(r => r.node.offsetTop - 60 >= top); pop.scrollTop = top > 0 && first ? first.node.offsetTop - 60 : 0;
    }
  }
  function mark(k) {
    rows[at]?.node.classList.remove('on'); at = k; const r = rows[k];
    if (!r) return input.removeAttribute('aria-activedescendant');
    r.node.classList.add('on'); input.setAttribute('aria-activedescendant', r.node.id); r.node.scrollIntoView({ block: 'nearest' });
  }
  function take(k) {
    const r = rows[k]; if (!r) return;
    if (r.fold) { const top = pop.scrollTop; if (!opened.delete(r.x)) opened.add(r.x); show(''); mark(rows.findIndex(s => s.fold && s.x === r.x)); pop.scrollTop = top; return; }
    shut(); input.blur(); go(r.x);
  }
  // The list ends above the edge of the window, or above the keyboard of a phone.
  function room() { const w = visualViewport, end = w ? w.offsetTop + w.height : innerHeight; pop.style.maxHeight = Math.max(200, Math.min(560, end - input.getBoundingClientRect().bottom - 10)) + 'px'; }
  function say() { if (pop.hidden) input.value = label?.() ?? find(now())?.title ?? ''; }
  function shut() { pop.hidden = true; input.setAttribute('aria-expanded', 'false'); input.removeAttribute('aria-activedescendant'); say(); }
  function start() {
    if (!pop.hidden) return;
    const x = find(now()); opened.clear(); if (x?.home) opened.add(x.home);
    if (small.matches) box.parentNode.scrollIntoView({ block: 'start' });   // room for the list above the keyboard
    input.value = ''; show('');   // an empty field says that a name can be typed; the present name comes back when the list closes
  }
  input.onfocus = start; input.onclick = start; input.onblur = shut; input.oninput = () => show(input.value);
  pop.onmousedown = e => e.preventDefault();   // the field keeps the focus
  addEventListener('pointerdown', e => { if (!pop.hidden && !box.contains(e.target)) input.blur(); });
  visualViewport?.addEventListener('resize', () => { if (!pop.hidden) { room(); rows[at]?.node.scrollIntoView({ block: 'nearest' }); } });
  input.onkeydown = e => {
    e.stopPropagation();
    const by = { ArrowDown: 1, ArrowUp: -1, PageDown: 8, PageUp: -8 }[e.key], n = rows.length;
    if (by) { e.preventDefault(); if (pop.hidden) start(); else if (n) mark(Math.abs(by) === 1 ? (at + by + n) % n : Math.max(0, Math.min(n - 1, at + by))); }
    else if (e.key === 'Enter') { e.preventDefault(); if (pop.hidden) start(); else if (rows.length) take(at); else eager = true; }
    else if (e.key === 'Escape' && !pop.hidden) { e.preventDefault(); shut(); input.select(); }
  };
  return { say, open: () => { input.focus(); start(); }, refresh: () => { read = false; if (!pop.hidden && sought.trim()) show(input.value); } };
}

// ---- The search of the wiki in the header. It reads the titles, other names, headings and summaries of the pages; the search on the wiki's own pages reads their whole text as well.
function siteSearch(form) {
  const box = form.querySelector('input'), hits = form.querySelector('ul'); let index = null;
  const look = async () => {
    const typed = bare(box.value); if (!typed) { hits.hidden = true; return; }
    try { index ??= await fetch('/wiki/search.json').then(r => r.ok ? r.json() : Promise.reject()); } catch { hits.replaceChildren(el('li', { className: 'line', textContent: 'The index did not load. Check the connection and type again.' })); hits.hidden = false; return; }
    if (typed !== bare(box.value)) return;
    const words = typed.split(' '), found = [];
    for (const p of index) {
      const title = p.plain ??= bare(p.t), names = p.names ??= bare((p.k ?? []).join(' ')), rest = p.rest ??= bare(`${p.s} ${(p.h ?? []).map(h => h[1]).join(' ')} ${p.c}`);
      if (!words.every(w => title.includes(w) || names.includes(w) || rest.includes(w))) continue;
      const r = title === typed ? 0 : title.startsWith(typed) ? 1 : ` ${title}`.includes(` ${typed}`) ? 2 : words.every(w => ` ${title}`.includes(` ${w}`)) ? 3 : words.every(w => title.includes(w) || names.includes(w)) ? 4 : 5;
      found.push({ p, r: r + (p.u.includes('#') ? .5 : 0) });
    }
    found.sort((a, b) => a.r - b.r);
    hits.replaceChildren(...found.slice(0, 12).map(({ p }) => el('li', {}, el('a', { href: p.u }, el('span', { className: 'kind', textContent: p.c }), el('b', { textContent: p.t }), el('small', { textContent: p.s })))),
      el('li', { className: 'line', role: 'status', textContent: found.length ? `${count(found.length, 'result')}${found.length > 12 ? ', the first 12 shown' : ''} in titles, headings and summaries` : 'Nothing found in titles, headings and summaries' }));
    hits.scrollTop = 0; hits.hidden = false;
  };
  box.oninput = look; box.onfocus = look;
  form.onsubmit = async e => { e.preventDefault(); await look(); if (!hits.hidden) hits.querySelector('a')?.click(); };
  form.onkeydown = e => {
    e.stopPropagation();
    if (e.key === 'Escape' && !hits.hidden) { e.preventDefault(); box.focus(); hits.hidden = true; }
    if (/^Arrow(Up|Down)$/.test(e.key) && !hits.hidden) { const all = [box, ...hits.querySelectorAll('a')]; e.preventDefault(); all[(all.indexOf(document.activeElement) + (e.key === 'ArrowDown' ? 1 : -1) + all.length) % all.length].focus(); }
  };
  addEventListener('click', e => { if (!form.contains(e.target)) hits.hidden = true; });
}

// ---- What an item is, for a reader who knows nothing of the subject, from viewer/descriptions.py; and the page that describes it, from there or from wiki/build.py. Both lists may be missing.
let said = { items: {}, tools: {}, pages: {} }, about = {};
const read = (url, put) => fetch(url).then(r => r.ok ? r.json() : Promise.reject()).then(put).catch(() => {});
const facts = Promise.all([read('/3d/descriptions.json', s => { said = s; }), read('/wiki/about.json', a => { about = a; })]);
const page = key => said.items[key]?.slice(1) ?? about[key];   // [address, title]
const pageNamed = title => Object.values(about).find(([, t]) => t === title);
// A description in two parts, the first sentence and the rest. pages: the titles of the pages that it names.
function parted(words, pages) {
  const all = sign(words.replace(/=([a-z0-9-]+)/g, (_, page) => pages[page])), end = [...all.matchAll(/[.?]["”]?(?= [^a-z])/g)].map(m => m.index + m[0].length).find(n => n > 60) ?? all.length;
  return [all.slice(0, end), all.slice(end)];
}
// Fills a paragraph with both. The rest is folded on a small screen.
function describe(p, key) {
  const [words] = said.items[key] ?? []; p.hidden = !words; if (!words) return;
  const [first, rest] = parted(words, said.pages);
  p.className = `v-said${rest ? ' folded' : ''}`;
  p.replaceChildren(first, el('span', { textContent: rest }), el('button', { type: 'button', textContent: 'Show the whole description', onclick: () => { p.classList.remove('folded'); } }));
}
const links = (list, rows) => list.replaceChildren(...rows.filter(Boolean).map(([href, textContent, props]) => el('li', {}, el('a', { href, textContent, ...props }))));

// ---- The signs on the buttons
const DRAWN = { play: 'M3 1.6v12.8c0 .7.8 1.1 1.4.7l9.6-6.3c.5-.4.5-1.2 0-1.6L4.4.9C3.8.5 3 .9 3 1.6z', pause: 'M3 1h3.6v14H3zM9.4 1H13v14H9.4z',
  loud: 'M1 5.5v5h2.8L8 14.5v-13L3.8 5.5zM9.8 4.2a4.3 4.3 0 0 1 0 7.6V10a2.6 2.6 0 0 0 0-4zM9.8.9a7.5 7.5 0 0 1 0 14.2v-1.7a5.9 5.9 0 0 0 0-10.8z', still: 'M1 5.5v5h2.8L8 14.5v-13L3.8 5.5zM10 5.3l1-1 2 2 2-2 1 1-2 2 2 2-1 1-2-2-2 2-1-1 2-2z' };
const draw = (d, how = '') => `<svg class="${how}" viewBox="${how ? '0 0 16 16' : '0 0 24 24'}" aria-hidden="true"><path d="${d}"/></svg>`;
const signs = { play: draw(DRAWN.play, 'full'), pause: draw(DRAWN.pause, 'full'), loud: draw(DRAWN.loud, 'full'), still: draw(DRAWN.still, 'full'), full: draw('M9 4H4v5M15 4h5v5M9 20H4v-5M15 20h5v-5') };
const knob = e => e.style.setProperty('--at', `${(e.value - e.min) / ((e.max - e.min) || 1) * 100}%`);   // the line of a slider is white up to the knob

return { el, sign, bare, small, chooser, siteSearch, facts, page, pageNamed, parted, describe, links, signs, knob };
})();
