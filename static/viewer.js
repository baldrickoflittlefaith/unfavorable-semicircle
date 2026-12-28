
{
const $ = id => document.getElementById(id);
const data = JSON.parse($('data').textContent.replaceAll('"♐ ', '"♐\uFE0E ')), videos = data.videos, v = $('v');
const store = {
  get(k, d) { try { return localStorage.getItem(k) ?? d } catch { return d } },
  set(k, x) { try { localStorage.setItem(k, x) } catch {} },
};
const { el, sign, signs, parted, chooser, siteSearch } = Shared;   // what the 3D viewer and the sound viewer use too: viewer/web/shared.js
const clock = (t, spare = .02) => {   // spare: the time of a frame may lie just under a whole second
  const s = Math.floor(t + spare), h = Math.floor(s / 3600), pad = n => String(n).padStart(2, '0');
  return h ? `${h}:${pad(Math.floor(s / 60) % 60)}:${pad(s % 60)}` : `${Math.floor(s / 60)}:${pad(s % 60)}`;
};
const long = t => clock(t, 0);   // a length is cut off to whole seconds
const bytes = n => n < 1e6 ? `${Math.round(n / 1e3)} KB` : `${(n / 1e6).toFixed(n < 1e7 ? 1 : 0)} MB`;
const groupBy = (xs, key) => xs.reduce((m, x) => m.set(key(x), [...(m.get(key(x)) ?? []), x]), new Map());

// The channels in the order of the wiki's menu, each with the groups of single videos that belong to it (see build.py).
const CHANNELS = [['First channel', ['First channel']], ['Second channel', ['Second channel']], ['Twitter', ['Twitter']], ['Stabilitory Newing', ['Stabilitory Newing']],
  ['Other channels, some disputed', ['Twitter, after the reset (disputed)', 'Third channel (disputed)', '“OT” channel', 'Community tribute']]];
const POSTED = { brine: 'May 2016', fend: 'May 2016', fond: 'June 2016', numbered: 'July 2016', brother: 'September 2016', slim: 'October 2016', locus: 'November 2016', clean: 'November 2016', breadth: 'December 2016', moth: 'January 2017', dual: 'March 2017', broad: 'March 2017' };   // the first video, from the wiki's pages
// The lists that are played through: each series, by date, and all single videos.
const lists = [
  { key: 'brine', name: '♐\uFE0E BRINE', channel: 'Second channel', from: POSTED.brine, videos: videos.filter(x => x.coll === 'brine') },
  ...[...groupBy(videos.filter(x => x.coll === 'series'), x => x.group)].map(([g, xs]) => ({ key: `series/${g.toLowerCase()}`, name: g === 'Numbered' ? 'Ten numbered videos' : `♐\uFE0E ${g}`, channel: 'Second channel', from: POSTED[g.toLowerCase()], videos: xs })),
  { key: 'brother', name: '⊕ BROTHER', channel: 'Stabilitory Newing', from: 'September 2016', videos: videos.filter(x => x.coll === 'brother') },
  { key: 'belt', name: '⊕ BELT', channel: 'Stabilitory Newing', from: 'May 2017', videos: videos.filter(x => x.coll === 'belt') },
  { key: 'one-offs', name: 'Single videos', videos: CHANNELS.flatMap(([, groups]) => groups.flatMap(g => videos.filter(x => x.coll === 'one-offs' && x.group === g))) },
].filter(l => l.videos.length || l.key === 'one-offs');   // a copy with a part of the videos has no list for the rest
const ofList = new Map(lists.flatMap(l => l.videos.map(x => [x, l]))), listOf = x => ofList.get(x), singles = lists.at(-1);
const channelPages = { 'First channel': 'first-channel', 'Second channel': 'second-channel', 'Stabilitory Newing': 'stabilitory-newing', Twitter: 'twitter', 'Third channel (disputed)': 'third-channel', '“OT” channel': 'ot-channel' };
// What each item is, for a reader who knows nothing of the subject, made by viewer/descriptions.py: the first sentence, and the rest folded on a small screen.
let said = { items: {}, tools: {}, pages: {} };
function sayWhat(box, key, tool) {
  const [words, url, title] = said.items[key] ?? []; box.hidden = !words; if (!words) return;
  const [first, rest] = parted(words, said.pages), [how, where, name] = said.tools[tool] ?? [];
  box.replaceChildren(el('summary', {}, el('span', { textContent: first })), el('p', {}, rest.trim(), ' ', el('a', { href: url, textContent: `More on the page “${sign(title)}”` })),
    ...how ? [el('p', { className: 'dim' }, how, ' ', el('a', { href: where, textContent: `How it works: the page “${name}”` }))] : []);
}
fetch($('saidlist').href).then(r => r.ok ? r.json() : Promise.reject()).then(s => { said = s; sayVideo(); aboutLab(); videoList.refresh(); pictureList.refresh(); }).catch(() => {});
// Which wiki page describes each video, made by wiki/build.py. The player works without it.
let about = {};
fetch($('aboutlist').href).then(r => r.ok ? r.json() : {}).then(a => { about = a; sayVideo(); aboutLab(); videoList.refresh(); pictureList.refresh(); }).catch(() => {});
const aboutLab = () => {
  if (!source) return;
  let key = bar ? BARKEY[source.key] ?? source.key : source.key; const first = source.parts[0] && `${source.parts[0].coll}/${source.parts[0].slug}`;
  if (!said.items[key] && source.parts.length > 1 && said.items[first]) said.items[key] = [`The ${source.parts.length} videos of ${source.name} joined in the order of their numbers, one pixel for each frame.`, ...said.items[first].slice(1)];
  const page = said.items[key]?.[1] ?? about[source.key]?.[0] ?? about[first]?.[0]; $('read-about').hidden = !page; if (page) $('read-about').href = page; sayWhat($('saidlab'), key, 'composites');
};
const lab = { key: 'composites', name: 'Composite maker' };
const sounds = groupBy(videos, x => x.audio);
const brotherTracks = groupBy(lists.find(l => l.key === 'brother')?.videos ?? [], x => x.audio);
const letter = new Map([...brotherTracks.keys()].map((k, i) => [k, String.fromCharCode(65 + i)]));

// WebM where the browser can play it; H.264 elsewhere (older iPhones).
let webm = !!v.canPlayType('video/webm; codecs="vp8, vorbis"');
const kind = x => webm && x.src.webm ? 'webm' : 'mp4', url = x => x.src[kind(x)];

let view = store.get('view', 'track') === 'number' ? 'number' : 'track';
const firstShown = videos.find(x => x.coll === 'one-offs' && x.slug === 'lock') ?? videos[0];   // the first video shown
let shown = singles, order = [], current = null, resumeAt = 0, warm = null;

document.documentElement.style.setProperty('--cols', data.cols);

// The reader picks a video: Back returns to the one before, at the frame it had reached.
function pick(x) {
  if (shown === lab) return select(x, true);
  if (x !== current) {
    clearTimeout(keepAddress.timer);
    history.replaceState(null, '', address());
    history.pushState(null, '', `#${x.coll}/${x.slug}`);
  }
  select(x, true);
}
const linkTo = (x, props, ...kids) => el('a', { href: `#${x.coll}/${x.slug}`, onclick: e => {
  if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;   // a new tab or window
  e.preventDefault(); pick(x);
}, ...props }, ...kids);

function picture(x, tag = 'i') {   // the thumbnail, cut from the sheet of its collection
  const pic = el(tag), { first, rows, src } = data.sheets[x.coll], at = x.thumb - first;
  pic.style.cssText = `--sprite:url("${src}");--rows:${rows};background-position:${at % data.cols / (data.cols - 1) * 100}% ${Math.floor(at / data.cols) / Math.max(1, rows - 1) * 100}%`;
  return pic;
}
function tile(x) {
  const pic = picture(x), b = linkTo(x, { className: 'tile' }, pic, el('span', { textContent: x.label }));
  pic.append(el('em', { textContent: long(x.duration) }));
  b.video = x;
  b.setAttribute('aria-label', `Play ${x.title}, ${long(x.duration)}`);
  return b;
}

const count = (n, word = 'video') => `${n} ${word}${n === 1 ? '' : 's'}`;
function groupsOf(l) {   // [name, videos]
  if (l === singles) return [...groupBy(l.videos, x => x.group)];
  if (l.key === 'brother' && view === 'track') return [...brotherTracks].map(([k, xs]) => [`Soundtrack ${letter.get(k)}, ${count(xs.length)} with identical sound`, xs]);
  return [[l.name, l.videos]];
}
// Next leads through the single videos, or through all series one after another.
const orderOf = l => l === singles ? l.videos : lists.filter(l => l !== singles).flatMap(l => groupsOf(l).flatMap(g => g[1]));

const pageOf = key => `${about[key]?.[1] ?? ''} ${said.items[key]?.[2] ?? ''}`;   // the title of the wiki page finds the video too
const signed = x => x.coll === 'brother' || x.coll === 'belt' || x.slug === 'rate' ? 'Stabilitory Newing' : x.group ?? '';
const singleItems = (channel, more = () => '') => CHANNELS.find(c => c[0] === channel)[1].flatMap(g => videos.filter(x => x.coll === 'one-offs' && x.group === g)).map(x => ({ key: `${x.coll}/${x.slug}`, title: x.title, video: x, file: x.file.toLowerCase(),
  more: [more(x), channel === 'Other channels, some disputed' ? x.group.replace(' (disputed)', '') : ''].filter(Boolean).join(' · '), words: () => `${pageOf(`${x.coll}/${x.slug}`)} ${signed(x)}` }));
const partItems = (l, more = () => '') => l.videos.map(x => ({ key: `${x.coll}/${x.slug}`, title: x.title, video: x, file: x.file.toLowerCase(), more: more(x), words: () => `${pageOf(`${x.coll}/${x.slug}`)} ${signed(x)}` }));
const videoList = chooser($('videolist'), { id: 'find', name: 'Videos', unit: 'videos', now: () => current ? `${current.coll}/${current.slug}` : '', go: x => pick(x.video),
  nothing: ['No video fits. The short clips of the first channel and of Twitter are on the ', el('a', { href: '/wiki/clip-wall', textContent: 'clip wall' }), '.'],
  groups: CHANNELS.map(([channel]) => ({ name: channel, items: [
    ...lists.filter(l => l.channel === channel).map(l => ({ title: `${l.name}, ${count(l.videos.length)}`, of: partItems(l, x => long(x.duration)), ofName: `${l.name}, ${count(l.videos.length)}` })),
    ...singleItems(channel, x => long(x.duration)),
  ] })) });

// The videos attached to the one in the player: its series, or the other videos of its channel.
let attached = null;
function render() {
  $('watch').hidden = shown === lab;
  $('lab').hidden = shown !== lab; document.body.classList.toggle('making', shown === lab);
  place();
  if (shown === lab || !current) return;
  const c = listOf(current), groups = groupsOf(c), byTrack = c.key === 'brother' && view === 'track';
  const own = groups.find(g => g[1].includes(current)), xs = byTrack ? c.videos : own[1], key = c.key + view + own[0];
  $('heading').textContent = byTrack ? c.name : own[0];
  $('sum').textContent = count(xs.length);
  const channel = c === singles && channelPages[own[0]];
  $('lede').hidden = !channel; if (channel) { $('lede').href = `/wiki/${channel}`; $('lede').textContent = 'Read about the channel'; }
  $('view').hidden = c.key !== 'brother';
  for (const b of $('view').children) b.setAttribute('aria-pressed', b.dataset.view === view);
  if (attached !== key) $('list').replaceChildren(...byTrack ? groups.flatMap(([name, xs]) => [el('h3', { textContent: name }), ...xs.map(tile)]) : xs.map(tile));
  attached = byTrack ? c.key + view + 'all' : key; mark();
  videoList.say(); drawMap();
}
const mark = () => { for (const b of document.querySelectorAll('.tile')) b.setAttribute('aria-current', b.video === current); };

const step = d => order[(order.indexOf(current) + d + order.length) % order.length];

function describe(x) {
  const twins = sounds.get(x.audio).filter(y => y !== x), parts = [], few = twins.slice(0, 3);
  if (x.audio.startsWith('none')) parts.push('This video has no soundtrack. ');
  else if (twins.length) parts.push('Same sound as ', ...few.flatMap((y, i) => [i ? ', ' : '', linkTo(y, { textContent: y.title })]), twins.length > few.length ? ` and ${twins.length - few.length} more. ` : '. ');
  if (x.duration - x.pictureEnd > 2) parts.push(`The picture ends at ${clock(x.pictureEnd)}; the sound continues. `);
  return parts;
}
function sayVideo() {   // what the video is, and the ways on from it
  if (!current) return;
  const x = current, key = `${x.coll}/${x.slug}`, [words, page, name] = said.items[key] ?? [], [url, title] = page ? [page, name] : about[key] ?? [];
  const [first, rest] = parted(words ?? '', said.pages);
  $('said').hidden = !words; $('said').className = rest ? 'folded' : '';   // on a small screen the first sentence, and the rest on request
  $('said').replaceChildren(first, el('span', { textContent: rest }), el('button', { textContent: 'Show the whole description', onclick: () => { $('said').className = ''; } }));
  const link = (href, textContent, props) => el('li', {}, el('a', { href, textContent, ...props }));
  $('links').replaceChildren(...url ? [link(url, `Read about ${sign(title)}`)] : [], link(`/3d#${key}`, 'View its colors in 3D'),
    ...x.audio.startsWith('none') ? [] : [link(`/wiki/sound-viewer#${key}`, 'View its sound')], link(x.src.original, `Download the file (${bytes(x.size)})`, { download: x.file }), link('/wiki/what-is-this', 'What Unfavorable Semicircle is'));
  $('origin').replaceChildren(...x.archive ? [el('a', { href: x.archive, textContent: 'The same file at the Internet Archive' })] : [], ...x.archive && x.posted ? [' · '] : [], ...x.posted ? [el('a', { href: `https://www.youtube.com/watch?v=${x.posted}`, textContent: 'The video on YouTube' })] : []); $('origin').hidden = !x.archive && !x.posted;
}
// The site's header opens each tool on the video chosen now. A picture that is no video has a page in the 3D viewer, or none.
function siteLinks() {
  const key = current ? `#${current.coll}/${current.slug}` : '', making = shown === lab;
  $('goplayer').href = `/viewer${key}`; $('gosound').href = `/wiki/sound-viewer${current?.audio.startsWith('none') ? '' : key}`;
  if (making) $('gomaker').href = `#composites/${source.key}`; $('go3d').href = making && !$('to3d').hidden ? $('to3d').href : `/3d${key}`;
  for (const [id, on] of [['goplayer', !making], ['gomaker', making]]) if (on) $(id).setAttribute('aria-current', 'page'); else $(id).removeAttribute('aria-current');
}

function load(play) {
  const src = url(current);
  if (!src) {
    v.removeAttribute('src'); v.load();
    announce('This browser cannot play this video: it lasts hours, and there is only a WebM version.');
    return;
  }
  v.preload = play ? 'auto' : 'metadata';   // only the first frame until somebody presses play
  v.src = src;
  if (play) v.play().catch(() => {});   // rejected if superseded or blocked; controls remain
}

let warned = null;   // the video that flashes which the reader played last. Before the first one none starts by itself: the warning is on its picture (viewer/flashes.py)
v.addEventListener('playing', () => { if (current?.flash) warned = current; });
function select(x, play, frame) {   // with a frame number, stops there
  if (x.flash && !warned) play = false;
  if (x === current && !v.error) { if (frame >= 0) showFrame(frame); else if (play) v.play().catch(() => {}); return; }
  const same = current && current.audio === x.audio;
  resumeAt = same && $('keep').checked && !v.ended ? (v.readyState ? v.currentTime : resumeAt) : 0;
  current = x; media = wanted = null; held = null;
  order = orderOf(listOf(x)); if (shown !== lab) shown = listOf(x);
  dropWarm();
  $('name').textContent = x.title; $('still').style.cssText = picture(x).style.cssText;
  $('flash').textContent = x.flash ? `Warning: this picture flashes, up to ${x.flash} changes of color a second.` : '';
  sayVideo(); $('note').replaceChildren(...describe(x)); $('note').hidden = !$('note').childNodes.length; $('long').textContent = `/ ${long(x.duration)}`; $('seek').max = x.duration; $('seek').value = 0; announce();
  load(play);
  if (frame >= 0) { wanted = Math.min(frame, lastFrame()); resumeAt = middle(wanted); }
  $('frame').max = lastFrame(); $('when').style.setProperty('--long', long(x.duration).length); $('uneven').hidden = !!x.rate?.[kind(x)];
  if (shown !== lab) history.replaceState(null, '', address());   // at once: while a video plays the address stays as it is
  keepAddress(); render(); videoList.say(); siteLinks(); moved(); begun();
  nameSteps();
}
function nameSteps() { $('prev').title = `Previous: ${step(-1).title} (P)`; $('next').title = `Next: ${step(1).title} (N)`; }

// Once the current video is safely buffered, fetch the next one so it starts at once.
// For big files only the header and seek index are fetched.
function dropWarm() {
  if (warm) { warm.removeAttribute('src'); warm.load(); warm = null; }
}
for (const when of ['canplaythrough', 'playing']) v.addEventListener(when, () => {
  const next = step(1);
  if (warm || v.paused || v.readyState < 4 || navigator.connection?.saveData || !url(next)) return;
  if (window.elsewhere) return elsewhere.next(url(next));
  warm = el('video', { preload: next.size < 15e6 ? 'auto' : 'metadata', muted: true, src: url(next) });
});
v.addEventListener('playing', () => { $('badge').hidden = true; });
v.addEventListener('loadedmetadata', () => { if (resumeAt) v.currentTime = resumeAt; resumeAt = 0; });
v.addEventListener('ended', () => {
  const mode = $('end').value;
  if (mode === 'next' && (shown !== lab || chosen().includes(step(1)))) select(step(1), true);
  if (mode === 'repeat') { v.currentTime = 0; v.play().catch(() => {}); }
});
v.addEventListener('error', () => {
  if (webm && current.src.webm && (v.error?.code === 3 || v.error?.code === 4 && !window.elsewhere)) {   // claimed support but couldn't decode
    webm = false; dropWarm(); $('uneven').hidden = !!current.rate?.mp4; resumeAt ||= wanted === null ? v.currentTime : middle(wanted); load(!v.paused);
  } else announce('The video did not load. After a check of the connection it can be chosen again.');
});

const toPlayer = () => { if (!current) return; clearTimeout(keepAddress.timer); history.replaceState(null, '', address()); shown = listOf(current); render(); moved(); siteLinks(); history.pushState(null, '', address()); scrollTo(0, 0); };
// Back returns to the video or the composite from which the other one was opened.
$('goplayer').onclick = e => { if (e.ctrlKey || e.metaKey || e.shiftKey || !current) return; e.preventDefault(); if (shown === lab) toPlayer(); };
$('gomaker').onclick = e => { if (e.ctrlKey || e.metaKey || e.shiftKey) return; if (shown === lab) e.preventDefault(); else $('openmaker').onclick(); };
$('menu').onclick = () => { $('menu').ariaExpanded = document.body.classList.toggle('menu'); if (document.body.classList.contains('menu')) $('asked').focus(); };
siteSearch($('asked').form);
$('prev').onclick = () => pick(step(-1));
$('next').onclick = () => pick(step(1));
$('speed').onchange = () => { v.defaultPlaybackRate = v.playbackRate = +$('speed').value; };   // the default is what the next video starts with
$('view').onclick = e => {
  if (!e.target.dataset.view) return;
  view = e.target.dataset.view; store.set('view', view); dropWarm(); render();
  order = orderOf(listOf(current)); nameSteps();
};
$('end').value = store.get('end', 'next');
$('end').onchange = () => store.set('end', $('end').value);
$('keep').checked = store.get('keep', '1') === '1';
$('keep').onchange = () => store.set('keep', $('keep').checked ? '1' : '0');
addEventListener('keydown', e => {
  if (e.ctrlKey || e.metaKey || e.altKey || e.target.matches('select, input:not([type=checkbox], [type=range])')) return;
  const key = e.key.toLowerCase();
  if (shown !== lab || !$('dock').hidden) {
    if (e.key === ',') return stepFrame(-1);
    if (e.key === '.') return stepFrame(1);
    if (key === 'k') return toggle();
  }
  if (shown === lab) { if (key === '/') { e.preventDefault(); return pictureList.open(); } return labKey(e); }
  if (key === 'n') pick(step(1));
  if (key === 'p') pick(step(-1));
  if (key === 'c') lookCloser($('close').hidden);
  if (key === '/') { e.preventDefault(); videoList.open(); }
  if (key === ' ' && e.target === document.body) { e.preventDefault(); toggle(); }
});

// ---- Frames: number n, counted from 0 as in the composites, is on screen from n / rate seconds. viewer/frames.py measured the
// rates and checked every frame of every copy; where they are uneven, the average is used and the page says so. ----
const lastFrame = (x = current) => x.pixels.frames - 1;
const rate = (x = current) => x.rate?.[kind(x)] ?? lastFrame(x) / x.pictureEnd;
const middle = n => Math.min((n + .5) / rate(), current.duration - .002);   // half-way through a frame, so rounded times cannot land on its neighbour
const exact = t => { const ms = Math.round(t * 1000), h = Math.floor(ms / 3.6e6), m = Math.floor(ms / 6e4) % 60; return `${h ? `${h}:${String(m).padStart(2, '0')}` : m}:${(ms % 6e4 / 1000).toFixed(3).padStart(6, '0')}`; };
let media = null, wanted = null;   // the time stamp of the frame on screen, as the browser reports it; the frame asked for, until the video plays or is moved otherwise
function frameNow() {
  if (wanted !== null) return wanted;
  const byClock = Math.floor(v.currentTime * rate() + .02), seen = media === null ? byClock : Math.round(media * rate());
  return Math.max(0, Math.min(lastFrame(), Math.abs(byClock - seen) > 1 ? byClock : seen));   // some files store a repeated frame as nothing at all, and the browser reports nothing then
}
function showFrame(n) {
  v.pause();
  wanted = Math.max(0, Math.min(lastFrame(), Math.round(n)));
  if (v.readyState) v.currentTime = middle(wanted); else resumeAt = middle(wanted);
  moved(); keepAddress();
}
const stepFrame = d => showFrame(frameNow() + d);
const toggle = () => { if (v.paused) v.play().catch(() => {}); else v.pause(); };
function moved() {   // another frame is on screen, or will be in a moment
  if (!current) return;
  const n = frameNow();
  if (document.activeElement !== $('frame') || v.paused) $('frame').value = n;
  if (!typing) { $('when').value = clock(n / rate()); if (!seeking) { $('seek').value = v.currentTime; knob('seek'); } }
  $('back').disabled = n === 0; $('on').disabled = n === lastFrame();
  placeMark(); mapMark(); look();
}
let typing = false;   // while a time is typed, the video leaves the box alone
$('when').onfocus = () => { typing = true; $('when').value = exact(frameNow() / rate()); $('when').select(); };
$('when').onblur = () => { typing = false; moved(); };
$('when').onkeydown = e => {
  if (e.key !== 'Enter') return;
  const t = $('when').value.trim();
  typing = false;
  if (/^(\d+:){0,2}\d+(\.\d*)?$/.test(t)) showFrame(Math.floor(t.split(':').reduce((sum, part) => sum * 60 + +part, 0) * rate() + .05)); else moved();
  $('when').blur();
};
if (v.requestVideoFrameCallback) {
  const seen = (_, about) => { media = about.mediaTime; moved(); v.requestVideoFrameCallback(seen); };
  v.requestVideoFrameCallback(seen);
} else for (const when of ['timeupdate', 'seeked']) v.addEventListener(when, moved);
v.addEventListener('loadeddata', moved);
v.addEventListener('seeking', () => { if (wanted !== null && Math.abs(v.currentTime - middle(wanted)) > .001) wanted = null; });   // moved by the video's own controls
v.addEventListener('seeked', () => { look(); keepAddress(); });
v.addEventListener('play', () => { wanted = null; playSign(true); });
v.addEventListener('pause', () => { playSign(false); keepAddress(); });
v.addEventListener('emptied', () => { playSign(false); });
$('back').onclick = () => stepFrame(-1);
$('on').onclick = () => stepFrame(1);
$('toggle').onclick = toggle;
$('frame').onchange = () => { if (Number.isFinite($('frame').valueAsNumber)) showFrame($('frame').valueAsNumber); else moved(); };
// The player's own controls, drawn like the sound players of the wiki
const playSign = on => { $('toggle').innerHTML = on ? signs.pause : signs.play; $('toggle').ariaLabel = on ? 'Pause' : 'Play'; };
const announce = text => { $('badge').hidden = !text; $('badge').textContent = text ?? ''; };
playSign(false);
const knob = id => $(id).style.setProperty('--at', `${$(id).value / $(id).max * 100}%`);   // the line is white up to the knob
let seeking = false;
$('seek').oninput = () => { seeking = true; knob('seek'); wanted = null; if (v.readyState) v.currentTime = +$('seek').value; else resumeAt = +$('seek').value; };
$('seek').onchange = () => { seeking = false; };
v.onclick = toggle;
$('begin').innerHTML = signs.play;   // on the picture until the video is first played or moved: many begin black
// Behind it is the video's thumbnail, until the video has its own first frame, which often takes a while on a slow connection.
const begun = () => { const moved = wanted !== null || v.currentTime > 0 || !!resumeAt; $('begin').hidden = moved || !v.paused; $('flash').hidden = !current?.flash || warned === current || !v.paused; $('still').hidden = moved || v.readyState > 1; };
for (const when of ['play', 'playing', 'seeking', 'loadedmetadata', 'loadeddata', 'emptied']) v.addEventListener(when, begun);
for (const when of ['waiting', 'seeking']) v.addEventListener(when, () => { clearTimeout(announce.timer); announce.timer = setTimeout(() => { if (v.readyState < 3 && !v.error) announce('Loading…'); }, 400); });
for (const when of ['playing', 'seeked', 'canplay']) v.addEventListener(when, () => { clearTimeout(announce.timer); announce(); });
const loudness = () => { const off = v.muted || !v.volume; $('mute').innerHTML = off ? signs.still : signs.loud; $('mute').ariaLabel = off ? 'Sound on' : 'Sound off'; $('loud').value = v.muted ? 0 : v.volume; knob('loud'); };
$('mute').onclick = () => { v.muted = !v.muted; if (!v.muted && !v.volume) v.volume = .6; };
$('loud').oninput = () => { v.muted = false; v.volume = +$('loud').value; };
v.addEventListener('volumechange', loudness); loudness();
$('full').innerHTML = signs.full;
$('full').onclick = () => { if (document.fullscreenElement) document.exitFullscreen(); else if ($('player').requestFullscreen) $('player').requestFullscreen(); else v.webkitEnterFullscreen?.(); };

// The address names the video, the frame and what is open: #brine/3@f120,close,point12.30,contrast16
function address() {
  const n = current ? frameNow() : 0;
  if (shown === lab) return `#composites/${source.key}@${width}${settings()}${bar ? `,bar${bar}` : ''}${narrowed() ? `,videos${numberAt(source, span.a)}-${numberAt(source, span.b)}` : ''}${partAt() >= 0 && n ? `,f${partAt() + n}` : ''}`;
  const open = !$('close').hidden, more = [n && `f${n}`, open && 'close', open && held && `point${held.x}.${held.y}`, open && gain() > 1 && `contrast${gain()}`].filter(Boolean);
  return `#${current.coll}/${current.slug}${more.length ? '@' + more : ''}`;
}
function keepAddress() {   // browsers limit how often the address may change
  clearTimeout(keepAddress.timer);
  keepAddress.timer = setTimeout(() => { if (shown === lab || v.paused) history.replaceState(null, '', address()); }, 250);
}
$('copy').onclick = async () => {
  const link = location.origin + location.pathname + address();
  try { await navigator.clipboard.writeText(link); $('copy').textContent = 'Address copied'; } catch { prompt('The address of this frame:', link); }
  setTimeout(() => { $('copy').textContent = 'Copy link to this frame'; }, 1500);
};

// The player itself moves beside a composite that holds its video, so that both can be seen.
const small = matchMedia('(max-width:760px)');
function place() {
  document.title = `${shown === lab ? 'Composite maker' : current?.title ?? 'Player'} · Unfavorable Semicircle`;
  const beside = shown === lab && partAt() >= 0 && (!small.matches || dockAsked), home = beside ? $('dock') : $('pair'), player = $('player');
  $('dock').hidden = !beside; $('bench').classList.toggle('docked', beside);
  if (shown === lab && !beside) v.pause();
  if (player.parentNode === home) return;
  const playing = !v.paused;
  home.prepend(player);   // which pauses it
  if (playing) v.play().catch(() => {});
}
small.addEventListener('change', place);

// ---- Look closer: the frame on screen, enlarged, with the colours this browser shows ----
const lens = $('lens'), glass = $('glass'), glassCtx = glass.getContext('2d'), copy = el('canvas'), copyCtx = copy.getContext('2d', { willReadFrequently: true });
const gain = () => 2 ** $('contrast').value, rgbWords = (p, i) => `red ${p[i]}, green ${p[i + 1]}, blue ${p[i + 2]}`;
let held = null, over = null, times = 1, frameData = null;   // the point pressed, the point under the mouse, the enlargement
function lookCloser(open) {
  $('close').hidden = !open; $('closer').setAttribute('aria-pressed', open); $('map').hidden = open; $('watch').classList.toggle('closeup', open); if (open && small.matches) $('lens').scrollIntoView({ block: 'nearest' });
  if (open && v.readyState < 2) v.preload = 'auto';
  if (open) look();
  keepAddress();
}
function look() {
  if ($('close').hidden || shown === lab || site.closed(v, $('gainnote')) || v.readyState < 2 || !v.videoWidth) return;
  const w = v.videoWidth, h = v.videoHeight;
  if (copy.width !== w || copy.height !== h) { copy.width = glass.width = w; copy.height = glass.height = h; }
  copyCtx.drawImage(v, 0, 0, w, h);
  frameData = copyCtx.getImageData(0, 0, w, h).data;
  const seen = new Map(), sum = [0, 0, 0], all = w * h;
  for (let i = 0; i < frameData.length; i += 4) {
    const c = frameData[i] << 16 | frameData[i + 1] << 8 | frameData[i + 2];
    seen.set(c, (seen.get(c) ?? 0) + 1);
    for (let k = 0; k < 3; k++) sum[k] += frameData[i + k];
  }
  let main = 0, most = 0;
  for (const [c, n] of seen) if (n > most) { main = c; most = n; }
  const m = [main >> 16, main >> 8 & 255, main & 255], g = gain(), out = new ImageData(w, h);
  for (let i = 0; i < frameData.length; i++) out.data[i] = i % 4 === 3 ? 255 : g === 1 ? frameData[i] : Math.abs(frameData[i] - m[i % 4]) * g;
  glassCtx.putImageData(out, 0, 0);
  $('most').style.background = `rgb(${m})`;
  $('main').textContent = `Main color: ${rgbWords(m, 0)}, in ${most.toLocaleString()} of ${all.toLocaleString()} pixels (${(Math.floor(most / all * 1000) / 10)}%). Average: ${sum.map(s => Math.round(s / all)).join(', ')}.`;
  $('gain').textContent = g === 1 ? 'off' : `×${g}`;
  $('gainnote').textContent = g > 1 ? `Each pixel's difference from the main color, times ${g}. Black is the main color itself. Faint blocks may come from video compression.`
    : most === all ? 'This whole frame is one color.' : most / all > .9 ? 'Nearly all of this frame is one color. Raise the contrast to see what differs.' : 'Raising the contrast shows only what differs from the main color.';
  sizeGlass(); readPoint();
}
const fitTimes = () => Math.max(1, Math.floor(Math.min(lens.clientWidth / glass.width, lens.clientHeight / glass.height)));
let enlarge = 0;   // how many times doubled beyond the size that fits
function sizeGlass() {
  times = fitTimes() * 2 ** enlarge;
  $('pane').style.width = glass.width * times + 'px'; $('pane').style.height = glass.height * times + 'px';
  $('times').textContent = `×${times}`; $('smaller').disabled = !enlarge; $('bigger').disabled = enlarge > 3;
}
function readPoint() {
  const p = held ?? over;
  $('dot').hidden = !p || !frameData;
  if ($('dot').hidden) { $('ink').style.background = 'none'; $('point').textContent = 'Point at the picture, or press it, to read a pixel.'; return; }
  p.x = Math.min(p.x, copy.width - 1); p.y = Math.min(p.y, copy.height - 1);
  const i = (p.y * copy.width + p.x) * 4;
  Object.assign($('dot').style, { left: p.x * times + 'px', top: p.y * times + 'px', width: times + 'px', height: times + 'px' });
  $('ink').style.background = `rgb(${frameData.slice(i, i + 3)})`;
  $('point').textContent = `Across ${p.x}, down ${p.y} (the top left is 0, 0): ${rgbWords(frameData, i)}${held ? '. Held; press it again to let go.' : ''}`;
}
const pixelUnder = e => { const b = glass.getBoundingClientRect(), at = (d, n) => Math.max(0, Math.min(n - 1, Math.floor(d / times))); return { x: at(e.clientX - b.left, copy.width), y: at(e.clientY - b.top, copy.height) }; };
$('pane').onpointermove = e => { if (e.pointerType === 'mouse' && !held) { over = pixelUnder(e); readPoint(); } };
$('pane').onpointerleave = () => { over = null; readPoint(); };
$('pane').onclick = e => { const p = pixelUnder(e); held = held && held.x === p.x && held.y === p.y ? null : p; readPoint(); keepAddress(); };
$('contrast').oninput = () => { look(); keepAddress(); };
function zoomGlass(d) {   // the held point, or else the middle, stays in the middle
  const p = held ?? { x: (lens.scrollLeft + lens.clientWidth / 2) / times, y: (lens.scrollTop + lens.clientHeight / 2) / times };
  enlarge = Math.max(0, Math.min(4, enlarge + d)); sizeGlass(); readPoint();
  lens.scrollTo(p.x * times - lens.clientWidth / 2, p.y * times - lens.clientHeight / 2);
}
$('smaller').onclick = () => zoomGlass(-1);
$('bigger').onclick = () => zoomGlass(1);
$('closer').onclick = () => lookCloser($('close').hidden);
$('shut').onclick = () => lookCloser(false);
$('saveframe').onclick = () => {
  if (!frameData) return;
  const name = `${fileName(`${current.coll}/${current.slug}`)}-f${frameNow()}${gain() > 1 ? `-contrast${gain()}` : ''}.png`;
  glass.toBlob(b => { const href = URL.createObjectURL(b); el('a', { href, download: name }).click(); setTimeout(() => URL.revokeObjectURL(href), 1000); });
};
new ResizeObserver(() => { if (frameData && !$('close').hidden) { sizeGlass(); readPoint(); } }).observe(lens);

// ---- Composites: one pixel per frame, wrapped at an adjustable width ----
// A series joined: the server has the frames of three series in one file, and those of the others are put together here from their videos.
const joined = lists.filter(l => l !== singles).map(l => {
  const parts = l.videos.filter(x => x.pixels && x.slug !== 'brother-2b'), whole = data.series.find(s => s.coll === l.key);   // the second copy of ♐ BROTHER 2 is not a part of the picture
  return { key: l.key, name: l.name, title: `${l.name}, all ${count(parts.length)} joined`, parts, pixels: whole?.pixels ?? { frames: parts.reduce((n, x) => n + x.pixels.frames, 0), widths: [] } };
});
// The videos of Stabilitory Newing are bar charts, and the height of one bar through all frames is a picture (see composites.py). The charts change every step frames.
const BARS = Object.fromEntries(data.columns.map(c => [c.name, { step: c.step, parts: c.videos.map(i => videos[i]), pixels: c.pixels }])), BARKEY = { brother: 'columns/brother', belt: 'columns/belt', 'one-offs/rate': 'columns/rate' };
const barsOf = x => BARS[x.coll === 'one-offs' ? x.slug : x.coll];   // of a video
const barsIn = s => s.parts.length ? barsOf(s.parts[0]) : undefined;   // of a picture
// One character per video (see spoken.py).
const CHARS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
const spokenItems = data.spoken.map(s => ({ key: `spoken/${s.key}`, title: s.title, spoken: true, parts: [], pixels: s.pixels }));
// One colour per video: the separate series of the original channel (see clouds.py).
const clipItems = (data.clips ?? []).map(s => ({ key: s.key, title: s.title, clips: true, sure: s.sure, group: 'clips', parts: [], pixels: s.pixels }));
const sources = [...joined, ...spokenItems, ...clipItems, ...videos.filter(x => x.pixels).map(x => ({ key: `${x.coll}/${x.slug}`, title: x.title, group: x.coll, parts: [x], pixels: x.pixels }))];
const stage = $('stage'), sheet = $('sheet'), canvas = $('canvas'), ctx = canvas.getContext('2d'), grip = $('grip');
const ZOOMS = [.125, .25, .5, .75, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32], GRIP = 44, SLIDE_MIN = 8;
const cache = new Map();   // files by address, the latest last
let raw = null, bar = 0, span = { a: 0, b: 0, from: 0, n: 0 }, dockAsked = false, opening = 0;   // the bytes of what is drawn; the column of the bar chart, or 0 for the average colour; the first and last video drawn, the frames before them and in them
// The videos drawn of a series, by their place in it. A series is numbered as in its titles, the spoken characters of BRILL, NIL and POINT too; the others by the order of posting, from 1.
const units = s => s.parts.length || s.pixels.frames, fromZero = s => /^spoken\/(brill|nil|point)$/.test(s.key);
const numberAt = (s, i) => s.parts.length ? parseInt(s.parts[i].label) : fromZero(s) ? i : i + 1;
const narrowed = () => units(source) > 1 && (span.a > 0 || span.b < units(source) - 1);
const chosen = () => source.parts.length > 1 ? source.parts.slice(span.a, span.b + 1) : source.parts;
const step1 = () => bar ? barsIn(source).step : 1;   // frames to a pixel
const MOST = () => small.matches ? 6e6 : 16e6;   // frames drawn at once: about 10 bytes of memory each
function setSpan(s, first, last) {   // from the numbers asked for to the nearest ones there are
  const n = units(s), place = Array.from({ length: s.parts.length }, (_, i) => numberAt(s, i)), index = (x, up) => { if (!place.length) return x - (fromZero(s) ? 0 : 1); const i = up ? place.findIndex(p => p >= x) : place.findLastIndex(p => p <= x); return i < 0 ? up ? n - 1 : 0 : i; };
  let a = Number.isFinite(first) ? index(Math.trunc(first), true) : 0, b = Number.isFinite(last) ? index(Math.trunc(last), false) : n - 1;
  a = Math.max(0, Math.min(n - 1, a)); b = Math.max(0, Math.min(n - 1, b)); if (a > b) [a, b] = [b, a];
  const asked = b, sum = (i, j) => s.parts.slice(i, j).reduce((t, x) => t + x.pixels.frames, 0);
  if (s.parts.length > 1) while (b > a && sum(a, b + 1) > MOST()) b--;
  span = s.parts.length ? { a, b, from: s.parts.length > 1 ? sum(0, a) : 0, n: sum(a, b + 1) } : { a, b, from: a, n: b - a + 1 };
  $('rangebox').hidden = n < 2; $('first').value = numberAt(s, a); $('last').value = numberAt(s, b); $('whole').disabled = a === 0 && b === n - 1 || asked !== b && a === 0;
  $('rangeof').textContent = `of ${numberAt(s, 0).toLocaleString()} to ${numberAt(s, n - 1).toLocaleString()}`; $('rangenote').hidden = asked === b;
  if (asked !== b) $('rangenote').textContent = `Videos ${numberAt(s, a)} to ${numberAt(s, b)} are drawn. The series is too long to be drawn whole: the limit is ${MOST() / 1e6} million frames at once. The fields “Videos … to …” choose another part.`;
}
const fileName = key => { const [coll, slug] = key.split('/'), start = { brother: 'newing-brother-', belt: 'newing-belt-', brine: 'brine-', clips: 'original-series-', spoken: 'spoken-characters-' }[coll] ?? ''; return !slug ? `${coll === 'brine' ? '' : 'newing-'}${coll}` : start + slug; };   // for a saved picture
let source = sources.find(s => s.key === 'one-offs/lock') ?? sources[0], rgb = null, pixels = null, width = 100, zoom = 1, queued = false;
let fitted = true, skip = 0, pinned = null, bestWidth = 100;   // the zoom follows the size of the picture; pixels left out at the start; the pixel held; where Reset goes

// Row lengths established on /wiki/true-sizes, with the size of the whole picture before it was saved as video.
// To three places where the row is a broken number: over 250 rows, 197.4 for 197.368 is eight columns. Checked in analysis/best-width.
const KNOWN = {
  'one-offs/lock': [197.368, '250 × 250'], 'one-offs/relock': [197.368, '250 × 250'], 'one-offs/brill-49999-long': [789.474, '1000 × 50'], brine: [540.7, '1000 × 160'], 'brine/one': [540.54, '1000 × 160, in 16 videos'], 'series/numbered': [540.54, '1000 × 160, in 16 videos'],
  'series/brother': [667.83, '512 × 512'], 'one-offs/harvest': [750, '700 × 700'], 'series/fond': [1500, '200 × 228'], 'one-offs/golden': [769, '769 × 769'], 'series/broad': [1000, '1000 × 1000'],
  'one-offs/jalvinsach': [1000, '1000 × 250'], 'one-offs/loyal': [256, '256 × 256'], 'one-offs/rapid': [500, '500 × 500'], 'one-offs/port': [398.4, '332 × 332'], 'one-offs/run': [538.8, '449 × 449'],
  'one-offs/node': [838.8, '699 × 299'], 'one-offs/cfo': [438, '365 × 271'], 'one-offs/gen': [288, '240 × 208'], 'one-offs/revi': [38.4, '32 × 32'],
  'columns/brother': [100, '100 × 100'], 'columns/belt': [365, '365 × 365'], 'one-offs/rate': [128, '128 × 128'], 'columns/rate': [128, '128 × 128'],
};
// Row lengths that the wiki's pages use where none is established.
const USED = { 'one-offs/stem': 1000, 'one-offs/cullet': 1152, 'one-offs/root': 887, 'one-offs/bring': 73.5, 'one-offs/coef': 99.6, 'one-offs/quot': 11, 'one-offs/fold': 37, 'one-offs/diagonal': 210, 'one-offs/574016': 26, 'one-offs/ddr-done': 20, 'series/locus': 768, 'series/dual': 1538, 'series/clean': 495.484, 'series/breadth': 1214.118, 'one-offs/form-0': 1664, 'one-offs/form-1': 1664, 'one-offs/form-2': 1664, 'clips/season-21': 6, 'clips/season-22': 10 };
// New frames in every 30, where the wiki gives them, and the row length and size without the repeats.
const RHYTHM = { 'one-offs/port': 25, 'one-offs/run': 25, 'one-offs/node': 25, 'one-offs/cfo': 25, 'one-offs/gen': 25, 'one-offs/coef': 25, 'one-offs/revi': 25, 'one-offs/cullet': 25, 'one-offs/stem': 25, 'one-offs/harvest': 28, 'series/brother': 23, 'series/fond': 4, 'series/dual': 15, 'series/moth': 25 };
const ONCE = { 'one-offs/port': 332, 'one-offs/run': 449, 'one-offs/node': 699, 'one-offs/cfo': 365, 'one-offs/gen': 240, 'one-offs/coef': 83, 'one-offs/revi': 32, 'one-offs/cullet': 960, 'one-offs/harvest': 700, 'series/brother': 512, 'series/fond': 200, 'series/dual': 769 };
// ---- The best row length, calculated from the colours: the same steps as tools/best_width.py, which explains them. Change both together;
// analysis/best-width/agree.mjs compares their answers. The work is cut into short pieces (each yield is a place to pause), so that the page stays usable. ----
const finder = (() => {
  const SHORTEST = 12, LONGEST = 4000, FEWEST_ROWS = 5, THREAD = 40, MOST_ROWS_APART = 512, REACH = .5, NEIGHBOURS = 16, RHYTHM = 30, MOST_SLIP = 5, LIMIT = 6, CLEAR = 10, CONTROL_FRAMES = 131072, CONTROLS = 5;
  const doubled = n => 2 ** Math.ceil(Math.log2(2 * n)), shortest = n => Math.max(SHORTEST, Math.ceil(Math.sqrt(n / THREAD)));
  const rowsApart = (n, w) => Math.max(1, Math.min(MOST_ROWS_APART, Math.floor(REACH * n / w)));
  const middle = list => { const s = Float64Array.from(list).sort(), h = s.length >> 1; return s.length ? s.length % 2 ? s[h] : (s[h - 1] + s[h]) / 2 : 0; };
  let turns = null;   // cosines and sines for the largest transform so far
  function* transform(re, im) {   // the rhythms of a list (Fourier transform), in place
    const n = re.length;
    if (!turns || turns.n < n) { turns = { n, c: new Float64Array(n / 2), s: new Float64Array(n / 2) }; for (let i = 0; i < n / 2; i++) { turns.c[i] = Math.cos(2 * Math.PI * i / n); turns.s[i] = -Math.sin(2 * Math.PI * i / n); } yield; }
    for (let i = 1, j = 0; i < n; i++) {
      let bit = n >> 1;
      for (; j & bit; bit >>= 1) j ^= bit;
      j ^= bit;
      if (i < j) { let t = re[i]; re[i] = re[j]; re[j] = t; t = im[i]; im[i] = im[j]; im[j] = t; }
    }
    yield;
    const { c, s } = turns;
    for (let half = 1; half < n; half *= 2) {
      const step = turns.n / 2 / half;
      for (let a = 0, done = 0; a < n; a += 2 * half) {
        for (let k = 0, t = 0, p = a, q = a + half; k < half; k++, t += step, p++, q++) {
          const x = re[q] * c[t] - im[q] * s[t], y = re[q] * s[t] + im[q] * c[t];
          re[q] = re[p] - x; im[q] = im[p] - y; re[p] += x; im[p] += y;
        }
        if ((done += half) >= 131072) { done = 0; yield; }
      }
    }
  }
  function* pair(one, two, size) {   // the rhythms of two lists at once
    const re = new Float64Array(size), im = new Float64Array(size);
    re.set(one); if (two) im.set(two);
    yield* transform(re, im);
    return [re, im];
  }
  function strengths([re, im], which) {   // of the first or second list of a pair, for the rhythms 0 to half the size
    const n = re.length, out = new Float64Array(n / 2 + 1);
    for (let k = 0; k <= n / 2; k++) {
      const m = (n - k) % n, a = which ? im[k] + im[m] : re[k] + re[m], b = which ? re[m] - re[k] : im[k] - im[m];
      out[k] = (a * a + b * b) / 4;
    }
    return out;
  }
  function* back(one, two, size, length) {   // from strengths to likeness at every distance, two at once
    const re = new Float64Array(size), im = new Float64Array(size);
    for (let k = 0; k <= size / 2; k++) { const m = (size - k) % size; re[k] = re[m] = one[k]; if (two) im[k] = im[m] = two[k]; }
    yield* transform(re, im);
    return [re.slice(0, length), im.slice(0, length)].map(x => x.map(y => y / size));
  }
  function evenOut(power, padded, frames) {
    const count = power.length, use = new Uint8Array(count).fill(1), margin = Math.floor(3 * padded / frames), out = new Float64Array(count), total = new Float64Array(count + 1), used = new Float64Array(count + 1);
    use.fill(0, 0, 4);
    for (let i = 1; i <= RHYTHM / 2; i++) { const at = Math.floor(i * padded / RHYTHM + .5); use.fill(0, Math.max(0, at - margin), at + margin + 1); }
    let most = 0;
    for (let i = 0; i < count; i++) { const p = use[i] ? power[i] : 0; total[i + 1] = total[i] + p; used[i + 1] = used[i] + use[i]; if (p > most) most = p; }
    for (let i = 0; i < count; i++) {
      const half = Math.min(Math.max(i >> 1, 2), Math.floor(padded / NEIGHBOURS / 2)), low = Math.max(i - half, 0), high = Math.min(i + half + 1, count);
      const usual = (total[high] - total[low]) / Math.max(used[high] - used[low], 1);
      if (use[i] && usual > most * 1e-9) out[i] = power[i] / usual;
    }
    return out;
  }
  const usualLikeness = (curve, longest) => 1.4826 * middle(curve.subarray(shortest(curve.length), longest).map(Math.abs)) + 1e-12;
  function channel(rgb, c) {
    const n = rgb.length / 3, out = new Float64Array(n); let sum = 0;
    for (let i = 0, p = c; i < n; i++, p += 3) sum += out[i] = rgb[p];
    for (let i = 0; i < n; i++) out[i] -= sum / n;
    return out;
  }
  function changes(rgb) {   // the edges: how much the colour changes from the frame before
    const n = rgb.length / 3, out = new Float64Array(n); let sum = 0;
    for (let i = 1, p = 3; i < n; i++, p += 3) sum += out[i] = Math.log1p(Math.abs(rgb[p] - rgb[p - 3]) + Math.abs(rgb[p + 1] - rgb[p - 2]) + Math.abs(rgb[p + 2] - rgb[p - 1]));
    for (let i = 0; i < n; i++) out[i] -= sum / n;
    return out;
  }
  function* measure(rgb, coloursOnly) {
    const n = rgb.length / 3, size = doubled(n), a = yield* pair(channel(rgb, 0), channel(rgb, 1), size), b = yield* pair(channel(rgb, 2), coloursOnly ? null : changes(rgb), size);
    const colours = new Float64Array(size / 2 + 1);
    for (const power of [strengths(a, 0), strengths(a, 1), strengths(b, 0)]) { const even = evenOut(power, size, n); for (let i = 0; i < even.length; i++) colours[i] += even[i]; yield; }
    yield;
    const curves = yield* back(colours, coloursOnly ? null : evenOut(strengths(b, 1), size, n), size, n), longest = Math.max(2 * shortest(n), Math.min(LONGEST, Math.floor(n / FEWEST_ROWS)));
    return curves.map(curve => { if (curve[0] > 0) { const first = curve[0]; for (let i = 0; i < n; i++) curve[i] /= first; } const unit = usualLikeness(curve, longest); for (let i = 0; i < n; i++) curve[i] /= unit; return curve; });
  }
  function at(curve, distance) { const whole = Math.min(Math.floor(distance), curve.length - 2), part = distance - whole; return curve[whole] * (1 - part) + curve[whole + 1] * part; }
  function score(curve, width, most, notMultipleOf = 0) {
    let total = 0, groups = 0;
    for (let first = 1; first <= most; first *= 2) {
      let group = 0, members = 0;
      for (let k = first; k < Math.min(2 * first, most + 1); k++) if (!notMultipleOf || k % notMultipleOf) { group += at(curve, width * k); members++; }
      if (members) { total += group / Math.sqrt(members); groups++; }
    }
    return total / Math.sqrt(Math.max(1, groups));
  }
  function tops(widths, scores, howMany, apart) {
    const chosen = [];
    while (chosen.length < howMany) {
      let best = -1;
      for (let i = 0; i < widths.length; i++) if ((best < 0 || scores[i] > scores[best]) && chosen.every(j => Math.abs(widths[i] - widths[j]) > apart)) best = i;
      if (best < 0) break;
      chosen.push(best);
    }
    return chosen.map(i => widths[i]);
  }
  function exact(curve, width) {
    const parts = 2 ** Math.ceil(Math.log2(8 * rowsApart(curve.length, width))), centre = Math.floor(width * parts + .5), reach = Math.floor(parts / 16);
    let best = null; const most = rowsApart(curve.length, (centre + reach) / parts);
    for (let i = centre - reach; i <= centre + reach; i++) { const s = score(curve, i / parts, most); if (!best || s > best[1]) best = [i / parts, s]; }
    return best;
  }
  function* lookNear(curve, centre, reach, howMany, apart = .4) {
    const low = Math.max(shortest(curve.length), centre - reach), high = centre + reach, widths = [], scores = [], most = Math.min(32, rowsApart(curve.length, high));
    for (let i = Math.ceil(low * 128); i <= Math.floor(high * 128); i++) { widths.push(i / 128); scores.push(score(curve, i / 128, most)); }
    const out = [];
    for (const w of tops(widths, scores, howMany, apart)) { yield; out.push(exact(curve, w)); }
    return out;
  }
  const byScore = (a, b) => b[1] - a[1];
  function* candidates(curve, longest) {
    const n = curve.length, least = shortest(n), widths = [], scores = [], weights = [0, 1, .5 ** .5, .5 ** .5, .5, .5, .5, .5];
    for (let i = least * 8; i < longest * 8; i++) {
      let s = 0; const w = i / 8;
      for (let k = 1; k < 8; k++) if (w * k < REACH * n) s += at(curve, w * k) * weights[k];
      widths.push(w); scores.push(s);
    }
    yield;
    const middles = tops(widths, scores, 8, 4);
    yield;
    for (const w of [...middles]) for (const q of [2, 3, 4, 5]) if (w / q >= least) middles.push(w / q);
    const found = [];
    for (let i = 0; i < middles.length; i++) {
      if (middles.slice(0, i).some(m => Math.abs(m - middles[i]) < 1.5)) continue;
      for (const f of yield* lookNear(curve, middles[i], 2.5, 4)) if (found.every(o => Math.abs(f[0] - o[0]) > .3)) found.push(f);
    }
    return found.sort(byScore);
  }
  function* shortestRow(curve, found) {
    const [width, points] = found[0];
    for (const q of [2, 3, 5]) {
      if (width / q < shortest(curve.length)) continue;
      const near = yield* lookNear(curve, width / q, .6, 1);
      if (near.length && score(curve, near[0][0], rowsApart(curve.length, near[0][0]), q) >= Math.max(LIMIT, .2 * points)) return yield* shortestRow(curve, near);
    }
    return found[0];
  }
  function* settle(curves, width, reach = .4) {
    const both = curves[0].map((v, i) => (v + curves[1][i]) / Math.SQRT2);
    let [found, points] = (yield* lookNear(both, width, reach, 5, .06)).reduce((a, b) => b[1] > a[1] ? b : a);
    const whole = Math.floor(found + .5);
    if (Math.abs(whole - found) <= .1 && Math.abs(whole - width) <= reach && score(both, whole, rowsApart(both.length, found)) >= .95 * points) found = whole;
    return [found, score(curves[0], found, rowsApart(both.length, found))];
  }
  const varied = rgb => { for (let i = 3; i < rgb.length; i++) if (rgb[i] !== rgb[i % 3]) return true; return false; };
  function* bestWidths(rgb, near, control) {
    const n = rgb.length / 3, longest = Math.min(LONGEST, Math.floor(n / FEWEST_ROWS));
    if (longest < 2 * shortest(n) || !varied(rgb)) return { best: null, found: [] };
    const curves = yield* measure(rgb, control);
    const found = near ? (yield* lookNear(curves[0], near, 1, 4)).sort(byScore) : yield* candidates(curves[0], longest);
    if (control || !found.length) return { best: null, found };
    return { best: yield* settle(curves, (near ? found[0] : yield* shortestRow(curves[0], found))[0]), found, curves };
  }
  function randomNumbers(count, seed) {
    const out = new Uint32Array(count);
    for (let i = 0; i < count; i++) {
      let x = i + seed * 1000003 >>> 0;
      x = Math.imul(x ^ x >>> 16, 0x45d9f3b) >>> 0; x = Math.imul(x ^ x >>> 15, 0x2c1b3c6d) >>> 0; out[i] = x ^ x >>> 16;
    }
    return out;
  }
  function hasRhythm(rgb) {
    const by = new Array(RHYTHM).fill(0);
    for (let p = 3, i = 1; p < rgb.length; p += 3, i++) if (rgb[p] !== rgb[p - 3] || rgb[p + 1] !== rgb[p - 2] || rgb[p + 2] !== rgb[p - 1]) by[i % RHYTHM]++;
    const mean = by.reduce((a, b) => a + b) / RHYTHM;
    return mean >= 5 && Math.min(...by) < .5 * mean;
  }
  function scrambled(rgb, seed, rhythm) {
    const n = rgb.length / 3, cut = randomNumbers(Math.floor(n / 20) + 1, seed), starts = [];
    for (let i = 0, a = 0; a < n; a += rhythm ? RHYTHM * (1 + cut[i++] % 2) : 20 + cut[i++] % 41) starts.push(a);
    const key = randomNumbers(starts.length, seed + 100), order = starts.map((_, i) => i).sort((a, b) => key[a] - key[b] || a - b), out = new Uint8Array(rgb.length);
    let to = 0;
    for (const i of order) { const piece = rgb.subarray(starts[i] * 3, (starts[i + 1] ?? n) * 3); out.set(piece, to); to += piece.length; }
    return out;
  }
  function* judge(rgb, [width, points]) {
    const n = rgb.length / 3, from = Math.max(0, Math.floor((n - CONTROL_FRAMES) / 2)), part = rgb.subarray(from * 3, (from + CONTROL_FRAMES) * 3), half = Math.floor(n / 2), halves = [], rhythm = hasRhythm(rgb);
    let control = 0;
    for (let seed = 1; seed <= CONTROLS; seed++) control = Math.max(control, (yield* bestWidths(scrambled(part, seed, rhythm), 0, true)).found[0]?.[1] ?? 0);
    for (const piece of [rgb.subarray(0, half * 3), rgb.subarray(half * 3)]) halves.push(piece.length / 3 < 3 * width || !varied(piece) ? null : yield* settle(yield* measure(piece), width));
    const strong = halves.every(h => h && h[1] >= .6 * LIMIT), apart = Math.max(0, ...halves.filter(Boolean).map(h => Math.abs(h[0] - width)));
    return { control, halves, word: points < Math.max(LIMIT, control * (rhythm ? 2 : 1.2)) ? 'none' : points >= CLEAR && strong ? apart * half / width <= 2 ? 'clear' : 'rough' : 'weak' };
  }
  function* slipAtJoins(rgb, lengths, width) {
    const n = rgb.length / 3, length = Math.min(...lengths);
    if (lengths.length < 2 || length < 2 * width) return null;
    const padded = doubled(n), size = doubled(Math.max(...lengths)), whole = new Float64Array(padded / 2 + 1), inside = new Float64Array(size / 2 + 1), levels = [];
    for (const two of [[0, 1], [2]]) {   // each channel evened out, as a list
      const [re, im] = yield* pair(...[0, 1].map(i => two[i] === undefined ? null : channel(rgb, two[i])), padded);
      const gains = two.map((_, i) => { const power = strengths([re, im], i); return evenOut(power, padded, n).map((e, k) => Math.sqrt(e / Math.max(power[k], 1e-300))); });
      const outRe = new Float64Array(padded), outIm = new Float64Array(padded);
      for (let k = 0; k < padded; k++) {   // take the pair apart, change each, put it together turned round, which transforms it back
        const m = (padded - k) % padded, f = Math.min(k, m), a = (re[k] + re[m]) / 2 * gains[0][f], b = (im[k] - im[m]) / 2 * gains[0][f], g = gains[1]?.[f] ?? 0, c = (im[k] + im[m]) / 2 * g, d = (re[m] - re[k]) / 2 * g;
        outRe[m] = a - d; outIm[m] = b + c;
      }
      yield; yield* transform(outRe, outIm);
      for (const [i, out] of [outRe, outIm].entries()) if (two[i] !== undefined) levels.push(out.slice(0, n).map(x => x / padded));
    }
    const add = (to, power) => { for (let i = 0; i < to.length; i++) to[i] += power[i]; };
    for (const two of [[levels[0], levels[1]], [levels[2]]]) {
      const all = yield* pair(two[0], two[1], padded); add(whole, strengths(all, 0)); if (two[1]) add(whole, strengths(all, 1));
      let start = 0;
      for (const l of lengths) { const one = yield* pair(two[0].subarray(start, start + l), two[1]?.subarray(start, start + l), size); add(inside, strengths(one, 0)); if (two[1]) add(inside, strengths(one, 1)); start += l; yield; }
    }
    const [all] = yield* back(whole, null, padded, length), [within] = yield* back(inside, null, size, length), across = all.map((x, i) => x - within[i]), unit = usualLikeness(within, Math.floor(length / 2));
    for (let i = 0; i < length; i++) within[i] /= unit;
    const near = yield* lookNear(within, width, .6, 1);
    if (!near.length || near[0][1] < LIMIT) return null;
    const row = near[0][0], rows = Math.min(8, Math.trunc((length - 1) / row - .5)), most = Math.trunc(4 * row), total = [];
    if (rows < 1) return null;
    for (let i = -most; i <= most; i++) { let t = 0; for (let k = 1; k <= rows; k++) t += at(across, Math.max(k * row + i / 8, 0)); total.push(t); }
    const usual = middle(total), spread = 1.4826 * middle(total.map(t => Math.abs(t - usual))) + 1e-12, best = total.indexOf(total.reduce((a, b) => Math.max(a, b)));
    return { row, late: (best - most) / 8, score: total[best] / spread };
  }
  function* run(rgb, lengths, near) {
    let { best, found, curves } = yield* bestWidths(rgb, near), slip = null;
    if (!best) return { word: 'none', found: [] };
    if (lengths.length > 1 && (slip = yield* slipAtJoins(rgb, lengths, best[0])) && slip.score >= LIMIT && Math.abs(slip.late) <= MOST_SLIP) {
      const length = rgb.length / 3 / lengths.length, centre = slip.row * length / (length - slip.late);
      best = yield* settle(curves, centre, Math.min(.4, .75 * centre / length));
    }
    return { width: best[0], score: best[1], ...yield* judge(rgb, best), found, slip, LIMIT };
  }
  return { run };
})();
// ---- End of the calculation ----
let keep = null, beat = null;   // the frames that are left, by their number in the whole picture; the rhythm found
const single = () => $('once').checked && source.parts.length > 0 && !bar;
function findRhythm(raw) {   // the method of analysis/true-sizes-page/check.py. A rhythm in 30 comes round every 30 frames, so the changes are first counted by place.
  const parts = []; let at = 0;
  for (const x of chosen()) {
    const n = x.pixels.frames, changes = new Uint32Array(30), places = new Uint32Array(30); let all = 0;
    for (let i = 0, p = at * 3; i < n - 1; i++, p += 3) {
      places[i % 30]++;
      if (Math.abs(raw[p] - raw[p + 3]) > 1 || Math.abs(raw[p + 1] - raw[p + 4]) > 1 || Math.abs(raw[p + 2] - raw[p + 5]) > 1) { changes[i % 30]++; all++; }
    }
    parts.push({ at, n, changes, places, all }); at += n;
  }
  const known = RHYTHM[source.key] ?? RHYTHM[family(source)];
  for (let f = known ?? 1; f <= (known ?? 29); f++) {
    let wrong = 0, luck = 0; const drops = [];
    for (const p of parts) {
      let best = null;
      for (let k = 0; k < 60; k++) {
        const drop = Array.from({ length: 30 }, (_, i) => Math.floor((i + 1) * f / 30 + k / 60 + 1e-9) === Math.floor(i * f / 30 + k / 60 + 1e-9)); let q = 0, m = 0;
        for (let i = 0; i < 30; i++) if (drop[i]) { q += p.changes[i]; m += p.places[i]; }
        if (!best || q < best.q) best = { q, m, drop };
      }
      wrong += best.q; luck += p.n > 1 ? p.all / (p.n - 1) * best.m : 0; drops.push(best.drop);
    }
    if (!known && !(luck >= 100 && wrong < luck / 4)) continue;
    const left = [];
    parts.forEach((p, j) => { for (let i = 0; i < p.n; i++) if (!i || !drops[j][(i - 1) % 30]) left.push(p.at + i); });
    return { f, wrong, luck: Math.round(luck), left: Uint32Array.from(left) };
  }
  return null;
}
const frameOf = i => span.from + (keep ? keep[i] : i * step1());
function pixelOf(n) {   // the pixel that shows frame n, or that n repeats
  n -= span.from;
  if (!keep) return Math.floor(n / step1());
  let lo = 0, hi = keep.length;
  while (hi - lo > 1) { const mid = lo + hi >> 1; if (keep[mid] <= n) lo = mid; else hi = mid; }
  return lo;
}
const family = s => s.key.replace(/^(series\/[a-z]+)-\d+b?$/, '$1').replace(/^brine\/.*/, 'brine/one');   // one video of BRINE has shorter rows than the 16 joined

const WHOLE3D = { brother: 'all/newing-brother', belt: 'all/newing-belt', brine: 'all/brine' };
// Another picture is another step for the browser's back button. The way of looking is kept. The known pictures of the bar charts are in the heights of the bars, so these open first.
function choose(s) {
  const bars = barsIn(s), to = `#composites/${s.key}@${settings(true)}${bars && (bar || !barsIn(source)) ? `,bar${bar || 3}` : ''}`;
  clearTimeout(keepAddress.timer); history.replaceState(null, '', address());
  if (location.hash === to) go(); else location.hash = to;
}
const pictures = l => { const s = joined.find(s => s.key === l.key); return { key: s.key, title: `${s.name}, ${s.key === 'series/numbered' ? '' : 'all videos '}joined`, more: s.key === 'series/moth' ? 'drawn in parts' : '', words: () => `${pageOf(s.key)} ${pageOf(`${l.videos[0].coll}/${l.videos[0].slug}`)} ${l.channel}`, of: partItems(l).filter(x => x.video.pixels), ofName: count(l.videos.length, 'single video') }; };
const videosIn = s => `${s.pixels.frames.toLocaleString()} videos`, spokenItem = s => ({ key: s.key, title: `${s.title.replace(/, (0 and 1|digits) only$/, '').replace(/, all$/, ', all seasons')}, spoken characters`, more: `${videosIn(s)}${s.title.match(/, (0 and 1|digits) only$/)?.[0] ?? ''}`, words: () => pageOf(s.key) });
const pictureList = chooser($('picturelist'), { id: 'pick', name: 'Pictures', unit: 'pictures', now: () => source?.key, go: x => choose(sources.find(s => s.key === x.key)), nothing: ['No picture fits.'],
  groups: [...CHANNELS.map(([channel]) => ({ name: channel, items: [
    ...channel === 'First channel' && clipItems.length ? [{ title: 'The original series', of: clipItems.map(s => ({ key: s.key, title: s.title, more: videosIn(s), words: () => pageOf(s.key) })), ofName: 'The original series: 25 seasons, by color' }] : [],
    ...lists.filter(l => l.channel === channel).map(pictures), ...singleItems(channel).filter(x => x.video.pixels),
  ] })), { name: 'Spoken characters, one pixel for each video', items: [...spokenItems.filter(s => !s.key.includes('season')).map(spokenItem), { title: 'Seasons', of: spokenItems.filter(s => s.key.includes('season')).map(spokenItem), ofName: 'The original series: 13 seasons, by spoken character' }] }] });
$('zoom').append(new Option('Fit', 'fit'), new Option('', 'own'), ...ZOOMS.map(z => new Option(`${z * 100}%`, z)));
$('zoom').options[1].hidden = true;

// The settings in the address and in the name of a saved file.
function settings(looksOnly) {
  return [!looksOnly && skip && `start${skip}`, $('negative').checked && 'invert', $('once').checked && 'norepeats', $('channel').value !== 'all' && $('channel').value, $('tone').value !== 'boosted' && $('tone').value,
    source.spoken && $('shade').value === '09' && 'digitsfirst', $('soft').value !== '1' && `smooth${$('soft').value}`, !looksOnly && !fitted && `zoom${+zoom.toFixed(3)}`].filter(Boolean).map(x => ',' + x).join('');
}
function useSettings(text) {
  const words = text.split(','), after = name => words.map(w => w.match(new RegExp(`^${name}(-?[\\d.]+)$`))?.[1]).find(Boolean), one = (id, d) => [...$(id).options].map(o => o.value).find(v => words.includes(v)) ?? d;
  skip = Math.trunc(+after('start') || 0); $('negative').checked = words.includes('invert'); $('once').checked = words.includes('norepeats');
  $('channel').value = one('channel', 'all'); $('tone').value = one('tone', 'boosted');
  $('shade').value = words.includes('digitsfirst') ? '09' : 'az';
  const s = after('smooth'); $('soft').value = ['3', '5', '9'].includes(s) ? s : '1';
  const z = +after('zoom'); fitted = !(z > 0); if (!fitted) zoom = Math.max(ZOOMS[0], Math.min(ZOOMS.at(-1), z));
}

// The frame data as RGB; for bar charts, the chosen column's height (0 to 38) as grey.
function readPixels() {
  if (source.spoken) {
    const shift = $('shade').value === '09' ? 10 : 0;   // rotate so 0 comes first
    rgb = new Uint8Array(raw.length * 3);
    raw.forEach((c, i) => c < 36 ? rgb.fill(Math.round((c + shift) % 36 * 255 / 35), i * 3, i * 3 + 3) : rgb[i * 3] = 110);
  } else if (!bar) {
    keep = beat = null; rgb = raw;
    if (single() && (beat = findRhythm(raw))) {
      keep = beat.left; rgb = new Uint8Array(keep.length * 3);
      keep.forEach((n, i) => { rgb[i * 3] = raw[n * 3]; rgb[i * 3 + 1] = raw[n * 3 + 1]; rgb[i * 3 + 2] = raw[n * 3 + 2]; });
    }
    sayOnce();
  }
  else {
    const set = barsIn(source); let before = span.from; if (source.parts.length < 2) for (const x of set.parts) { if (x === source.parts[0]) break; before += x.pixels.frames; }
    keep = beat = null; const n = total(), at = (bar - 1) * set.pixels.frames + before / set.step;
    rgb = new Uint8Array(n * 3);
    for (let i = 0; i < n; i++) rgb.fill(Math.round(raw[at + i] * 255 / 38), i * 3, i * 3 + 3);
  }
  forget(); colour(); queue();
}
const total = () => keep?.length ?? Math.floor(span.n / step1());
const rowStart = y => Math.round(y * width) + skip;        // fractional widths spread the remainder over rows
const rows = () => Math.max(1, Math.ceil((total() - skip) / width));
function placeOf(i) {   // the row and column of a pixel
  let y = Math.max(0, Math.floor((i - skip) / width) - 1);
  while (rowStart(y + 1) <= i) y++;
  return { x: i - rowStart(y), y };
}
const slideMax = () => Math.max(SLIDE_MIN + 1, Math.min(4000, total()));

function colour() {   // RGB bytes to packed RGBA: one channel or all, optionally stretched between two percentiles, optionally inverted
  const which = { red: [1, 0, 0], green: [0, 1, 0], blue: [0, 0, 1], grey: [.299, .587, .114] }[$('channelbox').hidden ? 'all' : $('channel').value];
  const n = rgb.length / 3, grey = which && new Uint8Array(n), seen = grey ?? rgb;
  if (grey) for (let i = 0, j = 0; i < n; i++, j += 3) grey[i] = rgb[j] * which[0] + rgb[j + 1] * which[1] + rgb[j + 2] * which[2] + .5;
  let lo = 0, hi = 255;
  if ($('tone').value !== 'saved' && !$('tone').disabled) {
    const hist = new Uint32Array(256);
    for (const b of seen) hist[b]++;
    const cut = seen.length * ($('tone').value === 'strong' ? .05 : .005);
    for (let n = 0; lo < 255 && (n += hist[lo]) <= cut;) lo++;
    for (let n = 0; hi > 0 && (n += hist[hi]) <= cut;) hi--;
    if (hi <= lo) { lo = 0; hi = 255; }
  }
  const turn = $('negative').checked, lut = Uint8ClampedArray.from({ length: 256 }, (_, i) => { const v = (i - lo) * 255 / (hi - lo); return turn ? 255 - v : v; });
  const out = new Uint8ClampedArray(n * 4);
  for (let i = 0, j = 0; j < out.length; i += 3, j += 4) {
    if (grey) out[j] = out[j + 1] = out[j + 2] = lut[grey[j / 4]];
    else { out[j] = lut[rgb[i]]; out[j + 1] = lut[rgb[i + 1]]; out[j + 2] = lut[rgb[i + 2]]; }
    out[j + 3] = 255;
  }
  pixels = new Uint32Array(out.buffer);
}

// Copy columns x0..x1 of rows y0..y1 into a canvas; each row is one typed-array copy. Smoothing also needs the pixels just outside.
function paint(cv, c, x0, x1, y0, y1) {
  const r = $('soft').value >> 1, X = Math.max(0, x0 - r), Y = Math.max(0, y0 - r), w = Math.max(1, x1 + r - X), h = Math.max(1, y1 + r - Y);
  let out = new Uint32Array(w * h);
  for (let y = Y; y < Y + h; y++) {
    const s = rowStart(y), a = Math.max(0, s + X), e = Math.min(rowStart(y + 1), s + X + w, pixels.length);
    if (a < e) out.set(pixels.subarray(a, e), (y - Y) * w + a - s - X);
  }
  if (r) out = soften(out, w, h, r);
  cv.width = Math.max(1, x1 - x0); cv.height = Math.max(1, y1 - y0);
  c.putImageData(new ImageData(new Uint8ClampedArray(out.buffer), w, h), X - x0, Y - y0);
}
function soften(from, w, h, r) {   // the average of the square around each pixel, first along the rows, then down the columns; empty places do not count
  const src = new Uint8Array(from.buffer), along = new Uint16Array(w * h * 4), out = new Uint32Array(w * h), bytes = new Uint8Array(out.buffer);
  for (let y = 0; y < h; y++) {
    const row = y * w * 4; let R = 0, G = 0, B = 0, N = 0;
    for (let x = -r; x < w; x++) {
      let p = row + (x + r) * 4;
      if (x + r < w && src[p + 3]) { R += src[p]; G += src[p + 1]; B += src[p + 2]; N++; }
      p = row + (x - r - 1) * 4;
      if (x - r > 0 && src[p + 3]) { R -= src[p]; G -= src[p + 1]; B -= src[p + 2]; N--; }
      if (x >= 0) { p = row + x * 4; along[p] = R; along[p + 1] = G; along[p + 2] = B; along[p + 3] = N; }
    }
  }
  const sum = new Uint32Array(w * 4), n = w * 4;
  for (let y = -r; y < h; y++) {
    if (y + r < h) for (let k = 0, p = (y + r) * n; k < n; k++) sum[k] += along[p + k];
    if (y - r > 0) for (let k = 0, p = (y - r - 1) * n; k < n; k++) sum[k] -= along[p + k];
    if (y >= 0) for (let k = 0, p = y * n; k < n; k += 4) if (src[p + k + 3]) { const N = sum[k + 3]; bytes[p + k] = sum[k] / N + .5; bytes[p + k + 1] = sum[k + 1] / N + .5; bytes[p + k + 2] = sum[k + 2] / N + .5; bytes[p + k + 3] = 255; }
  }
  return out;
}

// Only the visible part (plus a margin for scrolling) is ever drawn.
function draw() {
  queued = false;
  if (!pixels || shown !== lab) return;
  const W = Math.ceil(width), H = rows(), vw = stage.clientWidth / zoom, vh = stage.clientHeight / zoom;
  const left = stage.scrollLeft / zoom, top = stage.scrollTop / zoom;
  const x0 = Math.max(0, Math.floor(left - vw / 2)), x1 = Math.min(W, Math.ceil(left + vw * 1.5));
  const y0 = Math.max(0, Math.floor(top - vh / 2)), y1 = Math.min(H, Math.ceil(top + vh * 1.5));
  paint(canvas, ctx, x0, Math.max(x0 + 1, x1), y0, Math.max(y0 + 1, y1));
  Object.assign(canvas.style, {
    left: x0 * zoom + 'px', top: y0 * zoom + 'px', width: canvas.width * zoom + 'px', height: canvas.height * zoom + 'px',
    imageRendering: zoom < 1 ? 'auto' : 'pixelated',
  });
  placeGrip(); placeMark();
}
// The bar sits on the right edge, or at the edge of the view when that is out of sight.
function placeGrip() {
  grip.style.left = Math.min(width * zoom, stage.scrollLeft + stage.clientWidth - GRIP) + 'px';
}
function queue() { if (!queued) { queued = true; requestAnimationFrame(draw); } }

function layout(keepFrame) {
  sheet.style.width = Math.ceil(width) * zoom + GRIP + 'px';
  sheet.style.height = grip.style.height = Math.max(rows() * zoom, stage.clientHeight) + 'px';
  stage.style.overscrollBehavior = rows() * zoom > stage.clientHeight + 1 ? 'contain' : 'contain auto';   // a picture seen whole lets the page scroll
  if (keepFrame !== undefined) stage.scrollTop = keepFrame / width * zoom;
  queue();
}
const topFrame = () => stage.scrollTop / zoom * width;

function setWidth(w, from) {
  if (!Number.isFinite(w)) return;
  const top = topFrame();
  wish = Math.max(1, Math.round(w * 1000) / 1000); width = Math.min(wish, total());   // over 500 rows, a hundredth of a pixel is already five columns
  if (from !== 'box') $('width').value = width;
  if (from !== 'slide') $('slide').value = Math.log(Math.max(width, SLIDE_MIN) / SLIDE_MIN) / Math.log(slideMax() / SLIDE_MIN);
  for (const b of $('tools').querySelectorAll('[data-w]')) b.setAttribute('aria-pressed', +b.dataset.w === width);
  layout(top);
  $('slide').setAttribute('aria-valuetext', `${width} to a row`);
  $('size').textContent = `${Math.ceil(width).toLocaleString()} × ${rows().toLocaleString()} pixels, from ${total().toLocaleString()} ${keep ? `of ${span.n.toLocaleString()} ` : ''}${source.spoken || source.clips ? 'videos' : step1() > 1 ? `heights, one for every ${step1()} frames` : 'frames'}`;
  canvas.setAttribute('aria-label', `${source.title}, ${width} pixels to a row, ${rows().toLocaleString()} rows`);
  if (keep || !single()) lastWidth.set(widthKey(source, bar, keep), width); labLinks();
  if (pinned !== null && rgb) tell(pinned);
  keepAddress();
}
let wish = 100;   // the row length asked for: a short part of a series may have fewer pixels, and the whole returns to it
const widthKey = (s, bar, once) => s.key + (bar ? ',bar' : once ? ',norepeats' : ''), lastWidth = new Map();   // choosing a picture again returns to its row length, until the page is loaded anew
function fitZoom() {   // the whole picture, in whole steps when enlarged; a very long one fits across only
  const across = (stage.clientWidth - GRIP) / Math.ceil(width), whole = Math.min(across, stage.clientHeight / rows());
  const z = whole >= 1 ? whole : whole > across * .4 ? whole : Math.min(1, across);
  const dots = devicePixelRatio || 1;   // whole numbers of the screen's own dots, so that all pixels come out the same size
  zoom = z >= 1 ? Math.min(ZOOMS.at(-1), Math.max(1, Math.floor(z * dots) / dots)) : Math.max(ZOOMS[0], z);
  fitted = true; showZoom();
}
function showZoom() {
  const own = $('zoom').options[1], per = `${Math.round(zoom * 100)}%`;
  $('zoom').options[0].textContent = fitted ? `Fit (${per})` : 'Fit'; own.textContent = per; own.value = 'own';
  $('zoom').value = fitted ? 'fit' : ZOOMS.includes(zoom) ? zoom : 'own';
  $('out').disabled = zoom <= ZOOMS[0]; $('in').disabled = zoom >= ZOOMS.at(-1);
  changed();
}
function zoomTo(z, at) {   // the point at stays where it is on the screen; without one, the middle does
  const b = stage.getBoundingClientRect(), dx = at ? at.clientX - b.left : stage.clientWidth / 2, dy = at ? at.clientY - b.top : stage.clientHeight / 2;
  const x = (stage.scrollLeft + dx) / zoom, y = (stage.scrollTop + dy) / zoom;
  zoom = Math.max(ZOOMS[0], Math.min(ZOOMS.at(-1), z)); fitted = false; showZoom();
  layout(); stage.scrollTo(x * zoom - dx, y * zoom - dy); keepAddress();
}
const zoomStep = (d, at) => zoomTo((d > 0 ? ZOOMS.find(z => z > zoom * 1.01) : ZOOMS.findLast(z => z < zoom * .99)) ?? zoom, at);
function fitAgain() { fitZoom(); layout(); stage.scrollTo(0, 0); keepAddress(); }
const changed = () => { $('plain').hidden = !settings(); $('changed').hidden = !settings().replace(/,(zoom[\d.]+|digitsfirst)/g, ''); };

// Links to the same thing elsewhere: the wall of clips, and the gallery with this picture beside another version of it.
let others = null, listed = null;
function labLinks() {
  const key = bar ? BARKEY[source.key] ?? source.key : source.key;
  const season = source.key.match(/^clips\/(season-\d+[ab]?)$/)?.[1];
  $('wall').hidden = !season; if (season) $('wall').href = `/wiki/clip-wall#${season}&w=${Math.max(1, Math.round(width))}`;
  const page = others?.find(p => p.made.some(m => m.id === key)), n = season?.match(/\d+/)[0], part = season?.match(/[ab]$/)?.[0];
  const from = narrowed() ? [] : season ? others?.filter(p => p.id === `season-${n}` || p === page) ?? [] : page && !source.spoken ? [page] : [];   // a season's other versions are on its own page, or named after it
  const flat = from.flatMap(p => p.made.filter(m => m.kind === 'flat' && m.who !== 'live' && !m.film && (!season || (part ? m.label.startsWith(n + part) : p !== page || new RegExp(`^Season ${n}\\b`).test(m.label)))).map(m => ({ ...m, page: p.id }))), pick = flat.find(m => m.who === 'community') ?? flat[0];
  $('versus').hidden = !pick;
  if (pick) { $('versus').href = '/wiki/composite-gallery#' + encodeURI(`${page.id}~${key}~${keep ? plainWidth : width}|${pick.page}~${pick.id}|side`); $('versus').textContent = pick.who === 'community' ? "Compare with the community's picture" : 'Compare with another version'; $('versus').title = pick.label; }
}

$('column').oninput = () => {
  bar = +($('colnum').value = $('column').value);
  if (pixels) readPixels();
  setWidth(width);   // refreshes the link and the pixel held
};
$('shade').onchange = () => { if (pixels) { readPixels(); if (pinned !== null) tell(pinned); } changed(); keepAddress(); };
let plainWidth = 100;   // the best row length with every frame in place
// ---- The composite beside the video, with the present frame marked. A press on a pixel goes to its frame. Where one picture runs through all videos of a series,
// that picture is shown; for bar charts it is made of the heights of bar 3, as in the composite maker. ----
const JOINT = new Set(['brine', 'brother', 'belt', 'series/brother', 'series/fond', 'series/broad']);
function pictureOf(x) {
  const whole = JOINT.has(listOf(x).key) && joined.find(s => s.key === listOf(x).key), s = whole && whole.parts.includes(x) ? whole : sources.find(s => s.key === `${x.coll}/${x.slug}`), bars = barsOf(x);
  const key = bars ? `columns/${x.coll === 'one-offs' ? x.slug : x.coll}` : s.key, known = KNOWN[key]?.[0] ?? KNOWN[family(s)]?.[0] ?? USED[key] ?? USED[family(s)];
  const n = Math.floor(s.parts.reduce((t, y) => t + y.pixels.frames, 0) / (bars?.step ?? 1)), own = known ?? s.pixels.widths.find(g => g * 40 > n / g), flat = own * own > 20 * n;
  return { s, bars, step: bars?.step ?? 1, n, own, flat, w: own && !flat ? own : Math.max(1, Math.round(Math.sqrt(n))) };
}
const before = (s, x) => { let t = 0; for (const y of s.parts) { if (y === x) break; t += y.pixels.frames; } return t; };
let map = null, mapKey = '';   // the picture drawn: its video or series, row length, rows and size on the page
async function drawMap() {
  const x = current, p = pictureOf(x), key = p.s.key, many = p.s.parts.length; if (mapKey === key) return mapMark();
  const W = Math.ceil(p.w), H = Math.ceil(p.n / p.w), cv = $('mapped');
  mapKey = key; map = null; cv.width = cv.height = 1; $('here').hidden = true; $('mapnote').textContent = 'Loading the composite…';
  $('mapsaid').textContent = `Composite${many > 1 ? ' of the whole series' : ''}: one pixel for ${p.bars ? `the height of one bar at each moment${many > 1 ? ` of its ${many} videos` : ''}` : many > 1 ? `each frame of its ${many} videos` : `each of the ${p.n.toLocaleString()} frames`}, laid in rows like text. ${p.flat ? `The rows are shortened to fit; those of the picture have ${p.own}. ` : p.own ? '' : 'No row length is known; this is a square. '}The yellow square marks the present frame; a press on a pixel goes to its frame.`;
  let rgb;
  try {
    if (p.bars) { const heights = (await load1(p.bars.pixels.src)).subarray(2 * p.n, 3 * p.n); rgb = new Uint8Array(p.n * 3); heights.forEach((h, i) => rgb.fill(Math.round(h * 255 / 38), i * 3, i * 3 + 3)); }
    else if (p.s.pixels.src) rgb = await load1(p.s.pixels.src);
    else { rgb = new Uint8Array(p.n * 3); let at = 0; for (const y of p.s.parts) { rgb.set(await load1(y.pixels.src), at); at += y.pixels.frames * 3; } }
  } catch { if (mapKey === key) { mapKey = ''; $('mapnote').textContent = 'The composite did not load.'; } return; }
  if (mapKey !== key) return;   // another video was chosen meanwhile
  const hist = new Uint32Array(256), out = new ImageData(W, H); let lo = 0, hi = 255;
  for (const b of rgb) hist[b]++;
  for (let n = 0; lo < 255 && (n += hist[lo]) <= rgb.length * .005;) lo++;
  for (let n = 0; hi > 0 && (n += hist[hi]) <= rgb.length * .005;) hi--;
  if (hi - lo < 16 || /^series\/dual/.test(key)) { lo = 0; hi = 255; }   // nearly one color: the spread is only compression. DUAL's colors are places
  for (let y = 0, i = 0; y < H; y++) for (const a = i, end = Math.min(p.n, Math.round((y + 1) * p.w)); i < end; i++) {
    const q = (y * W + i - a) * 4; for (let k = 0; k < 3; k++) out.data[q + k] = (rgb[i * 3 + k] - lo) * 255 / (hi - lo); out.data[q + 3] = 255;
  }
  cv.width = W; cv.height = H; cv.getContext('2d').putImageData(out, 0, 0); cv.setAttribute('aria-label', `Composite of ${p.s.name ?? p.s.title}`);
  $('mapnote').textContent = ''; map = { ...p, W, H, z: 1 }; sizeMap();
}
function sizeMap() {
  const box = $('mapbox'); if (!map || !box.clientWidth) return;
  map.z = Math.min(box.clientWidth / map.W, box.clientHeight / map.H);
  $('mapped').style.cssText = `width:${map.W * map.z}px;height:${map.H * map.z}px;image-rendering:${map.z < 1 ? 'auto' : 'pixelated'}`; mapMark();
}
function mapMark() {
  if (!current || shown === lab) return;
  const p = map && map.s.parts.includes(current) ? map : pictureOf(current), n = frameNow(), at = before(p.s, current) + n;
  $('gomaker').href = $('openmaker').href = `/viewer#composites/${p.s.key}${p.bars || at ? `@${p.bars ? ',bar3' : ''}${at ? `,f${at}` : ''}` : ''}`;
  $('here').hidden = p !== map; if (p !== map) return;
  const i = Math.min(p.n - 1, Math.floor(at / p.step)), y = Math.floor((i + .5) / p.w), cv = $('mapped');
  $('here').style.left = cv.offsetLeft + (i - Math.round(y * p.w) + .5) * p.z + 'px'; $('here').style.top = cv.offsetTop + (y + .5) * p.z + 'px';   // its middle is the frame, so at an edge it stands out over the box
}
function mapFrame(e) {   // the video and frame under the pointer
  if (!map) return;
  const r = $('mapped').getBoundingClientRect(), y = Math.floor((e.clientY - r.top) / map.z), a = Math.round(y * map.w), i = a + Math.floor((e.clientX - r.left) / map.z);
  if (y < 0 || i < a || i >= Math.min(Math.round((y + 1) * map.w), map.n)) return;
  let n = i * map.step; for (const x of map.s.parts) { if (n < x.pixels.frames) return { x, n }; n -= x.pixels.frames; }
}
$('mapbox').onclick = e => {
  const to = mapFrame(e), on = !v.paused; if (!to) return;
  if (to.x === current) { showFrame(to.n); if (on) v.play().catch(() => {}); return; }
  clearTimeout(keepAddress.timer); history.replaceState(null, '', address()); history.pushState(null, '', `#${to.x.coll}/${to.x.slug}@f${to.n}`); select(to.x, false, to.n);
};
$('mapbox').onpointermove = e => { const to = mapFrame(e); $('mapbox').title = to ? `${map.s.parts.length > 1 ? `${to.x.title}, frame` : 'Frame'} ${to.n.toLocaleString()}, ${clock(to.n / rate(to.x))}` : ''; };
new ResizeObserver(sizeMap).observe($('mapbox'));
// The composite maker opens at the row length of the picture, whatever was set there before.
$('openmaker').onclick = () => { const p = pictureOf(current); mapMark(); clearTimeout(keepAddress.timer); history.replaceState(null, '', address()); lastWidth.delete(widthKey(p.s, !!p.bars)); };
function hint() {   // the row lengths worth trying
  const s = source, key = bar ? `columns/${barsIn(s) === BARS.rate ? 'rate' : s.parts[0].coll}` : s.key, known = KNOWN[key] ?? (bar ? undefined : KNOWN[family(s)]), used = USED[key] ?? USED[family(s)], all = Math.floor(span.n / step1()), square = Math.round(Math.sqrt(all)), best = known?.[0] ?? used;
  const guess = (bar ? [] : s.pixels.widths).filter(g => g < all && (!best || Math.abs(g / best - 1) > .01)).map(g => { const k = best ? Math.round(g / best) : 0; return k > 1 && Math.abs(g / best - k) < .01 ? +(k * best).toFixed(3) : g; }).slice(0, best ? 2 : 3), say = textContent => el('span', { className: 'dim', textContent });
  const button = g => { const b = el('button', { textContent: g, title: `Lay out with ${g} pixels to a row`, onclick: () => { setWidth(g); fitAgain(); } }); b.dataset.w = g; return b; };
  if (keep) {   // rows are shorter by the share left out
    const size = ONCE[s.key] ?? ONCE[family(s)]; plainWidth = best ?? guess.find(g => g * 40 > all / g) ?? square; bestWidth = size ?? Math.round(plainWidth * keep.length / all * 100) / 100;
    $('hints').replaceChildren(say(size ? 'Without repeats:' : best || guess.length ? 'In proportion, without repeats:' : 'No row length is known. Nearly square:'), button(size || best || guess.length ? bestWidth : bestWidth = Math.round(Math.sqrt(keep.length))),
      ...size ? [el('a', { className: 'dim', href: '/wiki/true-sizes', textContent: known ? `Size before it was saved as video: ${known[1]}` : 'True sizes' })] : []);
    return;
  }
  bestWidth = best ?? guess.find(g => g * 40 > all / g) ?? square;   // a length that gives a thread many times taller than wide is offered, not opened
  $('hints').replaceChildren(...best ? [say(known ? 'Known row length:' : 'Used on its page:'), button(best)] : [],
    ...known ? [el('a', { className: 'dim', href: '/wiki/true-sizes', textContent: `Size before it was saved as video: ${known[1]}`, title: 'Width and height in pixels. Where frames were lost or repeated, the row length in the video differs from this width' })] : [],
    ...guess.length ? [say(best ? 'Rows also line up at:' : s.sure === 'guess' ? 'Picked by eye, not confirmed:' : s.sure === 'weak' ? 'Possible:' : s.sure === 'stated' ? 'Likely:' : 'Rows line up at:'), ...guess.map(button), ...best && guess.some(g => g > 1.5 * best) ? [say('(with two or more rows of the picture on each line)')] : []] : [],
    ...best || guess.some(g => g * 40 > all / g) ? [] : [say(guess.length ? 'Nearly square:' : 'No row length is known. Nearly square:'), button(square)],
    ...!bar && barsIn(s) ? [say('The known picture is in the heights of the bars')] : []);
}
// Calculates the row length of what is shown: the frames left after the settings "Leave out at the start" and "repeated frames", in the colours chosen.
let job = 0;
const WORDS = { clear: 'Clear:', rough: 'Clear, last digits uncertain:', weak: 'Weak:' };
function forget() { job++; $('calc').disabled = $('straighten').disabled = false; $('found').replaceChildren(); }   // the colours have changed
async function calculate(near) {
  if (!rgb) return;
  const mine = ++job, say = (textContent, title = '') => el('span', { className: 'dim', textContent, title }), from = Math.max(0, skip);
  $('calc').disabled = $('straighten').disabled = true; $('found').replaceChildren(say('Calculating…'));
  const lengths = []; let before = 0;   // the videos joined in this list, without their repeats
  if (!bar) for (const x of chosen()) {
    const start = before; before += x.pixels.frames;
    const a = Math.max(from, start && keep ? pixelOf(span.from + start - 1) + 1 : start), b = keep ? pixelOf(span.from + before - 1) + 1 : before;
    if (b > a) lengths.push(b - a);
  }
  let list = rgb.subarray(from * 3);
  const which = $('channelbox').hidden ? -2 : ['grey', 'red', 'green', 'blue'].indexOf($('channel').value) - 1;
  if (which >= -1) { const one = new Uint8Array(list.length); for (let i = 0; i < one.length; i += 3) one.fill(which < 0 ? list[i] * .299 + list[i + 1] * .587 + list[i + 2] * .114 + .5 : list[i + which], i, i + 3); list = one; }
  const work = finder.run(list, lengths, near); let step, until = performance.now() + 12;
  while (!(step = work.next()).done) if (performance.now() > until) {   // the page has its turn between two pieces
    await new Promise(r => setTimeout(r)); until = performance.now() + 12;
    if (mine !== job) return;
  }
  if (mine !== job) return;
  $('calc').disabled = $('straighten').disabled = false;
  const { width: w, word, score, control, halves, found, slip, LIMIT } = step.value, round = x => Math.round(x * 1000) / 1000;
  if (word === 'none') return $('found').replaceChildren(say(near ? `No row length found within one pixel of ${near}.` : 'No row length found.', w ? `The best, ${round(w)}, scores ${score.toFixed(1)}. Scrambled copies of the list reach ${control.toFixed(1)}, and less than ${LIMIT} counts as none.` : 'Too few pixels, or all alike'));
  const pick = (g, points) => { const b = el('button', { textContent: g, title: `Lay out with ${g} pixels to a row. Score ${points.toFixed(1)}; scrambled copies of the list reach ${control.toFixed(1)}`, onclick: () => { setWidth(g); if (fitted) fitAgain(); } }); b.dataset.w = g; b.setAttribute('aria-pressed', g === width); return b; };
  const small = Array.from({ length: 12 }, (_, i) => i + 1), simple = g => small.some(p => small.some(q => Math.abs(g - w * p / q) < (p === q ? .7 : 1.2 * Math.max(1, p / q))));   // two rows, half a row and the like: they line up wherever the row does
  const others = found.filter(([g, points]) => points >= Math.max(LIMIT, score / 4) && !simple(g)).slice(0, 3);
  $('found').replaceChildren(say(WORDS[word], halves.every(Boolean) ? `The first half alone gives ${round(halves[0][0])}, the second ${round(halves[1][0])}` : 'The list is too short to judge its halves'), pick(round(w), score),
    ...others.length ? [say('Next best:'), ...others.map(([g, points]) => pick(round(g), points))] : [],
    ...slip && slip.score >= LIMIT && Math.abs(slip.late) >= .5 && Math.abs(slip.late) <= 5 ? [say(`Each video begins about ${Math.abs(slip.late).toFixed(1)} frames ${slip.late > 0 ? 'late' : 'early'}`, `Inside single videos a row takes ${slip.row.toFixed(2)} frames`)] : []);
}
$('calc').onclick = () => calculate();
$('straighten').onclick = () => calculate(width);
function sayOnce() {
  $('oncenote').hidden = !single() || !pixels && !rgb;
  if ($('oncenote').hidden) return;
  const all = span.n, num = n => n.toLocaleString();
  $('oncenote').textContent = keep ? `${num(all - keep.length)} of ${num(all)} frames are left out. In every 30 frames, ${beat.f} ${beat.f === 1 ? 'is' : 'are'} new and ${30 - beat.f}, at regular places, ${beat.f === 29 ? 'repeats' : 'repeat'} the one before. ${beat.wrong ? `Of the frames left out, ${num(beat.wrong)} ${beat.wrong === 1 ? 'does' : 'do'} change color` : 'None of the frames left out changes color'}; by chance about ${num(beat.luck)} would.`
    : 'No regular rhythm of repeated frames was found here, so none is left out.';
}
$('once').onchange = () => {
  changed(); if (!rgb) return keepAddress();
  const atBest = width === bestWidth, there = pinned === null ? null : frameOf(pinned), share = keep ? span.n / keep.length : 1;
  readPixels(); hint();
  pinned = there === null ? null : pixelOf(there); $('slide').max = 1;
  setSkip(skip); setWidth(atBest ? bestWidth : width * share * (keep ? keep.length / span.n : 1)); if (fitted) fitAgain(); else layout();
  if (pinned !== null) tell(pinned);
};
function load1(src) {   // a file of colours, kept while there is room
  const had = cache.get(src); if (had) { cache.delete(src); cache.set(src, had); return had; }
  const got = fetch(src).then(async r => { if (!r.ok) throw new Error(r.status); const b = new Uint8Array(await r.arrayBuffer()); got.size = b.length; let sum = 0; for (const [k, x] of [...cache].reverse()) if ((sum += x.size ?? 0) > (small.matches ? 2e7 : 6e7) && k !== src) cache.delete(k); return b; });
  got.catch(() => cache.delete(src)); cache.set(src, got); return got;
}
async function bytesOf(s) {   // the bytes of the part that is drawn; for bar charts, the whole table of heights
  if (bar) return load1(barsIn(s).pixels.src);
  if (s.pixels.src) { const all = await load1(s.pixels.src), of = s.spoken ? 1 : 3; return span.n === s.pixels.frames ? all : all.subarray(span.from * of, (span.from + span.n) * of); }
  const out = new Uint8Array(span.n * 3), jobs = []; let at = 0;
  for (const x of chosen()) { jobs.push([x, at]); at += x.pixels.frames * 3; }
  await Promise.all([1, 2, 3, 4].map(async () => { for (let j; j = jobs.shift();) out.set(await load1(j[0].pixels.src), j[1]); }));
  return out;
}
async function openLab(s, { w, column = 0, first, last, frame, keepDock } = {}) {   // with a frame, counted through the whole picture, shows it beside the composite
  const mine = ++opening, bars = barsIn(s); bar = bars ? Math.max(0, Math.min(50, column)) : 0; if (!keepDock) dockAsked = frame >= 0;
  source = s; keep = beat = null; setSpan(s, first, last);
  $('givesbox').hidden = $('giveshelp').hidden = !bars; $('gives').value = bar ? 'bar' : 'colour'; if (bar) $('column').value = $('colnum').value = bar;
  $('colbox').hidden = $('colnote').hidden = !bar;
  $('shadebox').hidden = !s.spoken;
  $('framenote').hidden = !!s.spoken || !!s.clips; $('channelbox').hidden = !!s.spoken || !!bar;
  $('intro').textContent = s.clips ? 'Each pixel is the color of one video, in the order they were posted, laid in rows like text. At the right row length the rows line up and a picture appears. Missing videos bend it.'
    : s.spoken ? 'Each pixel is one video, and its brightness is the character spoken in it. Dark red means that no single character is known. The pixels are laid in rows like text.'
    : bar ? 'These videos show bar charts. Each pixel is the height of one bar at one moment, laid in rows like text. At the right row length the rows line up and a picture appears.'
    : 'Each pixel is one frame of the video, in its average color, laid in rows like text. At the right row length the rows line up and a picture appears. At others it slants or falls apart.';
  pinned = null; idle();
  shown = lab; render(); pictureList.say(); aboutLab();
  $('to3d').hidden = !!s.spoken; $('to3d').href = `/3d#${WHOLE3D[s.key] ?? (s.parts.length > 1 ? s.key.replace('series/', 'all/') : s.key)}`;
  $('slide').max = 1;
  keep = beat = null; sayOnce(); $('oncebox').hidden = $('oncehelp').hidden = !s.parts.length || !!bar;
  hint();
  raw = rgb = pixels = null; canvas.width = 1; forget();
  $('tone').disabled = s.key === 'series/dual' || /^series\/dual-/.test(s.key);   // DUAL's colours are places: stretching them changes its shape
  $('tonenote').hidden = !$('tone').disabled;
  const own = !fitted;   // a zoom from the address
  const from = skip; setSkip(skip); setWidth(w || lastWidth.get(widthKey(s, bar)) || bestWidth); if (own) showZoom(); else fitZoom(); stage.scrollTo(0, 0); layout();
  const there = frame >= 0 && partOf(frame);
  if (there) select(there.x, false, there.n);
  else if (s.parts.length && partAt() < 0) select(chosen()[0], false);   // the small player holds a video of the composite on show, never another
  siteLinks();
  placeMark(); if (partAt() >= 0) showMark();
  try {
    loading(`Loading ${total().toLocaleString()} ${s.spoken || s.clips ? 'videos' : bar ? 'heights' : 'frames'}…`);
    const got = await bytesOf(s); if (mine !== opening) return;   // another picture was chosen meanwhile
    raw = got;
  } catch {
    if (mine === opening) loading('The colors of the frames did not load. ', el('button', { textContent: 'Try again', onclick: () => again({ w: width }) }));
    return;
  }
  loading(); readPixels();
  if (keep) { hint(); setSkip(from); setWidth(w || lastWidth.get(widthKey(s, 0, true)) || bestWidth); if (!own) fitZoom(); layout(); placeMark(); if (partAt() >= 0) showMark(); }
  others ??= await (listed ??= fetch('/wiki/gallery.json').then(r => r.ok ? r.json() : []).catch(() => []));
  labLinks();
}
// The same picture with one setting changed.
const again = change => openLab(source, { ...opening ? { w: wish, column: bar, first: numberAt(source, span.a), last: numberAt(source, span.b), keepDock: true } : {}, ...change });
$('gives').onchange = () => { const to = $('gives').value === 'bar' ? +$('column').value : 0; setSkip(0); again({ w: undefined, column: to }); };
$('first').onchange = $('last').onchange = () => { const a = $('first').valueAsNumber, b = $('last').valueAsNumber; again({ first: a, last: b }); };
for (const id of ['first', 'last']) $(id).onfocus = () => $(id).select();
$('whole').onclick = () => { again({ first: undefined, last: undefined }); stage.focus({ preventScroll: true }); };
$('undock').onclick = () => { dockAsked = false; place(); placeMark(); $('stage').focus({ preventScroll: true }); };
function loading(...what) { $('load').hidden = !what.length; $('load').replaceChildren(...what); }

$('what').onclick = () => $('what').setAttribute('aria-expanded', $('about').classList.toggle('open'));
$('width').oninput = () => setWidth($('width').valueAsNumber, 'box');
$('width').onchange = () => { $('width').value = width; };
// A button held down repeats.
for (const b of $('widths').querySelectorAll('button')) {
  let timer, ran = false;
  const by = () => setWidth(width + +b.dataset.by), stop = () => clearTimeout(timer), again = () => { ran = true; by(); timer = setTimeout(again, 70); };
  b.onpointerdown = e => { if (e.button) return; ran = false; stop(); timer = setTimeout(again, 450); };
  b.onpointerup = b.onpointerleave = b.onpointercancel = stop;
  b.oncontextmenu = e => { if (ran) e.preventDefault(); };
  b.onclick = () => { if (!ran) by(); ran = false; };
}
$('slide').oninput = () => setWidth(Math.round(SLIDE_MIN * (slideMax() / SLIDE_MIN) ** $('slide').value), 'slide');
$('zoom').onchange = () => { if ($('zoom').value === 'fit') fitAgain(); else if (+$('zoom').value) zoomTo(+$('zoom').value); };
$('out').onclick = () => zoomStep(-1);
$('in').onclick = () => zoomStep(1);
const relook = e => { if (e.target === $('channel')) forget(); if (rgb) { colour(); queue(); } changed(); keepAddress(); };
$('channel').onchange = $('tone').onchange = $('negative').onchange = relook;
$('soft').onchange = () => { queue(); changed(); keepAddress(); };
function setSkip(n) { skip = Math.max(-Math.ceil(total()), Math.min(total() - 1, Math.trunc(n) || 0)); $('start').value = skip; $('start').min = -total(); $('start').max = total() - 1; }
$('start').onchange = () => { forget(); setSkip($('start').valueAsNumber); setWidth(width); changed(); };
$('plain').onclick = () => { forget(); useSettings(''); if (rgb) { readPixels(); hint(); } setSkip(0); if (pinned !== null) { pinned = null; idle(); } setWidth(bestWidth); fitAgain(); $('zoom').focus(); };
stage.addEventListener('scroll', () => { placeGrip(); queue(); }, { passive: true });
let windowWidth = innerWidth;
const watchStage = new ResizeObserver(() => {   // a picture that was made to fit is fitted again when the window changes, not when the player appears beside it
  if (shown !== lab) return;
  if (fitted && innerWidth !== windowWidth) fitZoom();
  windowWidth = innerWidth; layout();
});
watchStage.observe(stage);

// Moving with a mouse; a finger scrolls by itself. Zoom with two fingers, or with the wheel and Ctrl, which is also what a trackpad pinch sends.
let pan = null, panned = false, pinch = null, touched = null;
canvas.onpointerdown = e => { panned = false; touched = { x: e.clientX, y: e.clientY }; if (e.pointerType === 'mouse' && e.button === 0) pan = { x: e.clientX, y: e.clientY, left: stage.scrollLeft, top: stage.scrollTop }; };
canvas.addEventListener('pointermove', e => {
  if (!pan) return;
  if (!panned && Math.hypot(e.clientX - pan.x, e.clientY - pan.y) < 5) return;
  if (!panned) { panned = true; canvas.setPointerCapture(e.pointerId); stage.classList.add('panning'); }
  stage.scrollTo(pan.left - e.clientX + pan.x, pan.top - e.clientY + pan.y);
});
const endPan = () => { pan = null; stage.classList.remove('panning'); };
canvas.addEventListener('pointerup', endPan); canvas.addEventListener('pointercancel', endPan);
canvas.addEventListener('pointerleave', () => { if (!panned) pan = null; });
stage.addEventListener('wheel', e => { if (!e.ctrlKey) return; e.preventDefault(); zoomTo(zoom * Math.exp(-Math.max(-50, Math.min(50, e.deltaY)) * .01), e); }, { passive: false });
const spread = t => ({ far: Math.hypot(t[0].clientX - t[1].clientX, t[0].clientY - t[1].clientY) || 1, clientX: (t[0].clientX + t[1].clientX) / 2, clientY: (t[0].clientY + t[1].clientY) / 2 });
stage.addEventListener('touchstart', e => { if (e.touches.length === 2) { e.preventDefault(); panned = true; pinch = { far: spread(e.touches).far, zoom }; } }, { passive: false });
stage.addEventListener('touchmove', e => { if (!pinch || e.touches.length !== 2) return; e.preventDefault(); const s = spread(e.touches); zoomTo(pinch.zoom * s.far / pinch.far, s); }, { passive: false });
stage.addEventListener('touchend', () => { pinch = null; });
for (const kind of ['gesturestart', 'gesturechange']) stage.addEventListener(kind, e => {   // a trackpad pinch in Safari
  e.preventDefault(); if (e.touches || pinch || 'ontouchstart' in window) return;
  if (kind === 'gesturestart') stage.from = zoom; else zoomTo(stage.from * e.scale, e);
});

let drag = null;
grip.onpointerdown = e => {
  e.preventDefault();
  grip.setPointerCapture(e.pointerId); grip.classList.add('on');
  drag = { x: e.clientX, w: width };
};
grip.onpointermove = e => {
  if (!drag) return;
  // Accumulate from the last event so pressing Shift mid-drag doesn't jump.
  drag.w += (e.clientX - drag.x) / zoom * (e.shiftKey ? .1 : 1); drag.x = e.clientX;
  setWidth(e.shiftKey ? Math.round(drag.w * 10) / 10 : Math.round(drag.w));
};
grip.onpointerup = grip.onpointercancel = () => { drag = null; grip.classList.remove('on'); };

function labKey(e) {
  if (e.key === '+' || e.key === '=') return zoomStep(1);
  if (e.key === '-') return zoomStep(-1);
  if (e.key === '0') return fitAgain();
  if (e.target === $('column') || !['ArrowLeft', 'ArrowRight'].includes(e.key)) return;
  e.preventDefault();
  setWidth(width + (e.key === 'ArrowLeft' ? -1 : 1) * (e.shiftKey ? .1 : 1));
}

// Which video a frame of the whole picture belongs to, and where a video starts in it.
function partOf(i) {
  for (const x of source.parts) { if (i < x.pixels.frames) return { x, n: i }; i -= x.pixels.frames; }
}
function partAt() {   // -1: the video in the player is not in this picture
  let sum = 0;
  for (const [i, x] of source.parts.entries()) { if (x === current) return source.parts.length > 1 && (i < span.a || i > span.b) ? -1 : sum; sum += x.pixels.frames; }
  return -1;
}
// The pixel of the frame in the player. A column picture has one pixel for every step frames.
let markBox = null;
function placeMark() {
  const start = shown === lab && !$('dock').hidden ? partAt() : -1, i = start < 0 ? -1 : pixelOf(start + frameNow());
  $('mark').hidden = i < Math.max(0, skip) || i >= total();
  if ($('mark').hidden) { markBox = null; return; }
  const { y } = placeOf(i);
  const inView = b => b && b.top >= stage.scrollTop && b.top < stage.scrollTop + stage.clientHeight, size = Math.max(zoom, 6);
  const was = inView(markBox), box = { left: (i - rowStart(y) + .5) * zoom - size / 2, top: (y + .5) * zoom - size / 2 };
  Object.assign($('mark').style, { left: box.left + 'px', top: box.top + 'px', width: size + 'px', height: size + 'px' });
  const moved = !markBox || markBox.top !== box.top;
  markBox = box;
  if (moved && was && !v.paused && !inView(box)) showMark();   // follow the video down the picture, unless the reader has scrolled away
}
function showMark() {
  if (markBox) stage.scrollTo(Math.max(0, markBox.left - stage.clientWidth / 2), Math.max(0, markBox.top - stage.clientHeight / 2));
}
function pixelAt(e) {   // the pixel under the pointer, or undefined in the unused end of a row
  const box = sheet.getBoundingClientRect(), y = Math.floor((e.clientY - box.top) / zoom), x = Math.floor((e.clientX - box.left) / zoom), i = rowStart(y) + x;
  if (x >= 0 && y >= 0 && i >= 0 && i < Math.min(rowStart(y + 1), total())) return i;
}
const idle = () => $('read').replaceChildren(el('span', { className: 'dim', textContent: small.matches ? 'Press a pixel to read it.' : 'Point at the picture to read a pixel, or press a pixel to hold it.' }));
function tell(i) {   // what pixel i is. The one held also gets links.
  const held = i === pinned, dab = el('i'), says = (colour, text, ...links) => { dab.style.background = colour; $('read').replaceChildren(dab, el('span', { textContent: text }), ...links); };
  if (i < skip) return idle();
  const { x, y } = placeOf(i), at = `Across ${x.toLocaleString()}, down ${y.toLocaleString()}: `, c = [...rgb.subarray(i * 3, i * 3 + 3)], ink = `rgb(${c})`;
  if (source.spoken) {
    const s = CHARS[raw[i]];
    return says(ink, `${at}${fromZero(source) ? `${source.title} ${span.a + i}` : `${source.title}, video ${(span.a + i + 1).toLocaleString()}`}, ${s ? `spoken character ${s}` : 'no single character'}`);
  }
  const colours = `Red ${c[0]}, green ${c[1]}, blue ${c[2]}`;
  if (source.clips) {
    says(ink, `${at}${source.title}, video ${(span.a + i + 1).toLocaleString()} of ${source.pixels.frames.toLocaleString()}. ${colours}`);
    if (held) clipLink(i);
    return;
  }
  const n = frameOf(i), p = partOf(n);
  if (p) says(ink, `${at}${p.x.title}, frame ${p.n.toLocaleString()}, at ${p.x.rate?.[kind(p.x)] ? '' : 'about '}${exact(p.n / rate(p.x))}${source.parts.length > 1 ? `. Frame ${n.toLocaleString()} of the whole` : ''}. ${bar ? `Bar height ${Math.round(c[0] * 38 / 255)} of 38` : colours}`,
    ...held ? [el('a', { href: `#${p.x.coll}/${p.x.slug}@f${p.n}`, textContent: 'Open this frame in the player', onclick: () => { clearTimeout(keepAddress.timer); history.replaceState(null, '', address()); } })] : []);
}
const seasonLists = new Map();   // the videos of a season, in the order of its pixels
async function clipLink(i) {
  const n = source.key.match(/^clips\/season-(\d+)$/)?.[1], s = source;
  if (!n) return;
  if (!seasonLists.has(n)) seasonLists.set(n, fetch(`/wiki/series/original-series-${n}.json`).then(r => r.ok ? r.json() : null).catch(() => null));
  const d = await seasonLists.get(n);
  if (d && d.n.length === s.pixels.frames && source === s && pinned === i) $('read').append(el('a', { href: `${d.base}${span.a + i}${d.end}`, textContent: `Open video ${d.n[span.a + i]}` }));
}
canvas.addEventListener('pointermove', e => { if (e.pointerType !== 'mouse' || drag || pan || !pixels) return; const i = pixelAt(e); if (i !== undefined) tell(i); });
stage.onpointerleave = () => { if (pixels && pinned !== null) tell(pinned); };
// A finger is read when it is lifted: after a drag of the bar some browsers send no click.
let tapped = false;   // the line above the picture may grow and move the picture, and the click that the browser sends after a tap would then meet something else
canvas.addEventListener('pointerup', e => { if (e.pointerType === 'touch' && Math.hypot(e.clientX - touched.x, e.clientY - touched.y) < 8) { press(e); tapped = true; } });
canvas.addEventListener('touchend', e => { if (tapped && e.cancelable) e.preventDefault(); tapped = false; }, { passive: false });
canvas.onclick = e => { if (e.pointerType !== 'touch') press(e); };
function press(e) {
  if (panned || !pixels) return;
  const i = pixelAt(e), p = i !== undefined && partOf(frameOf(i));
  if (i !== undefined) { pinned = i; tell(i); }
  if (p) { dockAsked = true; select(p.x, false, p.n); place(); placeMark(); if (v.preload !== 'auto') v.preload = 'auto'; }
}

$('save').onclick = () => {
  if (!pixels) return;
  const W = Math.ceil(width), H = rows(), say = text => { $('size').textContent = text; };
  if (Math.max(W, H) > 16384) return say(`Not saved: ${W.toLocaleString()} × ${H.toLocaleString()} is too long. Browsers stop at 16,384 pixels.`);
  const cv = el('canvas');
  paint(cv, cv.getContext('2d'), 0, W, 0, H);
  const name = `${fileName(source.key)}${narrowed() ? `-videos${numberAt(source, span.a)}-${numberAt(source, span.b)}` : source.parts.length > 1 ? '-all' : ''}${bar ? `-bar${bar}` : ''}-w${width}${settings().replace(/,zoom[\d.]+/, '').replace(keep ? '' : ',norepeats', '').replaceAll(',', '-')}.png`;   // now: another picture may be chosen before this one is ready
  cv.toBlob(b => {
    if (!b) return say('Not saved: the browser could not make the picture.');
    const href = URL.createObjectURL(b);
    el('a', { href, download: name }).click();
    setTimeout(() => URL.revokeObjectURL(href), 1000);
  });
};

// ---- Links: #brine/3, #brine/3@f120 (a frame), #brine/3@95 (seconds), #brine/3@f120,close,point12.30,contrast16 (enlarged),
// #composites/brine@540.7,start2,invert,red,strong,smooth3,zoom2,bar3,videos2-5,f1234 (row length, settings, the column of a bar chart, the first and last video drawn, and a frame counted through the whole series);
// #composites/columns/brother@100,c3 is the older form of brother@100,bar3; a bare #12 still means BROTHER 12 ----
function go(play) {
  let h = location.hash.slice(1);
  try { h = decodeURIComponent(h); } catch {}   // a stray % sign
  if (h.startsWith('composites')) {
    const [key, w] = h.slice(11).split('@');
    useSettings(w ?? '');
    const old = Object.keys(BARKEY).find(k => BARKEY[k] === key), s = sources.find(s => s.key === (old ?? key)), num = (name, text = w) => +(text?.match(new RegExp(`(?:^|,)${name}(\\d+)`))?.[1] ?? NaN), part = w?.match(/(?:^|,)videos(\d+)-(\d+)/);
    if (key && !s) { again({}); $('read').replaceChildren(el('span', { textContent: `No composite is called ${key}. ${source.title} is shown instead.` })); return true; }
    if (!key) { again({}); return true; }
    if (settings(true).replace(',digitsfirst', '')) $('more').open = true;
    openLab(s, { w: parseFloat(w) || undefined, column: old ? num('c') || 3 : num('bar') || 0, first: part ? +part[1] : undefined, last: part ? +part[2] : undefined, frame: num('f') });
    return true;
  }
  const [k, at] = h.split('@'), key = /^\d+$/.test(k) ? `brother/${k}` : k, x = videos.find(x => `${x.coll}/${x.slug}` === key);
  const list = lists.find(l => l.key === k) ?? (k === 'series' ? lists.find(l => l.key.startsWith('series/')) : undefined);   // #brine or #series/moth opens the first video of a list, or stays on one that belongs to it
  if (list) { const x = current && listOf(current) === list ? current : list === singles ? firstShown : list.videos[0]; shown = list; if (x === current) { render(); siteLinks(); } else select(x, false); return true; }
  if (!x) return false;
  const word = name => at?.match(new RegExp(`(?:^|,)${name}(\\d+)(?:\\.(\\d+))?(?:,|$)`)), frame = word('f'), point = word('point');
  shown = listOf(x); if (x === current) { render(); siteLinks(); } select(x, play, frame ? +frame[1] : undefined);
  if (at && !(+at > 0)) {
    held = point ? { x: +point[1], y: +(point[2] ?? 0) } : null;
    $('contrast').value = Math.log2(Math.max(1, word('contrast')?.[1] ?? 1));
    lookCloser(/(^|,)close(,|$)/.test(at));
  }
  if (+at > 0) { if (v.readyState) v.currentTime = +at; else resumeAt = +at; }   // #one-offs/harvest@3600 starts an hour in
  return true;
}
addEventListener('hashchange', () => go(!/[@,]f\d/.test(location.hash)));   // a frame asked for is shown, not played

v.volume = store.get('volume', .6);
v.addEventListener('volumechange', () => store.set('volume', v.volume));
{
  const asked = location.hash.length > 1;
  if (!go(false) || shown === lab) {   // still load a first video, so the player is never empty
    if (!current) select(firstShown, false);
    if (asked && shown !== lab) $('note').hidden = false, $('note').prepend(`The address opened names no video in the player; ${firstShown.title} is shown instead. `);
  }
}
}
