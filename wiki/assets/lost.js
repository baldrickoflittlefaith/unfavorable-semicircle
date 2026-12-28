// The page for an address that does not exist. The words of the address go into the search box, so that /wiki/some_words shows what the wiki has on them.
// A plain file host has no server that knows other spellings, so there this script looks for the page itself. Its line in the page then says where the pages are:
//   <script src="…/lost.js" data-lost data-pages="/unfavorable-semicircle/wiki/" data-end=".html" defer></script>
// It goes to the page if there is one in small letters. /wiki/fend-12 goes to that video on the page of its series, on both kinds of host, if the number is in search-numbers.json. Without a search box on the page, it adds a link to the search: data-pages + "all" + data-end + "?search=…"
'use strict';
(async () => {
  const { pages, end = '' } = document.currentScript.dataset;
  let path = location.pathname; try { path = decodeURIComponent(path); } catch {}
  if (pages) { const tool = path.match(/\/(viewer|3d|review)\/$/); if (tool) return location.replace(pages.replace(/wiki\/$/, '') + tool[1] + end + location.search + location.hash); }
  const [, folder = '', name] = path.match(/(?:\/((?:tag|original)\/))?\/?([^/]+)\/?$/) ?? []; if (!name) return;
  const said = name.replace(/\.html$/, ''), slug = said.toLowerCase().replaceAll('*', 'star').replaceAll('⊕', 'sn-').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');   // the rule of spelled() in viewer/main.go
  if (pages && slug) {
    const to = pages + folder + slug + end;
    if (to !== location.pathname && (await fetch(to, { method: 'HEAD' }).catch(() => null))?.ok) return location.replace(to + location.search + location.hash);
  }
  const [, series, number] = !folder && slug.match(/^(.+)-(\d{1,6})$/) || [];
  if (series) {
    const held = await fetch(pages ? `${pages}search-numbers.json` : document.body.dataset.numbers).then(r => r.json()).catch(() => ({}));
    const has = list => { let at = 0; for (const d of list) if ((at += d) >= +number) return at === +number; return false; };   // each number is stored less the one before
    if (Object.hasOwn(held, series) && held[series].some(([, list]) => has(list))) return location.replace(`${pages ?? '/wiki/'}${series}${end}?video=${+number}`);
  }
  const words = said.replace(/[-_+\s]+/g, ' ').trim(), box = document.querySelector('.top form input');
  if (box) { box.value = words; box.dispatchEvent(new Event('input')); }
  else if (pages) document.querySelector('main').append(Object.assign(document.createElement('p'), { textContent: 'The address may be a word for the search: ' }));
  if (!box && pages) document.querySelector('main').lastChild.append(Object.assign(document.createElement('a'), { href: `${pages}all${end}?search=${encodeURIComponent(words)}`, textContent: words }));
})();
