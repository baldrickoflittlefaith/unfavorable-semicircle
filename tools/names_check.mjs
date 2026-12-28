#!/usr/bin/env node
// Where do the terms of analysis/other-names/terms.tsv lead, typed into the search or behind /wiki/? Run it after a build.
//   node tools/names_check.mjs                                 the search alone
//   node tools/names_check.mjs --server http://127.0.0.1:8793  the addresses too, asked of a running server
//   --site DIR   a folder with another search.json, search-text.json and search.js, to compare an older state
// Right in the search: the first result is one of the right pages. Right as an address: it ends on one of them, or on the search whose first result is one.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const has = n => { const i = process.argv.indexOf(n); return i < 0 ? null : process.argv[i + 1]; }, here = path.dirname(fileURLToPath(import.meta.url));
const site = path.resolve(has('--site') ?? path.join(here, '../wiki/_site')), code = has('--site') ? path.join(site, 'search.js') : path.join(here, '../wiki/assets/search.js'), server = has('--server');
const { Search } = await import(pathToFileURL(code)), read = n => JSON.parse(fs.readFileSync(path.join(site, n + '.json'), 'utf8'));
const engine = new Search(read('search')); engine.add(read('search-text'));
const bare = u => decodeURIComponent(u).replace(/^\/wiki\//, ''), page = u => u.split(/[?#]/)[0];
const place = (term, right) => engine.find(term).hits.findIndex(h => right.some(r => r === bare(h.u) || r === page(bare(h.u)))) + 1;
async function address(term) {   // the page on which a reader ends, or the words with which the search opens
  let u = '/wiki/' + encodeURIComponent(term);
  for (let i = 0; i < 5; i++) {
    const r = await fetch(server + u, { redirect: 'manual', headers: { accept: 'text/html' } });
    if (r.status > 299 && r.status < 400) { u = r.headers.get('location'); continue; }
    const t = await r.text(), on = t.slice(0, 900).match(/http-equiv="refresh" content="\d+; url=([^"]+)"/);
    if (r.status === 404) return { search: t.includes('data-lost') ? term.replace(/[-_+]+/g, ' ') : null };
    if (on) { const to = new URL(on[1].replace(/&amp;/g, '&'), 'http://x' + u); u = to.pathname + to.search + to.hash; const w = to.searchParams.get('search'); if (w) return { search: w }; continue; }
    return { page: bare(u) };
  }
  return {};
}
const sum = {};
for (const line of fs.readFileSync(path.join(here, '../analysis/other-names/terms.tsv'), 'utf8').trim().split('\n').slice(1)) {
  const [list, term, says] = line.split('\t'), right = says.split(' '), at = place(term, right), s = sum[list] ??= { n: 0, first: 0, three: 0, page: 0, search: 0 };
  s.n++; s.first += at === 1; s.three += at > 0 && at < 4;
  let went = '';
  if (server) {
    const to = await address(term), ok = to.page !== undefined && right.some(r => r === to.page || r === page(to.page)), found = to.search && place(to.search, right) === 1;
    s.page += ok; s.search += !!found; went = ok ? 'yes' : found ? 'by search' : to.page !== undefined ? `NO: ${to.page}` : to.search ? 'NO: search' : 'NO: not found';
  }
  console.log([list, String(at || '-').padStart(3), term.padEnd(42), (bare(engine.find(term).hits[0]?.u ?? 'nothing')).padEnd(36), went].join('  '));
}
for (const [k, s] of Object.entries(sum)) console.log(`list ${k}: ${s.n} terms; search: right first ${s.first}, among the first three ${s.three}` + (server ? `; address: right page ${s.page}, by way of the search ${s.search}` : ''));
