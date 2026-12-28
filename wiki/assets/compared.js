// The tables on "All series compared" (made by analysis/compared-page/table.py), "All videos" (wiki/videolist.py) and "What was tried on what" (analysis/coverage/make.py): search, sort, filter, choose columns, open one row as a card, save as a file.
// The choice is kept in the address, so that a link can open a view: /wiki/compared?source=3D%20faces&sort=-length#the-table
//   a column's key = its filter; q = the search; sort = a key, with - for the reverse; cols = the groups of columns, if not the usual ones; row = the card of a row
//   data-file: the name of the file that "Save as TSV" makes. data-row on the first cell: the name of the row on the coverage page, where it differs
//   on the coverage page also view=words, and technique = the card of a technique, or with row the card of one cell
(() => {
const box = document.getElementById('compared'), table = box.querySelector('table'), body = table.tBodies[0];
const button = (textContent, onclick, more = {}) => make('button', { type: 'button', textContent, onclick, ...more });
const cols = [...table.tHead.rows[0].cells].map((th, i) => ({ th, i, key: th.dataset.k, group: th.dataset.g, kind: th.dataset.t, name: th.textContent }));
const rows = [...body.rows].map((tr, i) => ({ tr, i, cells: [...tr.cells], all: tr.textContent.toLowerCase(), name: tr.cells[0].textContent }));
const text = (r, c) => [...r.cells[c.i].childNodes].filter(n => n.tagName !== 'BUTTON').map(n => n.textContent).join('').trim(), value = (r, c) => r.cells[c.i].dataset.v ?? text(r, c);
// a table may bring its own boxes and its own word for an empty cell, as analysis/coverage/table.html does: data-groups (JSON, key to name), data-on (the boxes ticked at first, for wide screens and for phones), data-empty. data-lists: the cells are states, and link to lists under the table
const EMPTY = box.dataset.empty ?? 'not measured', GROUPS = box.dataset.groups ? JSON.parse(box.dataset.groups) : { picture: 'Picture', frames: 'Frames and speed', dots: 'Dots', sound: 'Sound', sharing: 'Sharing and state' };
const lists = 'lists' in box.dataset, wide = matchMedia('(min-width: 1000px)').matches;
const usual = (box.dataset.on ?? 'picture sound|picture').split('|')[wide ? 0 : 1].split(' ');
let order = { key: '', down: false }, card = {}, visible = rows;

// "1:30:00" -> 5400, "1,024" -> 1024
const number = s => s.includes(':') ? s.split(':').reduce((a, x) => a * 60 + Number(x), 0) : Number(s.replace(/[,\s]/g, ''));
function passes(r, c, want) {
  const t = text(r, c);
  if (want === EMPTY) return !t;
  if (c.kind === 'pick') return t === want || t.split('; ').includes(want);
  if (c.kind === 'num') {
    const v = parseFloat(value(r, c)), m = want.match(/^([<>]=?)\s*([\d:.,]+)$/), span = want.match(/^([\d:.,]+)\s*(?:-|–|to)\s*([\d:.,]+)$/);
    if (m) { const n = number(m[2]); return t !== '' && ({ '<': v < n, '>': v > n, '<=': v <= n, '>=': v >= n })[m[1]]; }
    if (span) return t !== '' && v >= number(span[1]) && v <= number(span[2]);
    if (/^[\d:.,]+$/.test(want)) return t !== '' && (v === number(want) || t === want);
  }
  return t.toLowerCase().includes(want.toLowerCase());
}

// the controls
const find = make('input', { type: 'search', placeholder: 'A name or any word', ariaLabel: 'Search every column' });
const found = make('span'); found.setAttribute('role', 'status');
const chips = make('p', { className: 'chips dim' }, found), shown = {};
const picked = make('summary'), choose = make('details', { className: 'choose', open: wide }, picked);
const boxes = make('div', { className: 'filter' }); choose.append(boxes);
for (const [g, name] of Object.entries(GROUPS)) boxes.append(make('label', {}, shown[g] = make('input', { type: 'checkbox', onchange: draw }), name));
const filters = button('Filters', () => { box.classList.toggle('bare'); draw(); });
const words = button('Words', () => { box.classList.toggle('signs'); draw(); });
const save = button('Save as TSV', () => {
  const on = cols.filter(c => !c.hide && c.key !== 'open');
  const lines = [on.map(c => c.name), ...visible.map(r => on.map(c => text(r, c) || (lists ? EMPTY : '')))];
  const a = make('a', { href: URL.createObjectURL(new Blob([lines.map(l => l.join('\t')).join('\n') + '\n'], { type: 'text/tab-separated-values' })), download: `${box.dataset.file ?? (lists ? 'coverage' : 'compared')}.tsv` });
  a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 10000);
}, { title: 'The rows and columns now shown, for a spreadsheet' });
const reset = button('Reset', () => open(''));
const wrap = make('div', { className: 'rolls' });
table.before(make('div', { className: 'filter bar' }, find, filters, ...(lists ? [words] : []), save, reset), choose, chips, wrap); wrap.append(table);
for (const c of cols) {
  if (c.key === 'open') continue;
  const press = button('', () => lists && c.i ? show({ technique: c.key }) : sort(c.key));
  press.append(make('span', { textContent: c.name }));
  if (c.kind === 'pick') {
    const n = {};
    for (const r of rows) for (const t of new Set(text(r, c) ? text(r, c).split('; ') : [EMPTY])) n[t] = (n[t] ?? 0) + 1;
    c.input = make('select', {}, new Option('all', ''), ...Object.keys(n).sort((a, b) => (a === EMPTY) - (b === EMPTY) || n[b] - n[a]).map(t => new Option(`${t} (${n[t]})`, t)));
  } else c.input = make('input', { type: 'text', placeholder: c.kind === 'num' ? 'e.g. >100' : 'contains' });
  c.input.setAttribute('aria-label', `Filter by ${c.name}`);
  c.input.oninput = draw;
  c.th.replaceChildren(press, c.input);
  if (c.kind === 'num') for (const r of [{ cells: { [c.i]: c.th } }, ...rows]) r.cells[c.i].classList.add('num');
}
if (!lists) for (const r of rows) {   // under a text, beside anything shorter
  const b = button('Details', () => show({ row: r.name }), { ariaLabel: `${r.name}: details, the whole row as a card` }), said = cols[1].key === 'shows';
  r.cells[1].classList.toggle('said', said); r.cells[1][said ? 'append' : 'prepend'](b);
}
function sort(key, down = order.key === key && !order.down) { order = { key, down }; draw(); }

function address() {
  const p = new URLSearchParams(), on = Object.keys(shown).filter(g => shown[g].checked);
  if (find.value.trim()) p.set('q', find.value.trim());
  for (const c of cols) if (c.input?.value.trim()) p.set(c.key, c.input.value.trim());
  if (order.key) p.set('sort', (order.down ? '-' : '') + order.key);
  if (on.join() !== Object.keys(shown).filter(g => usual.includes(g)).join()) p.set('cols', on.join(' ') || 'none');
  if (lists && !box.classList.contains('signs')) p.set('view', 'words');
  reset.disabled = !p.size;
  for (const k of ['row', 'technique']) if (card[k]) p.set(k, card[k]);
  return location.pathname + (p.size ? '?' + p.toString().replace(/\+/g, '%20') : '') + location.hash;
}
function draw() {
  const on = cols.filter(c => c.input && c.input.value.trim()), q = find.value.trim().toLowerCase();
  for (const r of rows) r.tr.hidden = !(r.all.includes(q) && on.every(c => passes(r, c, c.input.value.trim())));
  for (const c of cols) {
    const hide = !!c.group && !shown[c.group].checked && !on.includes(c) && order.key !== c.key;
    if (c.hide !== hide) { c.hide = hide; c.th.hidden = hide; for (const r of rows) r.cells[c.i].hidden = hide; }
    c.input?.classList.toggle('on', on.includes(c)); c.th.classList.toggle('on', on.includes(c));
    if (order.key === c.key) c.th.setAttribute('aria-sort', order.down ? 'descending' : 'ascending'); else c.th.removeAttribute('aria-sort');
  }
  const c = cols.find(c => c.key === order.key), sign = order.down ? -1 : 1;
  const sorted = !c ? rows : [...rows].sort((a, b) => {
    const x = value(a, c), y = value(b, c);
    if (!x || !y) return !x - !y;      // empty cells last, whichever way it is sorted
    return sign * (c.kind === 'num' ? parseFloat(x) - parseFloat(y) : x.localeCompare(y, 'en', { numeric: true }));
  });
  if (sorted.some((r, i) => body.rows[i] !== r.tr)) body.append(...sorted.map(r => r.tr));
  visible = sorted.filter(r => !r.tr.hidden);
  const all = cols.filter(c => c.group), seen = all.filter(c => !c.hide);
  found.textContent = `${visible.length} of ${rows.length} rows, ${seen.length} of ${all.length} ${lists ? 'techniques' : 'further columns'}`;
  const chip = (words, off) => button(words + ' ×', off, { ariaLabel: `Remove: ${words}` });
  chips.replaceChildren(found, ...on.map(c => chip(`${c.name}: ${c.input.value.trim()}`, () => { c.input.value = ''; draw(); })), ...(c ? [chip(`Sorted by ${c.name}${order.down ? ', reversed' : ''}`, () => { order = { key: '' }; draw(); })] : []));
  picked.textContent = 'Columns: ' + (Object.keys(shown).filter(g => shown[g].checked).map(g => GROUPS[g]).join(', ') || 'the first only');
  const signs = box.classList.contains('signs');
  words.setAttribute('aria-pressed', !signs); filters.hidden = signs; filters.setAttribute('aria-pressed', !box.classList.contains('bare'));
  history.replaceState(history.state, '', address());
}
function open(search) {
  const p = new URLSearchParams(search), by = p.get('sort') ?? '', groups = p.has('cols') ? p.get('cols').split(' ') : usual;
  find.value = p.get('q') ?? '';
  for (const c of cols) if (c.input) {
    const want = p.get(c.key) ?? ''; c.input.value = want;
    if (c.input.value !== want) { c.input.add(new Option(`${want} (0)`, want)); c.input.value = want; }   // an old address may ask for a value that no row has any more: no rows, and not all of them
  }
  for (const g in shown) shown[g].checked = groups.includes(g);
  if (lists) box.classList.toggle('signs', p.get('view') !== 'words');
  order = { key: cols.some(c => c.key === by.replace(/^-/, '')) ? by.replace(/^-/, '') : '', down: by.startsWith('-') };
  card = known({ row: p.get('row'), technique: p.get('technique') });
  draw(); fill();
  const first = cols.find(c => c.input?.value && c.i);   // bring the filtered column into view, beside the names
  wrap.scrollLeft = first ? first.th.offsetLeft - cols[0].th.offsetWidth : 0;
}

// the card: a whole row, a technique, or one cell
const sheet = make('dialog', { className: 'card' }); document.body.append(sheet);
const plain = s => s.replace(/\uFE0E/g, '');   // wiki.js adds this mark to the sign of Sagittarius
const known = to => ({ row: rows.find(r => plain(r.name) === plain(to.row ?? ''))?.name ?? '', technique: lists && cols.some(c => c.i && c.key === to.technique) ? to.technique : '' });
function show(to) {
  const was = sheet.open; card = known(to);
  if (was) history.replaceState(history.state, '', address()); else history.pushState({ card: true }, '', address());
  fill();
}
let keep = '';   // what was filtered or sorted from a card stays when the card is closed
function shut() { if (history.state?.card) { card = {}; keep = address(); history.back(); } else { card = {}; history.replaceState(null, '', address()); fill(); } }
sheet.oncancel = e => { e.preventDefault(); shut(); };
sheet.onclick = e => { if (e.target === sheet) shut(); };
addEventListener('popstate', () => {   // back and forward: only the card changes, or the whole view
  if (keep) { history.replaceState(history.state, '', keep); keep = ''; return fill(); }
  const p = new URLSearchParams(location.search), was = new URLSearchParams(address().split('#')[0].split('?')[1]), to = known({ row: p.get('row'), technique: p.get('technique') });
  for (const x of [p, was]) { x.delete('row'); x.delete('technique'); }
  if (p.toString() !== was.toString()) return open(location.search);
  card = to; fill();
});
const copy = id => { const e = document.getElementById(id)?.cloneNode(true); if (e) for (const x of [e, ...e.querySelectorAll('[id]')]) x.removeAttribute('id'); return e; };
const link = (textContent, href) => make('a', { textContent, href });
const line = (...inside) => make('p', {}, ...inside);
function fill() {
  const r = rows.find(r => r.name === card.row), c = cols.find(c => c.key === card.technique);
  if (!r && !c) { if (sheet.open) { sheet.close(); } return; }
  const inside = [], bar = make('div', { className: 'cardbar' });
  if (r) {
    const run = visible.includes(r) ? visible : rows, at = run.indexOf(r), go = step => () => { show({ ...card, row: run[at + step].name }); sheet.querySelector(`[data-step="${step}"]:not(:disabled), [data-shut]`).focus(); };
    for (const [step, name] of [[-1, 'Previous'], [1, 'Next']]) { const b = button(name, go(step), { disabled: !run[at + step], ariaLabel: `${name} row${run[at + step] ? ': ' + run[at + step].name : ''}` }); b.dataset.step = step; bar.append(b); }
    bar.append(make('span', { className: 'dim', textContent: `${at + 1} of ${run.length}` }));
  }
  const end = button('Close', shut); end.dataset.shut = ''; bar.append(end);
  if (r && !lists) {
    const open = r.cells[(cols.find(c => c.key === 'open') ?? cols[1]).i].cloneNode(true); open.querySelector('button')?.remove();
    inside.push(line(link('Page', r.cells[0].querySelector('a').href), ' ', ...open.childNodes, ' ', link('Tests made on it', `/wiki/coverage?row=${encodeURIComponent(r.cells[0].dataset.row || r.name)}#the-table`)));
    inside.at(-1).className = 'ways';
    for (const [g, name] of [['', ''], ...Object.entries(GROUPS)]) {
      if (name) inside.push(make('h3', { textContent: name }));
      const dl = make('dl');
      for (const c of cols) if (c.group === g && c.i && c.key !== 'open') dl.append(make('dt', { textContent: c.name }), make('dd', { textContent: text(r, c) || EMPTY, className: text(r, c) ? '' : 'dim' }));
      inside.push(dl);
    }
  } else if (r && !c) {
    const all = copy('v' + r.i), page = all.querySelector('p a'); all.querySelector('summary').remove(); all.querySelector('p').remove();
    inside.push(make('p', { className: 'ways' }, link('Page', page.href), ' ', link('Measurements', `/wiki/compared?row=${encodeURIComponent(r.name)}#the-table`)), make('p', { className: 'dim', textContent: document.querySelector(`#v${r.i} summary small`).textContent }), ...all.childNodes);
  } else if (r) {
    const t = `t${c.i - 1}`, state = text(r, c), td = r.cells[c.i], cell = td.querySelector('a')?.hash.slice(1), own = document.getElementById(cell);
    inside.push(make('p', { className: `sign ${td.className}`, textContent: state ? state[0].toUpperCase() + state.slice(1) : 'Does not apply: the video lacks what the technique needs' }));
    if (own?.tagName === 'LI' && /^v/.test(cell)) inside.push(line(...copy(cell).querySelector('.d').childNodes));
    else if (/^first-/.test(cell)) inside.push(line('No test is recorded. It is among the pairs to try first:'), make('blockquote', {}, ...own.closest('li').cloneNode(true).childNodes));
    else if (own?.tagName === 'SPAN') { const part = own.textContent.slice(own.querySelector('a').textContent.length).trim(); if (part) inside.push(line(`Covered: ${part.replace(/^\(|\)$/g, '')}.`)); inside.push(copy(t).querySelector('.limit')); }
    else if (state) inside.push(line('No test is recorded, although the video has what the technique needs.'), ...[copy(t).querySelector('.wait')].filter(Boolean));
    inside.push(make('h3', { textContent: 'The technique' }), line(document.querySelector(`#${t} p`).textContent));
    inside.push(make('p', { className: 'ways' }, button(`Everything tried on ${r.name}`, () => show({ row: r.name })), ' ', button('This technique on every video', () => show({ technique: c.key }))));
  } else {
    const all = copy(`t${c.i - 1}`), pick = c.input.cloneNode(true); all.querySelector('summary').remove();
    pick.value = c.input.value; pick.className = ''; pick.oninput = () => { c.input.value = pick.value; draw(); };
    inside.push(all.firstChild, make('div', { className: 'filter' }, make('label', {}, 'Rows shown: ', pick), button('Sort the table by this', () => { sort(c.key); shut(); })), ...all.childNodes);
  }
  for (const x of inside) for (const e of x.querySelectorAll?.('[id]') ?? []) e.removeAttribute('id');
  const title = make('h2', { textContent: [r?.name, c?.name].filter(Boolean).join(': ') });
  sheet.replaceChildren(bar, title, ...inside); sheet.setAttribute('aria-label', title.textContent); sheet.scrollTop = 0;
  if (!sheet.open) { sheet.showModal(); end.focus(); }
}
const target = hash => { const m = hash.match(/^#(?:v(\d+)(?:-(\d+))?|t(\d+))$/); return m && { row: rows[m[1]]?.name, technique: cols[+(m[2] ?? m[3] ?? -1) + 1]?.key }; };
if (lists) {
  // one press on a cell opens its card. Tab reaches one cell, and the arrow keys go to the others
  const links = [...body.querySelectorAll('td a')]; for (const a of links) a.tabIndex = -1; let stop = links[0]; if (stop) stop.tabIndex = 0;
  const cellOf = td => ({ r: rows.find(r => r.tr === td.parentElement), c: cols[td.cellIndex] });
  body.addEventListener('click', e => {
    const td = e.target.closest('td, th'); if (!td || e.ctrlKey || e.metaKey || e.shiftKey || !td.textContent) return;
    e.preventDefault(); const { r, c } = cellOf(td); show({ row: r.name, technique: c.i ? c.key : '' });
  });
  const name = e => { const td = e.target.closest('td'); if (td && !td.title) { const { r, c } = cellOf(td); td.title = `${r.name}, ${c.name}: ${text(r, c) || EMPTY}`; } };
  body.addEventListener('mouseover', name);
  body.addEventListener('focusin', e => { const a = e.target.closest('td a'); if (a) { stop.tabIndex = -1; (stop = a).tabIndex = 0; } });
  body.addEventListener('keydown', e => {
    const td = e.target.closest('td'), step = { ArrowLeft: [0, -1], ArrowRight: [0, 1], ArrowUp: [-1, 0], ArrowDown: [1, 0] }[e.key]; if (!td || !step) return;
    e.preventDefault(); const seen = cols.filter(c => !c.hide); let y = visible.findIndex(r => r.tr === td.parentElement), x = seen.findIndex(c => c.i === td.cellIndex);
    for (;;) { y += step[0]; x += step[1]; const a = x > 0 && visible[y] && seen[x] && visible[y].cells[seen[x].i].querySelector('a'); if (a) return a.focus(); if (x < 1 || !visible[y] || !seen[x]) return; }
  });
  sheet.addEventListener('click', e => { const a = e.target.closest('a'), to = a?.pathname === location.pathname && target(a.hash); if (to && !e.ctrlKey && !e.metaKey && !e.shiftKey) { e.preventDefault(); show(to); } });
}
find.oninput = draw;
box.classList.add('ready'); if (!wide) box.classList.add('bare');
open(location.search);
// links in the article that open a view of the table
document.addEventListener('click', e => {
  const a = e.target.closest?.(`a[href*="${location.pathname.split("/").pop()}?"]`);
  if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button) return;
  e.preventDefault();
  const to = new URL(a.href); history.pushState(new URLSearchParams(to.search).has('row') ? { card: true } : null, '', to.pathname + to.search + to.hash);
  open(to.search);
  document.getElementById('the-table')?.scrollIntoView();
});
})();
