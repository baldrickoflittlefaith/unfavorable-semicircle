#!/usr/bin/env node
// Tries the 3D viewer in headless Chrome at both sizes: opens an address, does things, prints what the page says and saves pictures.
//   node analysis/shape-tools/drive.mjs OUTDIR JOBS.json [desktop|phone]     JOBS: [{ name, at: "/3d#...", wait: ms, do: ["JavaScript", "press X Y" (parts of the stage), ...], print: "JavaScript" }]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
const [out, jobs, only] = process.argv.slice(2), base = process.env.SITE ?? 'http://127.0.0.1:8793', sleep = ms => new Promise(r => setTimeout(r, ms));
fs.mkdirSync(out, { recursive: true });
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'drive-')), port = 9900 + process.pid % 90;
const chrome = spawn('google-chrome-stable', ['--headless=new', '--enable-unsafe-swiftshader', '--use-angle=swiftshader', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--mute-audio', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
let bad = 0;
try {
  let tab; for (let i = 0; i < 100 && !tab; i++) { await sleep(200); try { tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page'); } catch {} }
  const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0, errors = []; const waiting = new Map();
  ws.onmessage = ({ data }) => { const m = JSON.parse(data); if (m.id) { waiting.get(m.id)(m.result ?? m.error); waiting.delete(m.id); } else if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description); else if (m.method === 'Log.entryAdded' && ['error', 'warning'].includes(m.params.entry.level)) errors.push(m.params.entry.text); else if (m.method === 'Runtime.consoleAPICalled' && ['error', 'warning'].includes(m.params.type)) errors.push(m.params.args.map(a => a.description ?? a.value).join(' ')); };
  const cmd = (method, params = {}) => new Promise(r => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
  const run = async expression => { const r = await cmd('Runtime.evaluate', { expression: `(async () => { ${expression} })()`, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) errors.push(r.exceptionDetails.exception?.description); return r.result?.value; };
  for (const d of ['Page', 'Runtime', 'Log']) await cmd(`${d}.enable`);
  for (const [size, width, height, mobile] of [['desktop', 1280, 900, false], ['phone', 390, 844, true]]) if (!only || only === size) for (const j of JSON.parse(fs.readFileSync(jobs))) {
    errors = []; await cmd('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile });
    await cmd('Page.navigate', { url: 'about:blank' }); await sleep(50); await cmd('Page.navigate', { url: base + j.at }); await sleep(j.wait ?? 2500);
    for (const d of j.do ?? []) {
      const p = /^press ([\d.]+) ([\d.]+)( \S+)?$/.exec(d);
      if (p) { const b = await run(`const e = document.querySelector(${JSON.stringify(p[3]?.trim() ?? '#stage')}); e.scrollIntoView({ block: 'nearest' }); const b = e.getBoundingClientRect(); return [b.left, b.top, b.width, b.height]`), x = b[0] + b[2] * p[1], y = b[1] + b[3] * p[2]; for (const type of ['mousePressed', 'mouseReleased']) await cmd('Input.dispatchMouseEvent', { type, x, y, button: 'left', clickCount: 1 }); }
      else await run(d); await sleep(j.pause ?? 700);
    }
    const said = await run(j.print ?? `return { read: document.getElementById('read')?.textContent, points: document.getElementById('points')?.innerText, at: location.hash, over: document.documentElement.scrollWidth - innerWidth }`);
    if (errors.length) bad++;
    console.log(size, j.name, JSON.stringify(said), errors.length ? 'ERRORS ' + [...new Set(errors)].join(' | ') : '');
    fs.writeFileSync(path.join(out, `${j.name}-${size}.png`), Buffer.from((await cmd('Page.captureScreenshot', {})).data, 'base64'));
  }
  ws.close();
} finally { const gone = new Promise(r => chrome.once('exit', r)); chrome.kill(); await gone; fs.rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); }
process.exit(bad ? 1 : 0);
