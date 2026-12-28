// The search of the wiki. wiki.js loads this file when the search box is first used, and tools/search_check.mjs runs it without a browser.
// index: one entry for each page, test and glossary term (search.json). texts: their words, one string for each section, in the same order (search-text.json). The search works before the texts have arrived, with less.
const SMALL = new Set('a an and are as at be been by can did do does for from had has have how i in is it its of on or that the their them they this to was were what when where which who why will with you'.split(' '));
const SAME = { audio: 'sound', image: 'picture', images: 'picture', photo: 'picture', decode: 'decoding', author: 'creator', ban: 'suspen', banned: 'suspen', horoscope: 'astrology', zodiac: 'astrology', transcript: 'transcri' };
// The wiki is written in American English. A word typed in British spelling is looked up in the American one.
const US = [[/\b(re|un)?(col|neighb|fav|behavi|hon|lab)our/g, '$1$2or'], [/\bunfavour/g, 'unfavor'], [/\bgrey/g, 'gray'], [/\bcentre(?=s?\b)/g, 'center'], [/\bcentr(?=ed\b|ing\b)/g, 'center'], [/\b((?:centi|milli|kilo)?met|lit)re(?=s?\b)/g, '$1er'],
  [/\bcatalogue/g, 'catalog'], [/\blicence/g, 'license'], [/\bprogramme(?=s?\b)/g, 'program'], [/\bartefact/g, 'artifact'], [/judgement/g, 'judgment'], [/\banalys(?=e[dr]?\b|ing\b)/g, 'analyz'], [/\blearnt\b/g, 'learned'],
  [/\b(un)?(label|model|level|cancel)l(?=ed|ing)/g, '$1$2'], [/\b(recogn|normal|summar|synchron|synthes|organ|real|character|random|visual|equal|styl)is(?=e|ing|able|ation)/g, '$1iz'], [/\b(to|back|for|after|up|down|in|out|on)wards\b/g, '$1ward'], [/\bfull stop/g, 'period']];
const american = s => US.reduce((t, [a, b]) => t.replace(a, (...m) => b.replace(/\$(\d)/g, (_, n) => m[n] ?? '')), s);
const letter = c => c !== undefined && /[\p{L}\p{N}]/u.test(c);
const words = s => s.toLowerCase().replace(/['’]s\b/g, '').match(/[\p{L}\p{N}]+/gu) ?? [];
const tight = s => s.toLowerCase().replace(/[^\p{L}\p{N}]/gu, '');

// How often a word stands in a text: as a whole word, at the beginning of one, or inside one.
function count(text, w) {
  let whole = 0, start = 0, inside = 0;
  for (let i = text.indexOf(w); i >= 0; i = text.indexOf(w, i + w.length)) {
    if (letter(text[i - 1])) inside++; else if (letter(text[i + w.length])) start++; else whole++;
  }
  return { whole, start, inside: w.length > 3 ? inside : 0 };
}
const best = (text, forms, a, b, c) => Math.max(...forms.map((w, i) => { const n = count(text, w); return (n.whole ? a : n.start ? b : n.inside ? c : 0) * (i ? .8 : 1); }));

// Letters to change, add, drop or swap to turn a into b, or more than most.
function apart(a, b, most) {
  if (Math.abs(a.length - b.length) > most) return most + 1;
  let old, last = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const row = [i];
    for (let j = 1; j <= b.length; j++) {
      row[j] = Math.min(last[j] + 1, row[j - 1] + 1, last[j - 1] + (a[i - 1] !== b[j - 1]));
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) row[j] = Math.min(row[j], old[j - 2] + 1);
    }
    if (Math.min(...row) > most) return most + 1;
    [old, last] = [last, row];
  }
  return last[b.length];
}

export class Search {
  constructor(index) {
    this.all = index.map((p, i) => ({ p, i, title: p.t.toLowerCase(), tight: tight(p.t), slug: tight(p.u.split('/').pop()), sum: p.s.toLowerCase(), keys: (p.k ?? []).map(k => k.toLowerCase()), heads: (p.h ?? []).map(h => h[1].toLowerCase()), parts: [], raw: [], size: 0 }));
  }
  add(texts) {
    for (const e of this.all) { e.raw = texts[e.i]; e.parts = e.raw.map(s => s.toLowerCase()); e.size = e.parts.reduce((n, s) => n + s.length, 0); }
    this.usual = this.all.reduce((n, e) => n + e.size, 0) / this.all.length; this.known = null; this.full = true;
  }
  forms(w) { return [...new Set([w, ...(w.length > 3 && w.endsWith('s') && !w.endsWith('ss') ? [w.slice(0, -1)] : []), ...(SAME[w] ? [SAME[w]] : [])])]; }
  // The nearest word of the wiki to one that it does not have: fewest letters changed, titles before other words, then the commonest.
  nearest(w) {
    if (w.length < 4 || /\d/.test(w)) return null;
    if (!this.known) {
      this.known = new Map();
      const put = (s, n) => { for (const x of s.match(/[\p{L}]{3,}/gu) ?? []) this.known.set(x, (this.known.get(x) ?? 0) + n); };
      for (const e of this.all) { put(e.title, e.p.u.includes('#') ? 20 : 1000); put(e.keys.join(' '), 500); put(e.heads.join(' '), 20); put(e.sum, 5); for (const s of e.parts) put(s, 1); }
    }
    let most = w.length > 6 ? 2 : 1, found = null, weight = 0;
    for (const [x, n] of this.known) { const d = apart(w, x, most); if (d < most || (d === most && n > weight)) { most = d; found = x; weight = n; } }
    return found;
  }
  find(typed, only) {   // only: 'Test' for the tests alone
    typed = typed.replace(/^\s*♐\uFE0E?\s*$/u, 'sagittarius').replace(/^\s*⊕\uFE0E?\s*$/u, 'stabilitory newing');   // a sign alone
    let said = american(typed.trim().toLowerCase()).replace(/\s+/g, ' ').replace(/[?!]+$/, '').replace(/[♐⊕\uFE0E]/gu, '').replace('unfavourable', 'unfavorable').trim();
    // "What is BRILL" and "what does BRILL show" ask for BRILL, if a page has that title and no page has the whole question among its names.
    const about = said.match(/^(?:what|where|when) (?:is|are|was|were|does|did|do) (?:the |an? )?(.+?)(?: (?:show|mean|contain))?$/)?.[1];
    if (about && this.all.some(e => e.tight === tight(about)) && !this.all.some(e => e.keys.includes(said))) said = about;
    const every = words(said);
    if (!every.length) return { hits: [], words: [], changed: [] };
    let asked = every.filter(w => !SMALL.has(w)); if (!asked.length) asked = every;
    const changed = [], one = tight(said), named = this.all.some(e => e.tight === one || e.slug === one);
    asked = [...new Set(asked)].map(w => {
      if (named || this.all.some(e => { const has = s => this.forms(w).some(f => { const n = count(s, f); return n.whole || n.start || n.inside; }); return has(e.title) || has(e.sum) || e.keys.some(has) || e.heads.some(has) || e.parts.some(has); })) return w;
      const near = this.nearest(w); if (near) changed.push([w, near]);
      return near ?? w;
    });
    const phrase = changed.length ? changed.reduce((s, [a, b]) => s.replace(a, b), said) : said, whole = tight(phrase), caps = [...typed.matchAll(/(?:^|[^\p{L}\p{N}])(\p{Lu}[\p{Lu}\p{N}]{2,})(?![\p{L}\p{N}])/gu)].map(m => m[1]);
    // First what each entry has of each word, then how rare each word is: a rare word decides more than a common one.
    const table = this.all.map(e => asked.map(w => {
      const f = this.forms(w), body = e.parts.reduce((n, s) => { const c = count(s, f.at(-1).length < w.length ? f.at(-1) : w); return n + c.whole + c.start * .5 + c.inside * .1; }, 0);
      const head = e.heads.length ? Math.max(...e.heads.map(h => best(h, f, 14, 9, 2))) : 0;
      return best(e.title, f, 45, 28, 8) + Math.max(0, ...e.keys.map(k => best(k, f, 25, 12, 0))) + best(e.sum, f, 12, 8, 2) + head + 16 * body / (body + 2 * (.3 + .7 * e.size / (this.usual || 1)) + .01);
    }));
    const rare = asked.map((_, k) => { const n = table.filter(r => r[k] > 0).length; return .25 + Math.log(1 + this.all.length / (1 + n)) / Math.log(1 + this.all.length); });
    const score = (e, need) => {
      const row = table[e.i], got = row.filter(x => x > 0).length, name = e.tight === whole || e.slug === whole, key = e.keys.some(k => k === phrase || tight(k) === whole);
      if (!name && !key && (got < need || !got)) return 0;
      let n = row.reduce((n, x, k) => n + x * rare[k], 0) / Math.sqrt(asked.length) * (got / asked.length) ** 2;
      if (asked.length > 1) n += (e.title.includes(phrase) ? 40 : 0) + (e.sum.includes(phrase) ? 15 : 0) + (e.heads.some(h => h.includes(phrase)) ? 20 : 0) + (e.parts.some(s => s.includes(phrase)) ? 25 : 0);
      for (const w of caps) { const is = new RegExp(`(?:^|[^\\p{L}\\p{N}])${w}(?![\\p{L}\\p{N}])`, 'gu'), k = s => s.match(is)?.length ?? 0; n += (k(e.p.s) ? 8 : 0) + Math.min(10, 2 * e.raw.reduce((m, s) => m + k(s), 0)); }
      if (e.p.c === 'Test' || e.title.startsWith('test log')) n *= .5;   // the tests mention everything
      if (e.p.c === 'Term') n *= .6;
      return n + (name ? (e.p.c === 'Term' ? 40 : 500) : 0) + (key ? 300 : asked.length > 1 && e.keys.some(k => k.startsWith(phrase + ' ')) ? 60 : 0) + (!e.title.startsWith('test log') && e.heads.some(h => tight(h) === whole) ? 40 : 0);
    };
    const rank = need => this.all.filter(e => !only || e.p.c === only).map(e => ({ e, n: score(e, need) })).filter(h => h.n > 0).sort((a, b) => b.n - a.n);
    let hits = rank(asked.length), some = false;
    if (!hits.length && asked.length > 1) { hits = rank(Math.ceil(asked.length / 2)); some = true; }
    const total = hits.length;
    // At most four tests and two terms among the first twelve, so that they do not push out the pages. The rest follow.
    const first = [], later = [], had = { Test: 0, Term: 0 };
    for (const h of hits) { const most = { Test: 4, Term: 2 }[h.e.p.c]; (!only && first.length < 12 && !(most && had[h.e.p.c]++ >= most) ? first : later).push(h); }
    return { hits: [...first, ...later].slice(0, 40).map(({ e }) => this.show(e, asked, phrase)), total, words: asked.flatMap(w => this.forms(w)), changed, some };
  }
  // The part of the page that has the words, and the words around them.
  show(e, asked, phrase) {
    const out = { u: e.p.u + (e.p.a?.[tight(phrase)] ?? ''), t: e.p.t, c: e.p.c, s: e.p.s, exact: e.tight === tight(phrase) }, forms = asked.map(w => this.forms(w));
    if (e.p.c === 'Term' || out.u !== e.p.u || forms.every(f => best(`${e.title} ${e.keys.join(' ')}`, f, 1, 1, 0)) || forms.every(f => best(e.sum, f, 1, 1, 0))) return out;
    let top = 0, at = -1;
    e.parts.forEach((s, i) => {
      const head = i ? e.heads[i - 1] : '';
      const n = forms.reduce((n, f) => { const c = Math.max(...f.map(w => { const c = count(s, w); return c.whole + c.start * .5 + c.inside * .1; })); return n + (c ? 2 : 0) + c / (c + 3) + best(head, f, 3, 2, 0); }, 0) + (forms.length > 1 && s.includes(phrase) ? 3 : 0);
      if (n > top) { top = n; at = i; }
    });
    if (at < 0) { const h = e.heads.findIndex(h => forms.some(f => best(h, f, 1, 1, 0))); if (h >= 0) { out.u += '#' + e.p.h[h][0]; out.h = e.p.h[h][1]; } return out; }
    if (at) { out.u += '#' + e.p.h[at - 1][0]; out.h = e.p.h[at - 1][1]; }
    const low = e.parts[at], raw = e.raw[at], spots = forms.flatMap((f, k) => f.flatMap(w => { const all = []; for (let i = low.indexOf(w); i >= 0 && all.length < 200; i = low.indexOf(w, i + 1)) if (!letter(low[i - 1]) || w.length > 3) all.push([i, k]); return all; })).sort((a, b) => a[0] - b[0]);
    if (!spots.length) return out;
    const straight = low.indexOf(phrase); let from = spots[0][0], most = 0;
    for (const [i] of spots) { const n = new Set(spots.filter(([j]) => j >= i && j < i + 130).map(x => x[1])).size; if (n > most) { most = n; from = i; } }
    if (straight >= 0) from = straight;
    let a = Math.max(0, from - 50), z = Math.min(raw.length, from + 150);
    if (a) a = raw.indexOf(' ', a) + 1; if (z < raw.length) z = Math.max(from + 20, raw.lastIndexOf(' ', z));
    out.s = (a ? '… ' : '') + raw.slice(a, z) + (z < raw.length ? ' …' : '');
    return out;
  }
}
