#!/usr/bin/env node
// Thumbnails for the gallery that only a browser can draw: turnable models, seen as on their page, and films, a third of the way in.
//   node tools/gallery_thumbs.mjs      draws those listed in wiki/_thumbs/gallery.json, which wiki/build.py writes. The site must be running. Then build again.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { browser } from './browser.mjs';

const base = process.env.SITE ?? 'http://127.0.0.1:8793', folder = fileURLToPath(new URL('../wiki/_thumbs', import.meta.url));
const list = JSON.parse(fs.readFileSync(path.join(folder, 'gallery.json'), 'utf8')), sleep = ms => new Promise(r => setTimeout(r, ms));
if (!list.length) { console.log('nothing to draw'); process.exit(0); }
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'thumbs-'));
const chrome = spawn(browser, ['--headless=new', '--enable-unsafe-swiftshader', '--use-angle=swiftshader', '--remote-debugging-port=0', `--user-data-dir=${profile}`, '--mute-audio', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
let failed = 0;
try {
  let tab;
  for (let i = 0; i < 75 && !tab; i++) { await sleep(200); try { const port = fs.readFileSync(path.join(profile, 'DevToolsActivePort'), 'utf8').split('\n')[0]; tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page'); } catch {} }
  const ws = new WebSocket(tab.webSocketDebuggerUrl), waiting = new Map(); let id = 0; await new Promise(r => ws.onopen = r);
  ws.onmessage = ({ data }) => { const m = JSON.parse(data); if (m.id) { waiting.get(m.id)(m.result ?? m.error); waiting.delete(m.id); } };
  const cmd = (method, params = {}) => new Promise(r => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
  await cmd('Emulation.setDeviceMetricsOverride', { width: 800, height: 600, deviceScaleFactor: 1, mobile: false });
  await cmd('Page.navigate', { url: base + '/wiki/composite-gallery' }); await sleep(3000);
  for (const { file, src, view } of list) {
    const r = await cmd('Runtime.evaluate', { awaitPromise: true, returnByValue: true, expression: `(async ({ src, view }) => {
      const box = Object.assign(document.createElement('div'), { className: 'space', style: 'position:fixed;inset:0 auto auto 0;width:320px;height:320px;z-index:99' }); document.body.append(box);
      try {
        if (!view) {   // a film
          const v = document.createElement('video'); v.muted = true; v.src = src; await new Promise((ok, no) => { v.onloadeddata = ok; v.onerror = () => no(new Error('film')); });
          v.currentTime = v.duration / 3; await new Promise(ok => v.onseeked = ok);
          const c = document.createElement('canvas'), k = 320 / Math.max(v.videoWidth, v.videoHeight); c.width = v.videoWidth * k; c.height = v.videoHeight * k; c.getContext('2d').drawImage(v, 0, 0, c.width, c.height); return c.toDataURL('image/webp', .85);
        }
        const c = new Cloud(box, { embedded: true }); c.loadModel(await (await fetch(src)).arrayBuffer());
        c.set({ size: c.colors < 3000 ? 5 : c.colors < 20000 ? 3 : c.colors < 150000 ? 2 : 1.2, fit: c.near.span < .5 }); c.look(...view);   // as the gallery opens it
        c.paint(); const out = c.canvas.toDataURL('image/webp', .85); c.stop(); return out;
      } finally { box.remove(); }
    })(${JSON.stringify({ src, view })})` });
    const data = r.result?.value;
    if (!data?.startsWith('data:image/webp')) { failed++; console.log('not drawn:', file, r.exceptionDetails?.exception?.description ?? ''); continue; }
    const to = path.join(folder, file); fs.writeFileSync(to + '.new', Buffer.from(data.split(',')[1], 'base64')); fs.renameSync(to + '.new', to);
  }
  console.log(`${list.length - failed} drawn, ${failed} failed`); ws.close();
} finally { const gone = new Promise(r => chrome.once('exit', r)); chrome.kill(); await gone; fs.rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); }
process.exit(failed ? 1 : 0);
