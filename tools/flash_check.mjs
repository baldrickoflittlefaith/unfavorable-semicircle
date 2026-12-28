#!/usr/bin/env node
// Does the warning about flashing light stand on every flashing video before it plays? Presses play, next, frame steps and links in headless Chrome on the local site.
//   node tools/flash_check.mjs [FOLDER FOR PICTURES]      exit code 1 when a warning is missing
import { spawn } from 'node:child_process';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
import { browser } from './browser.mjs';
const out = process.argv[2] ?? fs.mkdtempSync(path.join(os.tmpdir(), 'flash-pictures-')), base = process.env.SITE ?? 'http://127.0.0.1:8793', sleep = ms => new Promise(r => setTimeout(r, ms));
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'flash-'));
const chrome = spawn(browser, ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${profile}`, '--mute-audio', '--no-first-run', '--autoplay-policy=no-user-gesture-required', 'about:blank'], { stdio: 'ignore' });
fs.mkdirSync(out, { recursive: true });
let bad = 0; const ok = (what, yes, more = '') => { if (!yes) bad++; console.log(yes ? 'ok  ' : 'FAIL', what, more); };
try {
  let tab; for (let i = 0; i < 75 && !tab; i++) { await sleep(200); try { const port = fs.readFileSync(path.join(profile, 'DevToolsActivePort'), 'utf8').split('\n')[0]; tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page'); } catch {} }
  const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const waiting = new Map(), errors = [];
  ws.onmessage = ({ data }) => { const m = JSON.parse(data); if (m.id) { waiting.get(m.id)(m.result ?? m.error); waiting.delete(m.id); } else if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description); };
  const cmd = (method, params = {}) => new Promise(r => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
  for (const d of ['Page', 'Runtime', 'Network']) await cmd(d + '.enable');
  const js = async e => { const r = await cmd('Runtime.evaluate', { awaitPromise: true, returnByValue: true, expression: `(async()=>{const $=q=>document.querySelector(q),$$=q=>[...document.querySelectorAll(q)];${e}})()` }); if (r.exceptionDetails) console.log('EXC', r.exceptionDetails.exception?.description); return r.result?.value; };
  const open = async (u, w = 1280, h = 900) => { await cmd('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: w < 700 }); await cmd('Page.navigate', { url: 'about:blank' }); await cmd('Page.navigate', { url: base + u }); await sleep(1500); };
  const key = async (k, code, n) => { for (const type of ['keyDown', 'keyUp']) await cmd('Input.dispatchKeyEvent', { type, key: k, code, windowsVirtualKeyCode: n, text: type === 'keyDown' && k.length === 1 ? k : undefined }); await sleep(700); };
  const click = async q => { const p = await js(`const e=${q};e.scrollIntoView({block:'center'});await new Promise(r=>setTimeout(r,250));const b=e.getBoundingClientRect();return [b.x+b.width/2,b.y+b.height/2]`); for (const type of ['mousePressed', 'mouseReleased']) await cmd('Input.dispatchMouseEvent', { type, x: p[0], y: p[1], button: 'left', clickCount: 1 }); await sleep(900); };
  const shot = async n => fs.writeFileSync(path.join(out, n + '.png'), Buffer.from((await cmd('Page.captureScreenshot')).data, 'base64'));
  const pl = `const v=$('#v'),f=$('#flash');return {t:$('#name').textContent,paused:v.paused,warn:!f.hidden&&f.getClientRects().length>0,text:f.textContent,time:v.currentTime}`;
  for (const [w, h, n] of [[1280, 900, 'desktop'], [390, 844, 'phone']]) {
    let s;
    await open('/viewer#brine/0', w, h); s = await js(pl); ok(n + ' player opens paused, warned', s.paused && s.warn, JSON.stringify(s)); await shot(`f-player-${n}`);
    await key('n', 'KeyN', 78); s = await js(pl); ok(n + ' N: next waits', s.paused && s.warn, s.t);
    await key('k', 'KeyK', 75); s = await js(pl); ok(n + ' K plays, warning gone', !s.paused && !s.warn, s.t);
    await key('k', 'KeyK', 75); await key('.', 'Period', 190); s = await js(pl); ok(n + ' stepping: picture not covered', s.paused && !s.warn, s.t);
    await key('n', 'KeyN', 78); s = await js(pl); ok(n + ' after one was played the next starts', !s.paused, s.t);
    await open('/viewer#brine/3@95', w, h); s = await js(pl); ok(n + ' address with time', s.paused && s.warn, s.time);
    await js(`location.hash='#one-offs/fold@20'`); await sleep(900); s = await js(pl); ok(n + ' hash change with time waits', s.paused && s.warn, s.t + s.time);
    // end of a video that does not flash
    await open('/viewer#brine/3@f120', w, h); s = await js(pl); ok(n + ' address with frame', s.paused && s.warn, s.time);
    if (n === 'desktop') { await click(`$('#full')`); s = await js(`${pl.replace('return {', 'return {full:!!document.fullscreenElement,')}`); ok(n + ' full screen', s.full && s.paused && s.warn, JSON.stringify(s)); await shot('f-full'); await js('document.exitFullscreen()'); }
    await open('/viewer#composites/brine/3', w, h); await sleep(1500); await click(`$('#canvas')`); await sleep(800); s = await js(pl); ok(n + ' composite maker, pixel pressed', s.paused && s.warn, JSON.stringify(s)); await shot(`f-maker-${n}`);
    await click(`$('#toggle')`); s = await js(pl); ok(n + ' composite maker, played', !s.paused && !s.warn, JSON.stringify(s));
    await open('/viewer#composites/brine@540.7,f3000', w, h); await sleep(1500); s = await js(pl); ok(n + ' composite maker, address with frame', s.paused && s.warn, JSON.stringify(s));
    // wiki
    const wk = `const g=$('figure.video'),v=$('figure.video video'),f=$('figure.video .flash');return {t:$('figure.video .now b').textContent,paused:v.paused,warn:!f.hidden&&f.getClientRects().length>0}`;
    await open('/wiki/brine', w, h); s = await js(wk); ok(n + ' wiki box', s.paused && s.warn, s.t); await js(`$('figure.video').scrollIntoView()`); await sleep(900); await shot(`f-wiki-${n}`);
    await click(`$('figure.video [data-step="1"]')`); s = await js(wk); ok(n + ' wiki next waits', s.paused && s.warn, s.t);
    await click(`$('figure.video .play')`); s = await js(wk); ok(n + ' wiki pressed plays', !s.paused && !s.warn, s.t);
    await click(`$('figure.video [data-step="1"]')`); s = await js(wk); ok(n + ' wiki next then starts', !s.paused, s.t);
    await open('/wiki/fmi?video=3', w, h); s = await js(wk); ok(n + ' wiki ?video=', s.paused && s.warn, s.t);
    // wall
    const wl = `const v=$('.c-media video');return {t:$('.c-about h3').textContent,paused:v.paused,warn:$('.c-panel').textContent.includes('flashing picture'),src:v.getAttribute('src')}`;
    await open('/wiki/clip-wall#fmi', w, h); await sleep(1500); await js(`$('.c-view').focus()`); await key('ArrowRight', 'ArrowRight', 39); await key('Enter', 'Enter', 13); s = await js(wl); ok(n + ' wall first waits', s.paused && s.warn, JSON.stringify(s)); await js(`$('.c-panel').scrollIntoView()`); await shot(`f-wall-${n}`);
    await click(`$$('.c-about button').find(b=>b.textContent==='▶')`); s = await js(wl); ok(n + ' wall second waits too', s.paused && s.warn, JSON.stringify(s));
    await click(`$$('.c-about button').find(b=>b.textContent.startsWith('Play'))`); s = await js(wl); ok(n + ' wall plays when pressed', !s.paused, s.t);
    await click(`$$('.c-about button').find(b=>b.textContent==='▶')`); s = await js(wl); ok(n + ' wall then goes on', !s.paused, s.t);
    await open('/wiki/clip-wall#fmi&at=3', w, h); await sleep(1000); s = await js(wl); ok(n + ' wall address', s.paused && s.warn, s.t);
    await open('/wiki/clip-wall#season-4', w, h); await sleep(1000); await js(`$('.c-view').focus()`); await key('ArrowRight', 'ArrowRight', 39); await key('Enter', 'Enter', 13); s = await js(wl.replace('return {','return {ran:v.played.length,')); ok(n + ' wall: one without flashes starts', s.ran && !s.warn, s.t);
    // timeline
    await open('/wiki/timeline-viewer#at=fmi:3', w, h); await sleep(1200); await click(`$$('.t-links button').find(b=>b.textContent==='Play')`); s = await js(`const v=$$('video').at(-1);return {paused:v?.paused,warn:v?.parentNode.textContent}`); ok(n + ' timeline', s.paused && /flashing/.test(s.warn), JSON.stringify(s)); await shot(`f-timeline-${n}`);
  }
  // end of a quiet video leads to one that flashes: jump to its end
  let s; await open('/viewer#one-offs/lock'); const list = await js(`return JSON.parse($('#data').textContent).videos.filter(x=>x.coll==='one-offs').map(x=>[x.slug,!!x.flash])`);
  const q = await js(`return $$('.tile').map(t=>t.getAttribute('href').slice(1))`); console.log(q.length, 'tiles');
  const fl = Object.fromEntries(list.map(([a, b]) => ['one-offs/' + a, b])), k = q.findIndex((x, i) => fl[x] === false && fl[q[i + 1]]);
  await open('/viewer#' + q[k]); await key('k', 'KeyK', 75); await js(`const v=$('#v');v.currentTime=v.duration-.3`); await sleep(2500); s = await js(pl); ok(`end of ${q[k]} leads to ${q[k + 1]}, which waits`, s.paused && s.warn, JSON.stringify(s));
  // no JavaScript, and scripts that do not arrive
  await cmd('Emulation.setScriptExecutionDisabled', { value: true }); await open('/wiki/brine'); await cmd('Emulation.setScriptExecutionDisabled', { value: false });
  s = await js(`const c=$('figure.video .play');return {cover:getComputedStyle(c).display,said:$('figure.video noscript').textContent, scripting: matchMedia('(scripting: none)').matches}`); console.log('no JS', JSON.stringify(s));
  await cmd('Emulation.setScriptExecutionDisabled', { value: true }); await open('/wiki/brine#check-this-page'); await cmd('Page.navigate', { url: base + '/wiki/fold' }); await sleep(1200); fs.writeFileSync(path.join(out,'f-nojs.png'),Buffer.from((await cmd('Page.captureScreenshot',{captureBeyondViewport:true,clip:{x:300,y:750,width:900,height:800,scale:1}})).data,'base64')); await cmd('Emulation.setScriptExecutionDisabled', { value: false });
  await cmd('Network.setBlockedURLs', { urls: ['*wiki.js*'] }); await open('/wiki/fold'); s = await js(`const f=$('figure.video .flash');return f.getClientRects().length>0`); ok('scripts not there yet: warning on the picture', s); await cmd('Network.setBlockedURLs', { urls: [] });
  console.log('script errors:', [...new Set(errors)]); console.log(bad, 'failed'); if (bad || errors.length) process.exitCode = 1; ws.close();
} finally { const g = new Promise(r => chrome.once('exit', r)); chrome.kill(); await g; fs.rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); }
