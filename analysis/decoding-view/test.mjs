#!/usr/bin/env node
// Opens every step of /wiki/decoding by its address in headless Chrome, at desktop and phone size, moves its controls, checks what the page then says,
// and saves a picture of each step.   nice node analysis/decoding-view/test.mjs OUTDIR [step ...]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
const [out, ...only] = process.argv.slice(2), base = process.env.SITE ?? 'http://127.0.0.1:8793'; fs.mkdirSync(out, { recursive: true });
// step: [preset to press, words that must then be in the readout], ...
const WANT = {
  'frames-1': [], 'frames-2': [['350', 'no clear picture'], ['398', 'it leans']], 'frames-3': [['24', 'The assumption is wrong'], ['26', 'The assumption is wrong'], ['25', '22,045 of the 132,269']],
  'frames-4': [['398', 'scrambled'], ['331', 'leans'], ['332', '332 full rows, with none left over']],
  'faces-1': [], 'faces-2': [['4', 'left open'], ['5', 'left open'], ['6', '100.0%']], 'faces-3': [['1', '1 of 86,880'], ['896', '896 of'], ['All', '86,880 of 86,880']], 'faces-4': [['Loose', '521,284'], ['A flat', '722'], ['Corners', '86,880']],
  'sound-1': [['0.003', 'The first six'], ['All', '32,768']], 'sound-2': [['100', 'not heights'], ['120', 'not heights'], ['128', 'one whole spike']], 'sound-3': [['0.20', 'detail is lost'], ['3.00', 'close to black'], ['1.00', '122']],
  'sound-4': [['235', 'No picture'], ['255', 'leans'], ['256', 'stands upright']], 'sound-5': [['150', 'cuts'], ['55', 'whole']], 'sound-6': [['Mirrored', 'still exchanged'], ['Light', 'mirror picture'], ['Both', 'shapes agree']], 'sound-7': [['96', 'reference is blue'], ['64', 'reference is green'], ['Without', 'common level'], ['As desc', 'red 0.87, green 0.87, blue 0.91']],
  'text-1': [['The letter B', 'rests at 34.3'], ['A symbol', 'rests at 34.3']], 'text-2': [['440', 'fall between'], ['441', 'falls on the middle']], 'text-3': [['Twice', 'misread'], ['All', 'nearly flat']], 'text-4': [['0.970', ' of 35'], ['1.000', ' of 35'], ['0.995', '32 of 35']],
  'text-5': [['225', 'no column'], ['235', 'slanting'], ['236', 'one line']], 'text-6': [['Only to', 'generation'], ['Only below', 'turns to the right'], ['Below or', 'first four lines and']], 'text-7': [['FOND', '542'], ['MAX', '532'], ['The average', '566'], ['Corrected', 'Four letters'], ['FEND', '541']],
  'noise-1': [['1.00000', 'error has added up to 102'], ['1.00014', 'Every cut falls']], 'noise-2': [['734', 'with piece 61'], ['19', ': 6, 26'], ['61', '734']], 'noise-3': [['Without', 'counted as new'], ['Cut', 'counted as new'], ['As desc', 'agree with those found beforehand']],
  'noise-4': [['None', 'name 0 noises'], ['100', '5,150']], 'noise-5': [['The poem', 'other 76 test it'], ['The next', 'share a character'], ['The opening', 'test it: 0 of them']], 'noise-6': [], 'noise-7': [['As numbers', '34 different noises'], ['With the first', '5,174'], ['With the ten', '5,461']],
};
const sleep = ms => new Promise(r => setTimeout(r, ms)), profile = fs.mkdtempSync(path.join(os.tmpdir(), 'dc-')), port = 9900 + process.pid % 90;
const chrome = spawn('google-chrome-stable', ['--headless=new', '--enable-unsafe-swiftshader', '--use-angle=swiftshader', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--mute-audio', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
let bad = 0;
try {
  let tab; for (let i = 0; i < 100 && !tab; i++) { await sleep(200); try { tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page'); } catch {} }
  const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0, errors = []; const waiting = new Map();
  ws.onmessage = ({ data }) => { const m = JSON.parse(data); if (m.id) { waiting.get(m.id)(m.result ?? m.error); waiting.delete(m.id); } else if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description ?? 'error'); else if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') errors.push(m.params.args.map(a => a.description ?? a.value).join(' ')); else if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error') errors.push(m.params.entry.text); };
  const cmd = (method, params = {}) => new Promise(r => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
  const run = async f => { const r = await cmd('Runtime.evaluate', { awaitPromise: true, returnByValue: true, expression: f }); if (r.exceptionDetails) errors.push(r.exceptionDetails.exception?.description); return r.result?.value; };
  for (const d of ['Page', 'Runtime', 'Log']) await cmd(`${d}.enable`);
  for (const [size, width, height, mobile] of [['desktop', 1280, 900, false], ['phone', 390, 844, true]]) {
    await cmd('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile });
    for (const step of only.length ? only : Object.keys(WANT)) {
      errors = []; await cmd('Page.navigate', { url: 'about:blank' }); await cmd('Page.navigate', { url: `${base}/wiki/decoding#${step}` });
      const text = () => run(`document.querySelector('#${step}:not([hidden]) .dc-say')?.textContent ?? ''`);
      let t = ''; for (let i = 0; i < 150 && !t; i++) { await sleep(200); t = await text(); }
      const fails = t ? [] : ['no readout'];
      for (const [button, words] of WANT[step]) { await run(`[...document.querySelectorAll('#${step} .dc-presets button')].find(b => b.textContent.startsWith(${JSON.stringify(button)})).click()`); await sleep(60); t = await text(); if (!t?.includes(words)) fails.push(`${button}: wanted "${words}", got "${t}"`); }
      if (!WANT[step].length) { await run(`document.querySelector('#${step} .dc-slide button:last-child').click()`); t = await text(); }
      await sleep(500);
      const s = await run(`(() => { const d = document.documentElement, b = document.querySelector('#${step}').closest('.dc').getBoundingClientRect(); return { over: d.scrollWidth - innerWidth, y: b.top + scrollY, h: b.height, top: b.top, hash: location.hash }; })()`);
      if (s.over > 0) fails.push(`${s.over} pixels too wide`); if (!s.hash.startsWith(`#${step}=`)) fails.push('address ' + s.hash); if (Math.abs(s.top) > height / 2) fails.push('not scrolled to: ' + s.top);
      const p = await cmd('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: s.y - 8, width, height: Math.min(s.h + 16, 4000), scale: 1 } }); fs.writeFileSync(path.join(out, `${step}-${size}.png`), Buffer.from(p.data, 'base64'));
      fails.push(...errors); bad += !!fails.length; console.log(size, step, fails.length ? 'PROBLEM ' + fails.join(' | ') : 'ok', '|', t);
    }
  }
  // Next and previous, and the address
  errors = []; await cmd('Page.navigate', { url: 'about:blank' }); await cmd('Page.navigate', { url: `${base}/wiki/decoding` }); await sleep(2500);
  const all = await run(`(async () => { const out = []; for (const b of document.querySelectorAll('.dc')) { const next = b.querySelector('.dc-foot button:last-child'); out.push([...b.querySelectorAll('.dc-step')].findIndex(s => !s.hidden)); while (!next.disabled) next.click(); out.push(location.hash); b.querySelector('.dc-foot button').click(); out.push(location.hash); } return out.join(' '); })()`);
  const good = '0 #frames-4 #frames-3 0 #faces-4 #faces-3 0 #sound-7 #sound-6 0 #text-7 #text-6 0 #noise-7 #noise-6'; console.log('next and previous', all === good ? 'ok' : 'PROBLEM ' + all); bad += all !== good;
  await cmd('Emulation.setScriptExecutionDisabled', { value: true }); await cmd('Page.navigate', { url: `${base}/wiki/decoding` }); await sleep(1500);
  const p = await cmd('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width: 390, height: 6000, scale: 1 } }); fs.writeFileSync(path.join(out, 'no-scripts.png'), Buffer.from(p.data, 'base64'));
  await cmd('Browser.close');
} finally { chrome.kill(); await sleep(500); fs.rmSync(profile, { recursive: true, force: true }); }
console.log(bad ? bad + ' problems' : 'no problems'); process.exit(bad ? 1 : 0);
