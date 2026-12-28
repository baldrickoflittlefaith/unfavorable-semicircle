const tabs = await (await fetch('http://127.0.0.1:9333/json')).json();
const t = tabs.find(t => t.type === 'page'); console.log(t.url, '|', t.title);
const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
ws.onmessage = async e => { const m = JSON.parse(e.data); (await import('node:fs')).writeFileSync(process.argv[2], Buffer.from(m.result.data, 'base64')); process.exit(); };
ws.send(JSON.stringify({ id: 1, method: 'Page.captureScreenshot', params: { format: 'png' } }));
