#!/usr/bin/env node
// tools/pageload.mjs with one change: each page is also scrolled to its end. Used for STEM's page.
// Measure how the local site's pages load in headless Chrome: bytes, requests, first and largest paint, layout shift, main-thread time.
//   node tools/pageload.mjs OUT.md [--runs 3] [/wiki/lock ...]     SITE=http://127.0.0.1:8793 by default
// Each page is opened with an empty and then a full cache, at desktop and phone width, on this machine's own speed and on a slow
// phone link (1.6 Mbit/s, 150 ms). The page is scrolled to its end, so everything counted is what a full reading fetches. Medians
// of the runs. OUT.json, beside OUT.md, also has the bytes by type and the largest files. "node tools/pageload.mjs --restart" instead times the server after a restart.
import { spawn, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const args = process.argv.slice(2), base = process.env.SITE ?? 'http://127.0.0.1:8793', sleep = ms => new Promise(r => setTimeout(r, ms));
if (args[0] === '--restart') {
  // Ask every 10 ms through a restart, as a reader would, and report the longest time without an answer.
  let refused = 0, slowest = 0, last = performance.now(), gap = 0, stop = false;
  const ask = (async () => { while (!stop) { const t = performance.now(); try { await (await fetch(base + '/wiki/lock', { headers: { connection: 'close' } })).text(); const now = performance.now(); slowest = Math.max(slowest, now - t); gap = Math.max(gap, now - last); last = now; } catch { refused++; } await sleep(10); } })();
  await sleep(500); execFileSync('systemctl', ['--user', 'restart', 'ufsc-viewer']); await sleep(8000); stop = true; await ask;
  console.log(`${refused} requests refused, longest time without a page ${Math.round(gap)} ms, slowest answer ${Math.round(slowest)} ms`);
  process.exit(0);
}
const at = args.indexOf('--runs'), runs = at < 0 ? 3 : +args.splice(at, 2)[1];
const [out, ...given] = args;
if (!out) { console.error('usage: pageload.mjs OUT.md [--runs N] [/page ...]  or  --restart'); process.exit(2); }
const pages = given.length ? given : ['/wiki/', '/wiki/lock', '/wiki/locus', '/wiki/stem', '/wiki/harvest', '/wiki/composite-gallery', '/wiki/test-log', '/wiki/all', '/wiki/original-series', '/', '/3d'];

const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'load-')), port = 9000 + process.pid % 400;
const chrome = spawn('google-chrome-stable', ['--headless=new', '--enable-unsafe-swiftshader', '--use-angle=swiftshader', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--mute-audio', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const rows = [];
try {
  let about;
  for (let i = 0; i < 100 && !about; i++) { await sleep(200); try { about = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json(); } catch {} }
  const ws = new WebSocket(about.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0, sessionId, open = new Map(), got = [], quiet = 0, loaded = false; const waiting = new Map();
  ws.onmessage = ({ data }) => {
    const m = JSON.parse(data), p = m.params;
    if (m.id) { waiting.get(m.id)(m.result ?? m.error); waiting.delete(m.id); return; }
    if (!m.sessionId || m.sessionId !== sessionId) return;
    if (m.method === 'Page.loadEventFired') loaded = true;
    if (m.method === 'Network.requestWillBeSent' && p.request.url.startsWith('http')) open.set(p.requestId, { url: decodeURI(p.request.url).replace(base, ''), type: p.type, bytes: 0 });
    if (m.method === 'Network.requestServedFromCache') { const r = open.get(p.requestId); if (r) r.cached = true; }
    if (m.method === 'Network.responseReceived') { const r = open.get(p.requestId); if (r) { r.type = p.type; r.mime = p.response.mimeType; r.cached ||= p.response.fromDiskCache; } }
    if (m.method === 'Network.loadingFinished' || m.method === 'Network.loadingFailed') { const r = open.get(p.requestId); if (r) { open.delete(p.requestId); got.push({ ...r, bytes: p.encodedDataLength ?? r.bytes }); } }
    if (m.method === 'Network.dataReceived') { const r = open.get(p.requestId); if (r) r.bytes += p.dataLength; }   // counts only for a request that is cut short, such as the start of a video
    if (m.method.startsWith('Network.')) quiet = Date.now();
  };
  const cmd = (method, params = {}) => new Promise(r => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params, sessionId })); });
  const watch = `window.__m = { lcp: 0, cls: 0 };
    new PerformanceObserver(l => { for (const e of l.getEntries()) { __m.lcp = e.startTime; __m.what = e.url || e.element?.tagName; } }).observe({ type: 'largest-contentful-paint', buffered: true });
    new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) __m.cls += e.value; }).observe({ type: 'layout-shift', buffered: true });`;
  const views = { desktop: [1280, 900, 1, false], phone: [390, 844, 3, true] }, links = { fast: [0, -1], slow: [150, 1.6e6 / 8] };
  const main = async () => (await cmd('Performance.getMetrics')).metrics.find(m => m.name === 'TaskDuration').value * 1000;
  const kind = r => r.type === 'Document' ? 'html' : r.type === 'Script' ? 'js' : r.type === 'Stylesheet' ? 'css' : r.type === 'Image' ? 'pictures' : r.type === 'Media' ? 'media' : 'data';
  for (const [view, [width, height, deviceScaleFactor, mobile]] of Object.entries(views)) for (const [link, [latency, rate]] of Object.entries(links)) for (const page of pages) {
    const seen = { cold: [], warm: [] };
    for (let run = 0; run < runs; run++) {
     sessionId = undefined;   // a private window for each run, so nothing is left in any cache
     const { browserContextId } = await cmd('Target.createBrowserContext'), { targetId } = await cmd('Target.createTarget', { url: 'about:blank', browserContextId });
     ({ sessionId } = await cmd('Target.attachToTarget', { targetId, flatten: true }));
     for (const d of ['Page', 'Runtime', 'Network', 'Performance']) await cmd(`${d}.enable`);
     await cmd('Page.addScriptToEvaluateOnNewDocument', { source: watch });
     for (const cache of ['cold', 'warm']) {
      await cmd('Page.navigate', { url: 'about:blank' }); await sleep(100);
      await cmd('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor, mobile });
      await cmd('Network.emulateNetworkConditions', { offline: false, latency, downloadThroughput: rate, uploadThroughput: rate });
      open.clear(); got = []; loaded = false; quiet = Date.now();
      const t = Date.now();
      await cmd('Page.navigate', { url: base + page });
      while (Date.now() - t < 90000 && !(loaded && Date.now() - quiet > (open.size ? 5000 : 1200))) await sleep(50);   // a request the page gave up on may never report its end
      // added: the page is now read from top to bottom, 500 pixels at a time, so that everything a reader passes is fetched. Closed folds stay closed.
      for (let y = 0, h = 1; y < h; y += 500) { h = (await cmd('Runtime.evaluate', { returnByValue: true, expression: `scrollTo(0, ${y}); document.documentElement.scrollHeight` })).result.value; await sleep(250); }
      const t2 = Date.now(); quiet = Date.now(); while (Date.now() - t2 < 60000 && Date.now() - quiet > -1 && !(Date.now() - quiet > (open.size ? 5000 : 1200))) await sleep(50);
      const m = (await cmd('Runtime.evaluate', { returnByValue: true, expression: `({ ...__m, fcp: performance.getEntriesByName('first-contentful-paint')[0]?.startTime ?? 0, ttfb: performance.getEntriesByType('navigation')[0].responseStart })` })).result.value;
      const sent = got.filter(r => !r.cached), types = {}; for (const r of sent) types[kind(r)] = (types[kind(r)] ?? 0) + r.bytes;
      seen[cache].push({ ...m, main: await main(), done: quiet - t, requests: sent.length, bytes: sent.reduce((n, r) => n + r.bytes, 0), types, unfinished: open.size, files: sent.sort((a, b) => b.bytes - a.bytes).slice(0, 12).map(r => [r.url, r.bytes]) });
     }
     sessionId = undefined; await cmd('Target.disposeBrowserContext', { browserContextId });
    }
    for (const cache of ['cold', 'warm']) {
      const all = seen[cache], mid = k => all.map(r => r[k]).sort((a, b) => a - b)[runs >> 1], last = all.at(-1);
      rows.push({ page, view, link, cache, ...Object.fromEntries(['requests', 'bytes', 'ttfb', 'fcp', 'lcp', 'cls', 'main', 'done'].map(k => [k, mid(k)])), what: last.what, types: last.types, unfinished: last.unfinished, files: last.files });
    }
    const c = rows.at(-2); console.log(view, link, page, `${c.requests} requests, ${Math.round(c.bytes / 1000)} kB, FCP ${Math.round(c.fcp)}, LCP ${Math.round(c.lcp)}, all in by ${c.done} ms`);
  }
  ws.close();
} finally {
  const gone = new Promise(r => chrome.once('exit', r)); chrome.kill(); await gone;
  fs.rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 });
}
fs.writeFileSync(out.replace(/\.md$/, '') + '.json', JSON.stringify(rows, null, 1));
const n = x => Math.round(x).toLocaleString('en'), kb = x => (x / 1000).toLocaleString('en', { maximumFractionDigits: x < 1e5 ? 1 : 0 });
let text = `Medians of ${runs} runs of tools/pageload.mjs. Times in ms, sizes in kB (1,000 bytes, with headers). "All in" is when the last file had arrived.\n`;
for (const view of ['desktop', 'phone']) for (const link of ['fast', 'slow']) {
  text += `\n## ${view === 'phone' ? 'Phone' : 'Desktop'} width, ${link === 'slow' ? 'slow link (1.6 Mbit/s, 150 ms)' : 'no limit on speed'}\n\n| Page | Requests | kB | html | js, css | pictures | data | First paint | Largest paint | Shift | Main thread | All in | Again: requests | kB | First paint | Largest paint |\n|---|${'---:|'.repeat(15)}\n`;
  for (const c of rows.filter(r => r.view === view && r.link === link && r.cache === 'cold')) {
    const w = rows.find(r => r.view === view && r.link === link && r.cache === 'warm' && r.page === c.page), t = c.types;
    text += `| ${c.page} | ${c.requests} | ${kb(c.bytes)} | ${kb(t.html ?? 0)} | ${kb((t.js ?? 0) + (t.css ?? 0))} | ${kb(t.pictures ?? 0)} | ${kb((t.data ?? 0) + (t.media ?? 0))} | ${n(c.fcp)} | ${n(c.lcp)} | ${c.cls.toFixed(3)} | ${n(c.main)} | ${n(c.done)} | ${w.requests} | ${kb(w.bytes)} | ${n(w.fcp)} | ${n(w.lcp)} |\n`;
  }
}
fs.writeFileSync(out, text);
