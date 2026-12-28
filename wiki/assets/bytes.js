// "::bytes Moon, 42" on a page: type a word, see its bytes as steps of a sound wave and as greys, and hear them. A long text scrolls sideways in its box. The page's own text is
// complete without this file. Nothing is sent anywhere: the sound is calculated here.
'use strict';
for (const box of document.querySelectorAll('.bytes')) {
  const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
  const num = (n, d = 2) => n.toFixed(d).replace('-', '−'), height = b => (b - 128) / 128, MOST = 24, RATE = 48000, LEFT = 74;
  const INK = '#f3f3f1', DIM = '#a5a5a2', LINE = '#343437', BLUE = '#5aa9ff', MARK = '#e76624';
  let list = [], chars = [], speed = 100, playing;
  const word = el('input', { type: 'text', value: box.dataset.word, maxLength: MOST, autocomplete: 'off', spellcheck: false }), said = el('p', { className: 'by-say' }), cv = el('canvas'), view = el('div', { className: 'by-view', tabIndex: 0 }, cv);
  view.setAttribute('role', 'group'); view.setAttribute('aria-label', 'The bytes of the text, one column each');
  said.setAttribute('aria-live', 'polite'); cv.setAttribute('role', 'img');
  const speeds = [100, 300, 8000].map(v => el('button', { type: 'button', textContent: v.toLocaleString('en-GB'), onclick() { speed = v; stop(); show(); } }));
  const examples = el('div', { className: 'by-row' }, ...[box.dataset.word, 'THERE IS ALWAYS MORE', '♐ Moon'].map(v => el('button', { type: 'button', textContent: v, onclick() { word.value = v; stop(); show(); } }))); examples.setAttribute('role', 'group'); examples.setAttribute('aria-label', 'Examples');
  const group = el('div', { className: 'by-row' }, ...speeds); group.setAttribute('role', 'group'); group.setAttribute('aria-label', 'Characters a second');
  const play = el('button', { type: 'button', onclick: () => playing ? stop() : start() });
  const stop = () => { playing?.close(); playing = null; play.textContent = 'Play for two seconds'; };
  function start() {
    // The word is repeated. Its average is taken off, so that the loudspeaker does not click at the start and the end.
    const x = playing = new AudioContext({ sampleRate: RATE }), n = RATE * 2, b = x.createBuffer(1, n, RATE), out = b.getChannelData(0), mean = list.reduce((a, v) => a + height(v), 0) / list.length;
    for (let i = 0; i < n; i++) out[i] = (height(list[Math.floor(i * speed / RATE) % list.length]) - mean) * .3 * Math.min(1, i / 500, (n - i) / 500);
    const q = x.createBufferSource(); q.buffer = b; q.connect(x.destination); q.onended = () => { if (playing === x) stop(); }; q.start(); play.textContent = 'Stop';
  }
  function draw() {
    const room = view.was = view.clientWidth; if (!room) return; const h = 338, k = Math.min(devicePixelRatio || 1, 2), n = list.length, u = Math.max(42, Math.min(56, (room - LEFT) / n)), w = Math.max(room, LEFT + n * u), Y = b => 176 - b / 255 * 160;
    cv.width = w * k; cv.height = h * k; cv.style.width = w + 'px'; const c = cv.getContext('2d'); c.scale(k, k); c.textBaseline = 'middle'; c.font = '13px system-ui, sans-serif';
    c.strokeStyle = LINE; c.fillStyle = DIM; c.textAlign = 'right'; for (const [b, t] of [[255, '1'], [128, '0'], [0, '−1']]) { c.fillText(t, LEFT - 8, Y(b)); c.beginPath(); c.moveTo(LEFT, Y(b)); c.lineTo(w, Y(b)); c.stroke(); }
    c.textAlign = 'left'; for (const [t, y] of [['Height', 16], ['Place', 200], ['Character', 224], ['Byte', 252], ['Height', 276], ['Gray', 312]]) c.fillText(t, 0, y);
    c.strokeStyle = BLUE; c.lineWidth = 3; c.beginPath(); list.forEach((b, i) => { c.lineTo(LEFT + i * u, Y(b)); c.lineTo(LEFT + (i + 1) * u, Y(b)); }); c.stroke(); c.textAlign = 'center';
    list.forEach((b, i) => { const x = LEFT + (i + .5) * u; c.fillStyle = DIM; c.fillText(i, x, 200); c.fillText(num(height(b)), x, 276); c.fillStyle = INK; c.fillText(b, x, 252); c.fillStyle = `rgb(${b},${b},${b})`; c.fillRect(LEFT + i * u, 294, u + .5, 36); });
    // A character stored as several bytes stands once above all of them, with a line that joins them.
    for (const { text, at, long } of chars) { const x = LEFT + (at + long / 2) * u; c.font = '17px ui-monospace, monospace'; c.fillStyle = long > 1 ? MARK : INK; c.fillText(text === ' ' ? '␣' : text, x, 223); if (long > 1) c.fillRect(LEFT + at * u + 4, 237, long * u - 8, 2); }
  }
  function show() {
    list = []; chars = []; for (const text of word.value) { const b = new TextEncoder().encode(text); chars.push({ text, at: list.length, long: b.length }); list.push(...b); } play.disabled = !list.length; for (const b of examples.children) b.setAttribute('aria-pressed', b.textContent === word.value); speeds.forEach((b, i) => b.setAttribute('aria-pressed', [100, 300, 8000][i] === speed));
    const low = list.length ? Math.min(...list) : 0, high = list.length ? Math.max(...list) : 0, ms = list.length / speed * 1000;
    said.textContent = list.length ? `${list.length} byte${list.length > 1 ? 's' : ''}, played in ${ms < 10 ? num(ms, 1) : num(ms, 0)} thousandths of a second. Height = (byte − 128) ÷ 128. Heights from ${num(height(low))} to ${num(height(high))}. ${high > 127 ? (low > 127 ? 'All' : 'Some') + ' lie above the middle: the text has a character outside plain ASCII, which is stored as several bytes of 128 or more and marked in orange.' : 'All lie below the middle, 0.'}` : 'Type a word.';
    cv.setAttribute('aria-label', `The bytes ${list.join(', ')} of the text ${word.value} as heights of a wave and as grays`); draw();
  }
  word.oninput = () => { stop(); show(); };
  new ResizeObserver(() => { if (view.clientWidth !== view.was) draw(); }).observe(view);
  box.append(el('label', {}, `Text, at most ${MOST} characters`, word), examples, view, said, el('p', { className: 'by-name', textContent: 'Characters a second' }), group, play); stop(); show();
}
