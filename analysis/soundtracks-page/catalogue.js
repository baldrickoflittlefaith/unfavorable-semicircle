// The table on "The soundtracks": search, choose a class, kind or channel, sort, play a short clip. table.py makes the table.
// The choice is kept in the address, so that a link can open a view: /wiki/soundtracks?class=Unexplained&sort=-length#every-series-and-single-video
(() => {
const box = document.getElementById('catalogue'), table = box.querySelector('table'), body = table.tBodies[0], anchor = 'every-series-and-single-video';
const make = (tag, set = {}, ...inside) => { const e = Object.assign(document.createElement(tag), set); e.append(...inside); return e; };
const heads = [...table.tHead.rows[0].cells], at = Object.fromEntries(heads.map((th, i) => [th.dataset.k, i]));
const rows = [...body.rows].map(tr => ({ tr, cells: [...tr.cells], all: tr.textContent.toLowerCase() }));
const text = (r, k) => r.cells[at[k]].textContent.trim();
const PICK = { class: 'Class', kind: 'Kind', channel: 'Channel' }, picks = {};
let order = { key: '', down: false };

const find = make('input', { type: 'search', placeholder: 'A name or any word' });
const bar = make('div', { className: 'bar' }, make('label', {}, 'Search', find));
for (const [k, name] of Object.entries(PICK)) {
  const n = new Map();
  for (const r of rows) for (const t of text(r, k).split('; ')) n.set(t, (n.get(t) ?? 0) + 1);
  picks[k] = make('select', { onchange: draw }, new Option('all', ''), ...[...n].map(([t, c]) => new Option(`${t} (${c})`, t)));
  bar.append(make('label', {}, name, picks[k]));
}
const sort = make('select', {}, new Option('order of the channels', ''), new Option('name', 'name'), new Option('longest first', '-length'), new Option('shortest first', 'length'), new Option('most sound first', '-sound'));
sort.onchange = () => { order = { key: sort.value.replace('-', ''), down: sort.value.startsWith('-') }; draw(); };
const more = make('input', { type: 'checkbox', onchange: draw });
const loops = make('input', { type: 'checkbox', onchange: draw });
const found = make('p', { className: 'dim' }); found.setAttribute('role', 'status');
bar.append(make('label', {}, 'Sort by', sort), make('label', { className: 'tick' }, loops, 'Only with repeats'), make('label', { className: 'tick' }, more, 'More columns'), make('button', { type: 'button', textContent: 'Clear', onclick: () => open('') }));
box.prepend(bar, found);
find.oninput = draw;
for (const th of heads) {
  if (th.dataset.k === 'play') { th.style.padding = '8px 10px'; continue; }
  const press = make('button', { type: 'button', textContent: th.textContent });
  press.onclick = () => { order = { key: th.dataset.k, down: order.key === th.dataset.k && !order.down }; draw(); };
  th.replaceChildren(press);
}

function draw() {
  const q = find.value.trim().toLowerCase(), on = Object.keys(picks).filter(k => picks[k].value);
  let n = 0;
  for (const r of rows) n += !(r.tr.hidden = !(r.all.includes(q) && (!loops.checked || text(r, 'loop')) && on.every(k => text(r, k).split('; ').includes(picks[k].value))));
  const value = r => r.cells[at[order.key]].dataset.v ?? text(r, order.key), counted = order.key && rows.some(r => 'v' in r.cells[at[order.key]].dataset), sign = order.down ? -1 : 1;
  const sorted = !order.key ? rows : [...rows].sort((a, b) => {
    const x = value(a), y = value(b);
    if (!x || !y) return !x - !y;      // empty cells last, whichever way it is sorted
    return sign * (counted ? x - y : x.localeCompare(y, 'en', { numeric: true }));
  });
  if (sorted.some((r, i) => body.rows[i] !== r.tr)) body.append(...sorted.map(r => r.tr));
  for (const th of heads) if (th.dataset.k === order.key) th.setAttribute('aria-sort', order.down ? 'descending' : 'ascending'); else th.removeAttribute('aria-sort');
  sort.value = (order.down ? '-' : '') + order.key; if (sort.selectedIndex < 0) sort.value = '';
  box.classList.toggle('more', more.checked);
  found.textContent = `${n} of ${rows.length} rows`;
  const p = new URLSearchParams();
  if (q) p.set('q', find.value.trim());
  for (const k of on) p.set(k, picks[k].value);
  if (order.key) p.set('sort', (order.down ? '-' : '') + order.key);
  if (loops.checked) p.set('loops', '1');
  if (more.checked) p.set('more', '1');
  history.replaceState(null, '', location.pathname + (p.size ? '?' + p.toString().replace(/\+/g, '%20') : '') + location.hash);
}
function open(search) {
  const p = new URLSearchParams(search), by = p.get('sort') ?? '', key = by.replace('-', '');
  find.value = p.get('q') ?? '';
  for (const k in picks) { picks[k].value = p.get(k) ?? ''; if (picks[k].selectedIndex < 0) picks[k].value = ''; }
  order = { key: key in at ? key : '', down: by.startsWith('-') }; more.checked = p.has('more'); loops.checked = p.has('loops');
  draw();
}

// one player for all clips
const player = new Audio(); let playing = null;
const stop = () => { player.pause(); if (playing) playing.textContent = 'Play'; playing = null; };
player.onended = stop;
player.onerror = () => { if (playing) { playing.textContent = 'Not loaded'; playing = null; } };
box.addEventListener('click', e => {
  const b = e.target.closest('button[data-src]'); if (!b) return;
  const same = b === playing; stop(); if (same) return;
  playing = b; b.textContent = 'Stop'; player.src = b.dataset.src; player.play().catch(() => {});
});
box.classList.add('ready');
open(location.search);
// links in the article that open a view of the table
document.addEventListener('click', e => {
  const a = e.target.closest?.('a[href*="/wiki/soundtracks?"]');
  if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button) return;
  e.preventDefault(); open(new URL(a.href).search); document.getElementById(anchor)?.scrollIntoView();
});
})();
