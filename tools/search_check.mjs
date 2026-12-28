#!/usr/bin/env node
// Check the search of the wiki: 50 searches a reader may type, and the pages that answer each. Run it after a build.
//   node tools/search_check.mjs             the place of the right answer in each search
//   node tools/search_check.mjs WORDS...    the results of one search
import fs from 'node:fs';
import { Search } from '../wiki/assets/search.js';

const read = name => JSON.parse(fs.readFileSync(new URL(`../wiki/_site/${name}.json`, import.meta.url), 'utf8'));
export const ASKED = [   // what is typed: the pages that answer it. "words" and "test-log-..." also stand for their terms and entries
  // titles, with their signs left out
  ['lock', 'lock'], ['brother', 'brother sn-brother'], ['sn brother', 'sn-brother'], ['n brill', 'n-brill'], ['max tend', 'max-tend'], ['reset strange yd', 'reset-strange-yd'], ['LOCK\'s sound', 'lock-sound'], ['574016', '574016'],
  // wrong or other spelling
  ['jalvinsack', 'jalvinsach'], ['harvset', 'harvest harvest-family'], ['delok', 'delock'], ['maxtend', 'max-tend'], ['glosary', 'words'], ['stabilatory newing', 'stabilitory-newing'], ['missing vidoes', 'missing-videos'], ['unfavorable semicircle', 'what-is-this'],
  // words spoken or hidden
  ['there is always more', 'dual'], ['greet', 'clean'], ['meaningless poem', 'june-2022 poem'], ['bureaucracy', 'holdout poem'], ['hidden words', 'words-found'], ['LIST', 'crimp words-found hull broad'],
  // people
  ['Tomas F', 'credits'], ['piecat', 'credits'], ['lukidot', 'credits'], ['mnat', 'investigation'], ['fiddlerblue', 'credits'],
  // tests
  ['was there a season 26', 'test-log-original'], ['blender order of dual', 'test-log-colours'], ['unreal blueprint hull', 'test-log-files hull'], ['which time zone', 'test-log-original'],
  // terms and subjects
  ['dithering', 'words composites true-sizes test-log-dots'], ['chi-square', 'words'], ['handshake', 'handshake'], ['true size', 'true-sizes'], ['hearthstone', 'lock-sound'], ['gsm', 'words season-15-files'], ['google+', 'google-plus'],
  // questions
  ['who made it?', 'what-is-this'], ['how do i download the videos', 'downloading'], ['what does the voice say', 'letters unknown-voice words-found'], ['is it solved', 'what-is-this'], ['why is it called unfavorable semicircle', 'names-and-numbers'], ['3d shapes', '3d-composites findings-pictures'],
  ['which videos should I watch first', 'what-is-this'], ['report an error', 'report'], ['correction', 'report'], ['mistake', 'report'], ['how do i report a mistake', 'report'], ['who made these videos', 'what-is-this'],
];
if (process.argv[1]?.endsWith('search_check.mjs')) {
  const began = performance.now(), search = new Search(read('search')); search.add(read('search-text'));
  const typed = process.argv.slice(2).join(' '), page = u => u.replace(/^\/wiki\//, '').split('#')[0];
  if (typed) {
    const { hits, total, changed, some } = search.find(typed);
    if (changed.length) console.log('read as', changed);
    if (some) console.log('no page has all the words');
    for (const h of hits.slice(0, 12)) console.log(`${h.u}  [${h.c}] ${h.t}${h.h ? ` › ${h.h}` : ''}\n    ${h.s.slice(0, 200)}`);
    console.log(total, 'found');
  } else {
    let first = 0, three = 0; console.log(`ready after ${Math.round(performance.now() - began)} ms`);
    for (const [words, right] of ASKED) {
      const t = performance.now(), { hits } = search.find(words), at = hits.findIndex(h => right.split(' ').includes(page(h.u))) + 1;
      first += at === 1; three += at > 0 && at < 4;
      console.log(`${String(at || '-').padStart(3)}  ${words.padEnd(42)} ${page(hits[0]?.u ?? '').padEnd(24)} ${Math.round(performance.now() - t)} ms`);
    }
    console.log(`${ASKED.length} searches: the right page is first in ${first}, among the first three in ${three}`);
    process.exit(first < ASKED.length * .9 ? 1 : 0);
  }
}
