#!/usr/bin/env node
// Uses the player as a reader would, in headless Chrome at desktop and phone size, and checks it against the saved composites.
//   node analysis/frame-tools/test.mjs PICTURE_FOLDER     SITE=http://127.0.0.1:8793 by default
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const out = process.argv[2], base = process.env.SITE ?? 'http://127.0.0.1:8793', root = path.resolve(import.meta.dirname, '../..');
fs.mkdirSync(out, { recursive: true });
const manifest = JSON.parse(fs.readFileSync(root + '/viewer/web/manifest.json')), sleep = ms => new Promise(r => setTimeout(r, ms));
const saved = key => fs.readFileSync(`${root}/viewer/composites/${key}.rgb`), rgbAt = (key, n) => [...saved(key).subarray(n * 3, n * 3 + 3)];
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'frames-')), port = 9950 + process.pid % 40;
const chrome = spawn('google-chrome-stable', ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--mute-audio', '--no-first-run', '--autoplay-policy=no-user-gesture-required', 'about:blank'], { stdio: 'ignore' });
let bad = 0, view = '';
const check = (ok, what, more = '') => { if (!ok) bad++; console.log(ok ? 'ok  ' : 'BAD ', view, what, more); };
try {
  let tab;
  for (let i = 0; i < 100 && !tab; i++) { await sleep(200); try { tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page'); } catch {} }
  const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const waiting = new Map(), errors = [];
  ws.onmessage = ({ data }) => { const m = JSON.parse(data); if (m.id) { waiting.get(m.id)(m.result ?? m.error); waiting.delete(m.id); }
    else if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description);
    else if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error') errors.push(m.params.entry.text + ' ' + m.params.entry.url); };
  const cmd = (method, params = {}) => new Promise(r => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
  const run = async e => { const r = await cmd('Runtime.evaluate', { expression: e, returnByValue: true, awaitPromise: true, userGesture: true }); if (r.exceptionDetails) throw new Error(e + ': ' + r.exceptionDetails.exception?.description); return r.result?.value; };
  for (const d of ['Page', 'Runtime', 'Log']) await cmd(d + '.enable');
  const until = async (e, ms = 15000) => { for (const t = Date.now(); Date.now() - t < ms;) { if (await run(e)) return true; await sleep(60); } return false; };
  const V = `document.getElementById('v')`, text = i => run(`document.getElementById('${i}').textContent`), frame = () => run(`+document.getElementById('frame').value`);
  const settled = () => until(`${V}.readyState>=2 && !${V}.seeking`).then(() => sleep(250));
  const open = async a => { await cmd('Page.navigate', { url: 'about:blank' }); await sleep(50); await cmd('Page.navigate', { url: base + a }); await until(`document.readyState==='complete' && location.protocol!=='about:'`); await settled(); };
  const where = async s => run(`(()=>{const e=document.querySelector(${JSON.stringify(s)});e.scrollIntoView({block:'nearest'});const b=e.getBoundingClientRect();return [b.x+b.width/2,b.y+b.height/2,b.width,b.height,document.elementFromPoint(b.x+b.width/2,b.y+b.height/2)===e]})()`);
  let phone;
  const pressAt = async (x, y) => { if (phone) { await cmd('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] }); await cmd('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); }
    else { await cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y }); for (const type of ['mousePressed', 'mouseReleased']) await cmd('Input.dispatchMouseEvent', { type, x, y, button: 'left', clickCount: 1 }); } await sleep(150); };
  const press = async s => { const [x, y, , , top] = await where(s); if (!top) check(false, `${s} is covered`); await pressAt(x, y); };
  const key = async k => { for (const type of ['keyDown', 'keyUp']) await cmd('Input.dispatchKeyEvent', { type, key: k, text: type === 'keyDown' ? k : undefined }); await sleep(120); };
  const shot = async name => fs.writeFileSync(path.join(out, `${name}-${view}.png`), Buffer.from((await cmd('Page.captureScreenshot')).data, 'base64'));
  const average = async () => (await text('main')).match(/Average: (\d+), (\d+), (\d+)/).slice(1).map(Number), near = (a, b, by = 2) => a.every((x, i) => Math.abs(x - b[i]) <= by);

  for (const [name, width, height, mobile] of [['desktop', 1280, 900, false], ['phone', 390, 844, true]]) {
    view = name; phone = mobile;
    await cmd('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: mobile ? 2 : 1, mobile });
    await cmd('Emulation.setTouchEmulationEnabled', { enabled: mobile });
    await open('/'); await shot('start');
    check(await run(`location.hash`) === '#brother/0', 'plain start address');
    check(await run(`${V}.preload`) === 'metadata', 'first load fetches only the start');
    const small = await run(`[...document.querySelectorAll('button,select,.keys a,#frame,#tabs a')].filter(e=>e.offsetParent).map(e=>[e.id||e.textContent,e.getBoundingClientRect()]).filter(([,b])=>b.height<40||b.width<40).map(([n,b])=>n+' '+b.width+'x'+b.height)`);
    check(!small.length, 'touch targets', small.join());
    // stepping, by button and key
    await press('#on'); await press('#on'); await press('#on'); await press('#back'); await settled(); check(await frame() === 2, 'buttons: 3 on, 1 back', await frame());
    await key('.'); await key('.'); await key(','); await settled(); check(await frame() === 3, 'keys');
    await key('k'); await sleep(900); check(!(await run(`${V}.paused`)) && await frame() > 5, 'K plays', await frame()); await key('k'); await sleep(400); check(await run(`${V}.paused`), 'K pauses');
    const at = await frame(); check(await run('location.hash') === `#brother/0@f${at}`, 'address after the pause', await run('location.hash'));
    await press('#on'); await settled(); check(await frame() === at + 1, 'one on from a pause in play');
    // jump by typing
    await run(`document.getElementById('frame').select()`); await run(`document.getElementById('frame').focus()`); await cmd('Input.insertText', { text: '5399' }); await cmd('Input.dispatchKeyEvent', { type: 'keyDown', key: 'Enter', windowsVirtualKeyCode: 13, text: '\r' }); await settled(); await sleep(400);
    check(await frame() === 5399 && await text('name') === '⊕ BROTHER 0' && await run(`document.getElementById('on').disabled`), 'jump to the last frame stays there', await text('when'));
    // look closer: the average must match the composite's pixel for the same frame
    for (const [k, n] of [['brother/3', 1234], ['belt/7', 777], ['brine/3', 120], ['one-offs/lock', 5000], ['one-offs/harvest', 262144], ['one-offs/diff', 601], ['one-offs/root', 400001], ['series/moth-20', 500007], ['one-offs/quot', 40], ['one-offs/form-2', 90000]]) {
      const v = manifest.videos.find(v => `${v.coll}/${v.slug}` === k); if (!v) { check(false, 'no video ' + k); continue; }
      const f = Math.min(n, v.pixels.frames - 2);
      await open(`/#${k}@f${f},close`); await until(`/Average/.test(document.getElementById('main').textContent)`); await sleep(500);
      const got = await average(), want = rgbAt(k, f);
      check(await frame() === f && near(got, want, 7), `${k} frame ${f}`, `${got} saved ${want}, ${await text('when')} ${await run(`document.getElementById('uneven').hidden`) ? '' : 'UNEVEN'}`);
      await press('#on'); await settled(); await sleep(200); check(near(await average(), rgbAt(k, f + 1), 7), `  and one on`, `${await average()} saved ${rgbAt(k, f + 1)}`);
    }
    // a point and the contrast, kept in the address
    await open('/#brine/3@f120,close,point12.30,contrast16'); await sleep(400);
    check(/^Across 12, down 30/.test(await text('point')) && await text('gain') === '×16', 'point and contrast from the address', await text('point')); await shot('contrast');
    await run(`document.getElementById('contrast').value=0;document.getElementById('contrast').dispatchEvent(new Event('input'))`);
    const [px, py, pw] = await where('#pane'); await pressAt(px, py); await sleep(400);
    const h = await run('location.hash'); check(/^#brine\/3@f120,close,point\d+\.\d+$/.test(h), 'pressing holds a point', h);
    await press('#bigger'); await press('#bigger'); check(await run(`document.getElementById('lens').scrollWidth>document.getElementById('lens').clientWidth`), 'bigger', await text('times')); await shot('bigger');
    await press('#shut'); await sleep(300); check(await run(`document.getElementById('close').hidden`) && await run('location.hash') === '#brine/3@f120', 'close');
    // composites: press a pixel of a series at a row length with a fraction
    await open('/#composites/brine@540.6'); await sleep(500); check(await run(`document.getElementById('dock').hidden`), 'no player before a press');
    const spot = await run(`(()=>{const s=document.getElementById('sheet').getBoundingClientRect(),z=+document.getElementById('zoom').value;return [s.x,s.y,z]})()`);
    const X = 200, Y = 33; await run(`document.getElementById('stage').scrollIntoView({block:'start'})`); const s2 = await run(`(()=>{const s=document.getElementById('sheet').getBoundingClientRect();return [s.x,s.y]})()`);
    await pressAt(s2[0] + (X + .5) * spot[2], s2[1] + (Y + .5) * spot[2]); await settled(); await sleep(500);
    const x0 = Math.floor((X + .5) * spot[2] / spot[2]), whole = Math.round(Y * 540.6) + x0; let i = whole, part;
    for (const v of manifest.videos.filter(v => v.coll === 'brine')) { if (i < v.pixels.frames) { part = v; break; } i -= v.pixels.frames; }
    check(await text('name') === part.title.replace('♐ ', '♐\uFE0E ') && [0, spot[2] < 1 ? 541 : 0, spot[2] < 1 ? 540 : 0].includes(Math.abs(await frame() - i)), 'pixel opens its video and frame', `${await text('name')} ${await frame()}, wanted ${part.title} ${i}; ${await run('location.hash')}`);
    const mark = () => run(`(()=>{const s=document.getElementById('sheet').getBoundingClientRect(),b=document.getElementById('mark').getBoundingClientRect(),z=+document.getElementById('zoom').value;return document.getElementById('mark').hidden?null:[(b.x+b.width/2-s.x)/z-.5,(b.y+b.height/2-s.y)/z-.5].map(x=>Math.round(x*100)/100)})()`);
    const hit = await mark(), global = whole - i + await frame(); check(Math.abs(hit[1] - Y) < (spot[2] < 1 ? 1.1 : .1) && Math.abs(Math.round(hit[1]) * 540.6 + hit[0] - global) < 1, 'mark is on it', hit);
    await shot('composite'); await press('#on'); await settled(); check(Math.abs((await mark())[0] - hit[0] - 1) < .1, 'mark moves one pixel');
    const before = await mark(); await press('#toggle'); await sleep(1500); check((await mark())[0] - before[0] > 15, 'mark moves in play', `${before} to ${await mark()}`); await press('#toggle');
    const again = await run('location.hash'), was = await frame(); await sleep(400); const link = await run('location.hash'); await open('/' + link); await sleep(500); check(await frame() === was && await mark(), 'composite address returns to the frame', link);
    await press('#large'); await sleep(400); check(await run(`document.getElementById('lab').hidden`) && await frame() === was, 'large player keeps the frame', await run('location.hash'));
    // a picture with one pixel for every 30 frames
    await open('/#composites/columns/brother@100,c3,f152340'); await sleep(500); const m2 = await mark(); check(m2 && Math.round(m2[1]) * 100 + Math.round(m2[0]) === 5078, 'column picture: one pixel for 30 frames', `${m2} ${await text('name')} ${await frame()}`); await shot('columns');
    // composites button while playing, and a video going on to the next
    await open('/#brine/3'); await press('#toggle'); await sleep(600); await press('.keys a'); await sleep(900); check(!(await run(`${V}.paused`)) && await mark(), 'keeps playing beside its composite');
    await open('/#one-offs/harvest@3600'); await sleep(300); check(await run(`Math.abs(${V}.currentTime-3600)<1`), 'old addresses in seconds');
    await open('/#series/moth-20'); check(await run(`document.documentElement.scrollWidth<=innerWidth`), 'no sideways overflow');
    await open('/#one-offs/revi@f300,close'); check(!(await run(`document.getElementById('uneven').hidden`)) && /^about/.test(await text('when')), 'uneven video says so'); await shot('uneven');
    await open('/#one-offs/lock@f5001,close'); await run(`document.getElementById('lens').scrollIntoView({block:'end'})`); await sleep(300); await press('#on'); await settled(); check(await frame() === 5002, 'step while looking at the enlarged frame'); await shot('closer');
    await open('/#composites/clips/season-6@70'); await sleep(400); check(await run(`document.getElementById('dock').hidden`) && await text('width') !== null, 'original series still open'); await shot('clips');
  }
  check(!errors.length, 'no script errors', [...new Set(errors)].join(' | '));
  ws.close();
} finally {
  const gone = new Promise(r => chrome.once('exit', r)); chrome.kill(); await gone;
  fs.rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 });
}
console.log(bad ? `${bad} problems` : 'all as expected'); process.exit(bad ? 1 : 0);
