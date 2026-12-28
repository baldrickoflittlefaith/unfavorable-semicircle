// "Every series at a glance": one search and one choice of state for all its tables. The choice is kept in the address: /wiki/series?state=open&q=twitter
(() => {
const tables = [...document.querySelectorAll('table.series:not([data-sifted])')].filter(t => t.querySelector('[data-state]')); if (!tables.length) return;
const rows = tables.flatMap(table => { table.dataset.sifted = ''; return [...table.tBodies[0].rows].map(tr => ({ tr, table, text: tr.textContent.toLowerCase(), state: tr.querySelector('[data-state]').dataset.state })); });
const heading = t => { let e = t; while (e && e.tagName !== 'H2') e = e.previousElementSibling; return e; };
const name = h => h ? [...h.childNodes].filter(n => !n.classList?.contains('mark')).map(n => n.textContent).join('').trim() : '';
const parts = tables.map(table => ({ table, h: heading(table), n: 0 })), count = {};
for (const r of rows) count[r.state] = (count[r.state] ?? 0) + 1;
const find = make('input', { type: 'search', placeholder: 'A name, a year or any word', ariaLabel: 'Search the tables' });
const state = make('select', { ariaLabel: 'State' }, new Option(`every state (${rows.length})`, ''), ...Object.entries({ solved: 'recovered', 'partly solved': 'partly recovered', open: 'open' }).map(([s, t]) => new Option(`${t} (${count[s] ?? 0})`, s)));
const said = make('p', { className: 'dim' }); said.setAttribute('role', 'status');
const bar = make('div', { className: 'filter' }, find, state); parts[0].h?.before(bar, said);
function draw(first) {
  const words = find.value.trim().toLowerCase().split(/\s+/).filter(Boolean); let n = 0;
  for (const p of parts) p.n = 0;
  for (const r of rows) { const on = (!state.value || r.state === state.value) && words.every(w => r.text.includes(w)); r.tr.hidden = !on; if (on) { n++; parts.find(p => p.table === r.table).n++; } }
  for (const p of parts) p.table.hidden = !p.n;
  const on = words.length || state.value;
  said.textContent = `${n} of ${rows.length} rows` + (on ? n ? ': ' + parts.filter(p => p.n).map(p => `${name(p.h)} (${p.n})`).join('; ') : '. No row fits' : ', each a series or a single video');
  for (const p of parts) for (let e = p.h; e && (e === p.h || e.tagName !== 'H2'); e = e.nextElementSibling) if (e !== p.table && e !== bar && e !== said) e.hidden = !!on && (e !== p.h || !p.n);
  if (first === true) return;
  const q = new URLSearchParams(); if (find.value.trim()) q.set('q', find.value.trim()); if (state.value) q.set('state', state.value);
  history.replaceState(history.state, '', location.pathname + (q.size ? '?' + q.toString().replace(/\+/g, '%20') : '') + location.hash);
}
const p = new URLSearchParams(location.search); find.value = p.get('q') ?? ''; if (count[p.get('state')]) state.value = p.get('state');
find.oninput = state.oninput = draw; draw(true);
})();
