// Drives the timeline and the wall of clips in headless Chrome at desktop and phone size, and saves pictures.
//   nice node analysis/timeline-tools/test.mjs OUTDIR
import { spawn } from 'node:child_process';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
const out = process.argv[2], base = process.env.SITE ?? 'http://127.0.0.1:8793'; fs.mkdirSync(out, { recursive: true });
const sleep = ms => new Promise(r => setTimeout(r, ms)), profile = fs.mkdtempSync(path.join(os.tmpdir(), 'tl-')), port = 9950 + process.pid % 40;
const chrome = spawn('google-chrome-stable', ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--mute-audio', '--no-first-run', '--autoplay-policy=no-user-gesture-required', 'about:blank'], { stdio: 'ignore' });
let bad = 0;
try {
  let tab; for (let i = 0; i < 150 && !tab; i++) { await sleep(200); try { tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page'); } catch {} }
  const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const wait = new Map(); ws.onmessage = ({ data }) => { const m = JSON.parse(data); if (m.id) { wait.get(m.id)(m.result ?? m.error); wait.delete(m.id); } else if (m.method === 'Runtime.exceptionThrown') { bad++; console.log('ERROR', m.params.exceptionDetails.exception?.description); } };
  const cmd = (method, params = {}) => new Promise(r => { wait.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
  const run = async s => { const r = await cmd('Runtime.evaluate', { expression: s, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) { bad++; console.log('ERROR', r.exceptionDetails.exception?.description, s.slice(0, 80)); } return r.result?.value; };
  const check = (name, ok, more = '') => { if (!ok) bad++; console.log(ok ? 'ok  ' : 'FAIL', name, more); };
  const open = async (url, sel) => { await cmd('Page.navigate', { url: 'about:blank' }); await sleep(100); await cmd('Page.navigate', { url: base + url }); for (let i = 0; i < 100; i++) { await sleep(200); if (await run(`document.querySelector('${sel}')?.dataset.ready === '1'`)) break; } await sleep(500); };
  const shot = async (name, sel) => { await run(`document.querySelector('${sel}').scrollIntoView()`); await sleep(400); fs.writeFileSync(path.join(out, name + '.png'), Buffer.from((await cmd('Page.captureScreenshot')).data, 'base64')); };
  const box = s => run(`(() => { const b = document.querySelector('${s}').getBoundingClientRect(); return { x: b.left, y: b.top, w: b.width, h: b.height }; })()`);
  const mouse = (type, x, y, more = {}) => cmd('Input.dispatchMouseEvent', { type, x, y, button: 'left', clickCount: 1, ...more });
  const click = async (x, y) => { await mouse('mousePressed', x, y); await mouse('mouseReleased', x, y); await sleep(500); };
  const touch = (type, pts) => cmd('Input.dispatchTouchEvent', { type, touchPoints: pts.map(([x, y], id) => ({ x, y, id })) });
  const hash = () => run('decodeURIComponent(location.hash)');
  for (const d of ['Page', 'Runtime']) await cmd(d + '.enable');
  for (const [size, width, height, mobile] of [['desktop', 1280, 900, false], ['phone', 390, 844, true]]) {
    await cmd('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: mobile ? 2 : 1, mobile }); await cmd('Emulation.setTouchEmulationEnabled', { enabled: mobile });
    await open('/wiki/timeline-viewer', '.timeline'); await shot(`timeline-all-${size}`, '.t-bar'); check('no sideways overflow', await run('document.documentElement.scrollWidth <= innerWidth'));
    for (const [n, a] of [['week', '#2015-04-04/2015-04-24'], ['or', '#2015-08-10T17:50/2015-08-10T18:20'], ['end', '#2016-02-25T14:30/2016-02-26T05:00'], ['minutes', '#2015-04-08T17:50/2015-04-08T17:52'], ['depth', '#2016-06-10/2016-12-01&only=depth,harvest'], ['found', '#at=season-4:123']]) { await run(`location.hash = '${a}'`); await sleep(900); await shot(`timeline-${n}-${size}`, '.t-bar'); if (n !== 'found') check(`address kept: ${n}`, (await hash()) === a, await hash()); }
    check('panel', await run(`!document.querySelector('.t-panel').hidden`), await run(`document.querySelector('.t-panel').innerText`));
    await run(`[...document.querySelectorAll('.t-panel button')].find(b => b.textContent === 'Play').click()`); await sleep(2500); check('timeline clip plays', await run(`document.querySelector('.t-panel video')?.readyState >= 2 || document.querySelector('.t-panel video')?.currentSrc`), await run(`document.querySelector('.t-panel video')?.videoWidth + ' ' + document.querySelector('.t-panel video')?.src`)); await shot(`timeline-panel-${size}`, '.t-panel');
    for (const q of ['BRILL 40220', '980708', 'HARVEST', 'nothing 1']) { await run(`(() => { const f = document.querySelector('.t-bar form'); f.firstChild.value = '${q}'; f.requestSubmit(); })()`); await sleep(600); console.log('    find', q, '->', await run(`document.querySelector('.t-panel h3').textContent + ' | ' + document.querySelector('.t-bar .dim').textContent`), await hash()); }
    await run(`location.hash = '#2015-04-08T17:50/2015-04-08T17:52'`); await sleep(700); await run(`document.querySelector('.t-stage').scrollIntoView({ block: 'center' })`); await sleep(300); let b = await box('.t-stage canvas'), before = await hash();
    if (mobile) {
      const y = b.y + 100; await touch('touchStart', [[150, y]]); for (let i = 1; i < 8; i++) await touch('touchMove', [[150 + i * 10, y]]); await touch('touchEnd', []); await sleep(500); check('touch drag moves', (await hash()) !== before, await hash()); before = await hash();
      await touch('touchStart', [[150, y], [200, y]]); for (let i = 1; i < 8; i++) await touch('touchMove', [[150 - i * 10, y], [200 + i * 10, y]]); await touch('touchEnd', []); await sleep(500); check('pinch zooms', (await hash()) !== before, await hash());
    } else {
      await mouse('mouseWheel', b.x + 400, b.y + 100, { deltaX: 0, deltaY: 240 }); await sleep(500); check('wheel zooms', (await hash()) !== before, await hash()); before = await hash();
      await mouse('mousePressed', b.x + 400, b.y + 100); await mouse('mouseMoved', b.x + 500, b.y + 100, { buttons: 1 }); await mouse('mouseReleased', b.x + 500, b.y + 100); await sleep(500); check('drag moves', (await hash()) !== before, await hash());
    }
    await run(`location.hash = '#2015-08-10T17:50/2015-08-10T18:20'`); await sleep(700); const spots = await run(`(() => { const c = document.querySelector('.t-stage canvas'), g = c.getContext('2d'), r = c.width / c.clientWidth, d = g.getImageData(0, 0, c.width, c.height).data; const y = Math.round((64 + ${mobile ? 62 : 72} - 6) * r); for (let x = Math.round(60 * r); x < c.width; x++) { const o = (y * c.width + x) * 4; if (d[o] + d[o + 1] + d[o + 2] > 250) return [x / r + 2, y / r]; } })()`);
    b = await box('.t-stage canvas'); if (spots) { if (mobile) { await touch('touchStart', [[b.x + spots[0], b.y + spots[1]]]); await touch('touchEnd', []); await sleep(600); } else await click(b.x + spots[0], b.y + spots[1]); } check('pressing a mark opens it', spots && await run(`!document.querySelector('.t-panel').hidden`), await run(`document.querySelector('.t-panel h3').textContent`));

    await open('/wiki/clip-wall', '.clipwall'); await shot(`wall-all-${size}`, '.c-bar'); check('no sideways overflow', await run('document.documentElement.scrollWidth <= innerWidth'));
    for (const [n, a] of [['season4', '#season-4&w=68'], ['season4-69', '#season-4&w=69'], ['season16', '#season-16&w=100'], ['brill', '#brill&w=1000&cell=2'], ['mul', '#mul&w=64'], ['season23', '#season-23&w=10&cell=25'], ['nil', '#nil&w=1000&cell=1'], ['at', '#season-4&w=68&cell=16&at=123']]) { await run(`location.hash = '${a}'`); await sleep(1800); await shot(`wall-${n}-${size}`, '.c-bar'); }
    check('wall panel', await run(`!document.querySelector('.c-panel').hidden`), await run(`document.querySelector('.c-panel').innerText`));
    await run(`location.hash = '#el&w=70&cell=16'`); await sleep(1500); await run(`document.querySelector('.c-view').scrollIntoView({ block: 'center' })`); await sleep(300); b = await box('.c-view'); if (mobile) { await touch('touchStart', [[b.x + 8, b.y + 38]]); await touch('touchEnd', []); await sleep(2500); } else { await click(b.x + 8, b.y + 38); await sleep(2000); }
    check('wall clip plays', await run(`document.querySelector('.c-panel video').readyState >= 2`), await run(`document.querySelector('.c-panel').innerText + ' ' + document.querySelector('.c-panel video').src + ' ' + location.hash`)); await shot(`wall-panel-${size}`, '.c-view');
    // Both ways between the pages: the same clip.
    for (const s of ['season-4:123', 'season-10:500', 'april-10:938903', 'brill:37067', 'point:100', 'season-1:7', 'brill-50000:50005']) {
      await open('/wiki/timeline-viewer#at=' + s, '.timeline'); const t = await run(`document.querySelector('.t-panel h3').textContent`), to = await run(`[...document.querySelectorAll('.t-panel a')].find(a => a.textContent.startsWith('On the'))?.getAttribute('href')`);
      if (!to) { console.log('    ', s, t, 'not on the wall'); continue; } await open(to, '.clipwall'); await sleep(1500); const u = await run(`document.querySelector('.c-panel h3').textContent`), back = await run(`[...document.querySelectorAll('.c-panel a')].find(a => a.textContent.startsWith('On the'))?.getAttribute('href')`); check('same clip on both', t === u && back === '/wiki/timeline-viewer#at=' + s, `${t} | ${u} | ${back}`);
    }
  }
  ws.close();
} finally { const gone = new Promise(r => chrome.once('exit', r)); chrome.kill(); await gone; fs.rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); }
console.log(bad, 'problems'); process.exit(bad ? 1 : 0);
