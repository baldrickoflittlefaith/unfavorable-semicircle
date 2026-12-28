#!/usr/bin/env node
// Open pages of the local site in headless Chrome, report problems, and save screenshots.
//   node tools/look.mjs OUTDIR /wiki/ /wiki/lock ...        desktop and phone pictures of each page
//   node tools/look.mjs OUTDIR --all                        every wiki page: problems only, no pictures
//   --do='JAVASCRIPT'   run this on each page before the picture, print what it returns, and wait half a second (to press a button or type in a box)
//   --full   photograph the whole page, in parts of 4,000 pixels (…-1.png, …-2.png), after scrolling through it
// An address that has moved is followed, and the new address is printed.
// Problems reported: script errors, failed or missing files, broken images, sideways overflow, more than one h1.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { browser } from './browser.mjs';

const args = process.argv.slice(2), base = process.env.SITE ?? 'http://127.0.0.1:8793';
const all = args.includes('--all'), full = args.includes('--full'), act = args.find(a => a.startsWith('--do='))?.slice(5);
const [out, ...given] = args.filter(a => !a.startsWith('--'));
if (!out || (!all && !given.length)) { console.error('usage: look.mjs OUTDIR (/page ... | --all) [--full]'); process.exit(2); }
fs.mkdirSync(out, { recursive: true });
const pages = all ? ['/wiki/', ...(await (await fetch(base + '/wiki/search.json')).json()).map(p => p.u).filter(u => !u.includes('#'))] : given;

const sleep = ms => new Promise(r => setTimeout(r, ms));
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'look-'));
const chrome = spawn(browser, ['--headless=new', '--enable-unsafe-swiftshader', '--use-angle=swiftshader', '--remote-debugging-port=0', `--user-data-dir=${profile}`, '--mute-audio', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
// Stopped from outside, as by "timeout": Chrome and its folder go too, or both would stay for good.
for (const signal of ['SIGTERM', 'SIGINT', 'SIGHUP']) process.once(signal, () => {
  chrome.once('exit', () => { fs.rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); process.exit(1); });
  chrome.kill();
});
let bad = 0;
try {
  // Chrome picks a free port itself and writes it down, so that several copies can run at once.
  let tab, port;
  for (let i = 0; i < 75 && !tab; i++) { await sleep(200); try { port = fs.readFileSync(path.join(profile, 'DevToolsActivePort'), 'utf8').split('\n')[0]; tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page'); } catch {} }
  const ws = new WebSocket(tab.webSocketDebuggerUrl);
  await new Promise(r => ws.onopen = r);
  let id = 0, errors = [], loaded;
  const waiting = new Map();
  ws.onmessage = ({ data }) => {
    const m = JSON.parse(data);
    if (m.id) { waiting.get(m.id)(m.result ?? m.error); waiting.delete(m.id); }
    else if (m.method === 'Page.loadEventFired') loaded?.();
    else if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description ?? 'script error');
    else if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error') errors.push(`${m.params.entry.text} ${m.params.entry.url ?? ''}`);
  };
  const cmd = (method, params = {}) => new Promise(r => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
  for (const d of ['Page', 'Runtime', 'Log']) await cmd(`${d}.enable`);
  const views = [['desktop', 1280, 900, false], ['phone', 390, 844, true]];
  for (const page of pages) for (const [name, width, height, mobile] of views) {
    errors = [];
    await cmd('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile });
    const done = new Promise(r => loaded = r);
    await cmd('Page.navigate', { url: 'about:blank' }); await sleep(20);
    await cmd('Page.navigate', { url: base + page });
    await Promise.race([done, sleep(8000)]);
    // A page that has moved sends the browser on after it loads. Wait until the address stops changing.
    const address = async () => (await cmd('Runtime.evaluate', { returnByValue: true, expression: 'document.readyState === "complete" ? location.href : ""' })).result?.value ?? '';
    for (let was = null, now = await address(), i = 0; i < 40 && (now !== was || !now); i++) { was = now; await sleep(all ? 40 : 150); now = await address(); }
    // Load lazy pictures too, so missing ones show up.
    const reply = await cmd('Runtime.evaluate', { awaitPromise: true, returnByValue: true, expression: `(async () => {
      const imgs = [...document.images]; imgs.forEach(i => i.loading = 'eager');
      await Promise.race([Promise.all(imgs.map(i => i.complete || new Promise(r => i.onload = i.onerror = r))), new Promise(r => setTimeout(r, 6000))]);
      await new Promise(r => setTimeout(r, ${all ? 60 : 500}));
      const over = document.documentElement.scrollWidth - innerWidth;
      return { down: location.protocol === 'chrome-error:', at: decodeURI(location.pathname), broken: imgs.filter(i => !i.naturalWidth).map(i => i.src), over, h1: document.querySelectorAll('h1').length,
        wide: over > 0 ? [...document.querySelectorAll('main *')].filter(e => e.getBoundingClientRect().right > innerWidth + 1).slice(0, 3).map(e => e.tagName + '.' + e.className) : [] };
    })()` });
    if (!reply.result?.value) { bad++; console.log(page, name, 'could not be read:', reply.message ?? 'no answer'); continue; }
    if (reply.result.value.down) { bad++; console.log(page, name, 'did not load: is the server up?'); continue; }
    const v = reply.result.value, notes = [...new Set(errors), ...v.broken.map(b => 'broken image ' + b)];
    if (v.at !== decodeURI(new URL(base + page).pathname)) console.log(page, name, 'moved to', v.at);
    if (v.over > 0) notes.push(`overflows by ${v.over}px: ${v.wide}`);
    if (v.h1 !== 1 && page.startsWith('/wiki') && !page.includes('/original/')) notes.push(`${v.h1} h1 headings`);
    if (notes.length) { bad++; console.log(page, name, notes.join(' | ')); }
    if (act) {
      const done = await cmd('Runtime.evaluate', { awaitPromise: true, returnByValue: true, expression: `(async () => { ${act} })()` });
      console.log(page, name, JSON.stringify(done.result?.value ?? done.exceptionDetails?.exception?.description ?? null)); await sleep(500);
    }
    if (!all) {
      const file = path.join(out, `${page.replace(/^\//, '').replace(/[^\w-]+/g, '_') || 'player'}-${name}.png`);
      if (!full) { fs.writeFileSync(file, Buffer.from((await cmd('Page.captureScreenshot')).data, 'base64')); console.log(file); continue; }
      // Scroll down one screen at a time, so that 3D views and players appear, and photograph in parts of 4,000 pixels.
      await cmd('Runtime.evaluate', { awaitPromise: true, expression: `(async () => { for (let y = 0; y < document.documentElement.scrollHeight; y += innerHeight * .8) { scrollTo(0, y);
        const drawn = [...document.querySelectorAll('.cloud, .sounds')].some(e => { const r = e.getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0; }); await new Promise(r => setTimeout(r, drawn ? 1500 : 120)); } })()` });
      const h = Math.min((await cmd('Page.getLayoutMetrics')).cssContentSize.height, 60000), parts = Math.ceil(h / 4000);
      for (let k = 0; k < parts; k++) {
        const top = k * 4000, tall = Math.min(4000, h - top), name = parts > 1 ? file.replace(/\.png$/, `-${k + 1}.png`) : file;
        await cmd('Runtime.evaluate', { expression: `scrollTo(0, ${top})` }); await sleep(300);
        fs.writeFileSync(name, Buffer.from((await cmd('Page.captureScreenshot', { captureBeyondViewport: true, clip: { x: 0, y: top, width, height: tall, scale: 1 } })).data, 'base64'));
        console.log(name);
      }
    }
  }
  console.log(`${pages.length} pages at two sizes, ${bad} with problems`);
  ws.close();
} finally {
  const gone = new Promise(r => chrome.once('exit', r));
  chrome.kill(); await gone;
  fs.rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 });
}
process.exit(bad ? 1 : 0);
