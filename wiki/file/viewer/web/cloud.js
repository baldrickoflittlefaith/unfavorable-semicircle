// A draggable 3D composite: every pixel of a composite becomes a point at (red, green, blue).
// It also shows models: any other 3D drawing, whose points, lines and filled faces have colours of their own (see tools/model.py).
// Used by the 3D viewer (/3d) and by ::cloud on wiki pages.
//   const c = new Cloud(holder, {embedded: true, onview, onstill}); c.load(rgbBytes); c.set({size: 3, back: 'dark', counts: true, shape: 'cube'});
// For the 3D viewer: c.list(places) gives every point in the order it was sent; c.set({order: {from, until, line, ghost}}) draws a stretch of it, and
// c.set({slab: {axis: [x, y, z], mid, half}}) only a slice. c.pick(x, y) finds the point or face under a press, and c.mark([{at, text}]) names points.
// The three edges that leave the black corner are the axes, named "red 255" and so on. When one of their ends is out of sight, a small set of arrows in the corner shows the directions.
// c.look(yaw, pitch, zoom, [across, up]) aims it; across and up are parts of the shorter side of the picture. c.home is the angle that 0 or Home goes back to.
'use strict';
class Cloud {
  static BACKS = { dark: [.09, .09, .1], grey: [.45, .45, .46], white: [1, 1, 1] };
  static AXES = { red: [255, 96, 88], green: [72, 208, 96], blue: [112, 152, 255] };
  static VIEWS = { corner: [-.62, .42], 'red–green': [0, 0], 'blue–green': [-Math.PI / 2, 0], 'red–blue': [0, Math.PI / 2],   // blue 255, red 255, green 255 nearest
    'corner 0': [Math.PI - .62, .42], 'blue 0': [Math.PI, 0], 'red 0': [Math.PI / 2, 0], 'top 0': [Math.PI, Math.PI / 2], 'green 0': [0, -Math.PI / 2] };   // for things that face the other way
  constructor(holder, { embedded = false, onview = () => {}, onstill = () => {}, onpress = null, onspin = () => {} } = {}) {
    Object.assign(this, { holder, embedded, onview, onstill, onpress, onspin, order: null, slab: null, skin: true, corners: false, axes: true, pan: [0, 0], home: [-.62, .42], name: '', axisLabels: [], compass: null, marks: [], seq: null, turning: false, drops: 0, yaw: -.62, pitch: .42, zoom: 1, size: 2, back: 'dark', counts: false, solid: false, shape: 'cube', fit: false, n: 0, touches: new Map() });
    this.resize = new ResizeObserver(() => this.draw());
    this.start();
  }
  // Browsers allow only about 16 live 3D pictures, so wiki pages stop those that are out of sight and start them again later.
  start() {
    if (this.gl) return;
    const cv = this.canvas = document.createElement('canvas');
    Object.assign(cv, { tabIndex: 0 });
    cv.setAttribute('role', 'img');
    cv.setAttribute('aria-label', `${this.name || '3D picture'}. Drag, or use the arrow keys, to turn it. Shift with the arrow keys moves it. Plus and minus zoom, and 0 goes back.`);
    this.holder.replaceChildren(cv);
    cv.addEventListener('webglcontextlost', () => {   // the browser took it back, usually when the machine is busy: start again shortly
      if (this.canvas !== cv || !this.gl) return;
      this.gl = null; this.resize.unobserve(cv); this.touches.clear();
      const again = Object.assign(document.createElement('button'), { textContent: 'The 3D view stopped. Start it again', onclick: () => { this.drops = 0; this.start(); } });
      this.holder.replaceChildren(again);
      if (++this.drops < 4) setTimeout(() => { if (again.isConnected) this.start(); }, 700 * this.drops);
    });
    this.gl = cv.getContext('webgl', { antialias: true, alpha: false });
    if (!this.gl) { this.holder.innerHTML = '<p style="margin:0;padding:16px">This browser cannot show 3D pictures (WebGL is off).</p>'; return; }
    this.build(); this.listen(cv); this.resize.observe(cv);
    if (this.rgb || this.model) this.upload();
    if (this.turning) this.spin(true);
  }
  stop() {
    if (!this.gl) return this.holder.replaceChildren();
    this.resize.unobserve(this.canvas);
    const g = this.gl; this.gl = null; this.touches.clear();
    g.getExtension('WEBGL_lose_context')?.loseContext();
    this.holder.replaceChildren();   // a stopped picture would show as a white box
  }
  // Turn slowly on its own, once round in about 25 seconds, until told to stop or dragged.
  spin(on) {
    cancelAnimationFrame(this.frame); this.turning = on; if (!on) return;
    let last;
    const step = t => { if (!this.gl) return; this.yaw += Math.min(100, t - (last ?? t)) * .00025; last = t; this.paint(); this.onspin(); this.frame = requestAnimationFrame(step); };
    this.frame = requestAnimationFrame(step);
  }
  still() { if (this.turning) { this.spin(false); this.onstill(); } }
  build() {
    const g = this.gl, shader = (type, text) => { const s = g.createShader(type); g.shaderSource(s, text); g.compileShader(s); if (!g.getShaderParameter(s, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(s)); return s; };
    const p = this.prog = g.createProgram(), slopes = g.getExtension('OES_standard_derivatives');   // for the shading of faces
    g.attachShader(p, shader(g.VERTEX_SHADER, `
      attribute vec3 rgb; attribute vec3 facing; attribute vec3 tint; uniform mediump float own; attribute float many; uniform float solid; varying vec3 col;
      uniform mat3 turn; uniform vec3 mid; uniform vec2 pan; uniform float scale, aspect, size, grow, cylinder; uniform mediump float line; uniform vec4 slab; varying float along; varying vec3 seen;
      vec3 place(vec3 c) {
        if (cylinder < .5) return c - mid;
        float hi = max(c.r, max(c.g, c.b)), lo = min(c.r, min(c.g, c.b)), d = hi - lo, h = 0.;
        if (d > 0.) h = hi == c.r ? (c.g - c.b) / d : hi == c.g ? 2. + (c.b - c.r) / d : 4. + (c.r - c.g) / d;
        h *= 1.0471976;
        return vec3(cos(h) * d * .5, hi - .5, sin(h) * d * .5);
      }
      void main() {
        vec3 v = turn * place(rgb) * scale; seen = v; along = dot(rgb - .5, slab.xyz) - slab.w;
        float w = 3.4 - v.z;
        gl_Position = vec4((v.x * 3. + pan.x * 2. * w) / max(aspect, 1.), (v.y * 3. + pan.y * 2. * w) * min(aspect, 1.), w - .1, w);
        gl_PointSize = max(1., size * (1. + grow * many * 5.) * 3.4 / w);
        col = own > .5 ? tint : rgb;
        if (solid > .5) {   // light it like a surface, from the upper left, brighter when nearer
          vec3 n = turn * (facing * 2. - 1.); float len = length(n);
          n = len > .01 ? n / len : vec3(0., 0., 1.); if (n.z < 0.) n = -n;
          col = vec3(.12 + .8 * max(0., dot(n, normalize(vec3(-.5, .65, .6))))) * clamp(1. + v.z * .3, .5, 1.3);
        }
      }`));
    g.attachShader(p, shader(g.FRAGMENT_SHADER, `${slopes ? '#extension GL_OES_standard_derivatives : enable' : ''}
      #ifdef GL_FRAGMENT_PRECISION_HIGH
      precision highp float;
      #else
      precision mediump float;
      #endif
      varying vec3 col; uniform mediump float line, own; uniform vec3 ink; uniform float round, half_, skin, fade; uniform vec3 behind; varying float along; varying vec3 seen;
      void main() {
        if (abs(along) > half_ || round > .5 && length(gl_PointCoord - .5) > .5) discard;
        vec3 c = line > .5 && own < .5 ? mix(ink, col, .55) : col;
        ${slopes ? `if (skin > .5) {   // each face lit by the way it points, from the upper left; both of its sides alike
          vec3 n = normalize(cross(dFdx(seen), dFdy(seen))); if (n.z < 0.) n = -n;
          c *= (.25 + .85 * max(0., dot(n, normalize(vec3(-.5, .65, .6))))) * clamp(1. + seen.z * .3, .6, 1.25);
        }` : ''}
        gl_FragColor = vec4(mix(behind, c, fade), 1.);
      }`));
    g.linkProgram(p); if (!g.getProgramParameter(p, g.LINK_STATUS)) throw new Error(g.getProgramInfoLog(p)); g.useProgram(p);
    this.at = { facing: g.getAttribLocation(p, 'facing'), rgb: g.getAttribLocation(p, 'rgb'), many: g.getAttribLocation(p, 'many'), tint: g.getAttribLocation(p, 'tint') };
    this.u = Object.fromEntries(['turn', 'mid', 'scale', 'aspect', 'size', 'grow', 'cylinder', 'line', 'ink', 'round', 'solid', 'own', 'slab', 'half_', 'skin', 'fade', 'behind', 'pan'].map(k => [k, g.getUniformLocation(p, k)]));
    const edges = [];
    for (let i = 0; i < 8; i++) for (const b of [1, 2, 4]) if (!(i & b)) for (const c of [i, i | b]) edges.push((c & 1) * 255, (c >> 1 & 1) * 255, (c >> 2 & 1) * 255);
    this.box = this.buffer(new Uint8Array(edges)); this.axisLines = this.buffer(new Uint8Array([0, 0, 0, 255, 0, 0, 0, 0, 0, 0, 255, 0, 0, 0, 0, 0, 0, 255])); this.axisTints = this.buffer(new Uint8Array(['red', 'green', 'blue'].flatMap(k => [...Cloud.AXES[k], ...Cloud.AXES[k]]))); this.points = null; this.normal = null;
    g.enable(g.DEPTH_TEST); g.polygonOffset(1, 1);
  }
  buffer(data, kind = this.gl.ARRAY_BUFFER) { const g = this.gl, b = g.createBuffer(); g.bindBuffer(kind, b); g.bufferData(kind, data, g.STATIC_DRAW); return b; }

  // Numbers as planes() in clouds.py writes them: n rows of so many columns, each number so many bytes, less the one above it, all lowest bytes first.
  static rows(Kind, buf, at, n, columns) {
    const size = Kind.BYTES_PER_ELEMENT, b = new Uint8Array(buf, at, n * columns * size), out = new Kind(n * columns);
    for (let c = 0; c < columns; c++) for (let i = 0, v = 0; i < n; i++) { for (let k = 0; k < size; k++) v += b[(c * size + k) * n + i] << 8 * k; out[i * columns + c] = v |= 0; }
    return out;
  }
  // A .dots file (see clouds.py): each colour once, so a series of 55 million frames is a few hundred thousand dots, with none left out.
  // A .model file (see clouds.py) describes { parts: [{ name, colour, n, lines, tinted, size, hidden, faces }], labels: [{ at: [x, y, z] from 0 to 1, text, part }], box }, then has each part's places (16-bit x y z) and tints (8-bit r g b),
  // and for filled faces, `faces` times four corner numbers (16-bit) and the face's place in the list of all faces (32-bit).
  loadModel(buf) {
    const length = new DataView(buf).getUint32(0, true), m = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, length))), hex = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
    let from = 4 + length;
    this.model = m.parts.map(p => {
      const { n } = p, at = Cloud.rows(Uint16Array, buf, from, n, 3); from += n * 6;
      let tint; if (p.tinted) { tint = Cloud.rows(Uint8Array, buf, from, n, 3); from += n * 3; } else { const c = hex(p.colour); tint = new Uint8Array(n * 3); for (let i = 0; i < tint.length; i++) tint[i] = c[i % 3]; }
      let face, number, skin; if (p.faces) {
        face = Cloud.rows(Uint16Array, buf, from, p.faces, 4); from += p.faces * 8; number = Cloud.rows(Uint32Array, buf, from, p.faces, 1); from += p.faces * 4;
        skin = new Uint16Array(p.faces * 6); for (let i = 0, f = 0, k = 0; i < p.faces; i++, f += 4) { skin[k++] = face[f]; skin[k++] = face[f + 1]; skin[k++] = face[f + 2]; skin[k++] = face[f]; skin[k++] = face[f + 2]; skin[k++] = face[f + 3]; }
      }
      return { ...p, at, tint, face, number, skin, shown: !p.hidden };
    });
    this.faceCount = this.model.reduce((n, p) => n + (p.faces ?? 0), 0); this.seq = this.order = null; this.shape = 'cube';
    this.noBox = m.box === false; this.first = this.sides = null; this.solid = false;
    const lo = [1, 1, 1], hi = [0, 0, 0]; for (const p of this.model) for (let i = 0; i < p.at.length; i++) { const v = p.at[i] / 65535; if (v < lo[i % 3]) lo[i % 3] = v; if (v > hi[i % 3]) hi[i % 3] = v; }
    this.near = { mid: lo.map((l, c) => (l + hi[c]) / 2), span: Math.max(.04, ...lo.map((l, c) => hi[c] - l)) };
    this.n = this.colours = this.model.reduce((n, p) => n + (p.lines ? 0 : p.n), 0); this.rgb = null;
    this.labels = (m.labels ?? []).map(l => ({ ...l, tag: Object.assign(document.createElement('span'), { className: 'tag3d', textContent: l.text }) }));
    for (const l of this.labels) if (l.mid) l.tag.style.transform = 'translate(-50%, -50%)';   // a title over its part, not a word beside a point
    if (this.gl) this.upload();
  }
  part(i, shown) { this.model[i].shown = shown; this.draw(); }

  loadDots(buf, frames) {
    const m = buf.byteLength / 8, rgb = Cloud.rows(Uint8Array, buf, m * 4, m, 3), many = Cloud.rows(Uint8Array, buf, m * 7, m, 1);
    Object.assign(this, { model: null, noBox: false, sides: null, seq: null, order: null, rgb, many, n: frames, first: Cloud.rows(Uint32Array, buf, 0, m, 1), colours: m });
    this.extent();
  }
  load(rgb) {
    this.model = this.seq = this.order = null; this.noBox = false; this.rgb = rgb; this.first = this.sides = null; const n = this.n = rgb.length / 3 | 0;
    // How often each colour occurs, for "bigger dots", and the middle and spread of the colours, for "zoom to the points".
    const key = new Uint32Array(n); for (let i = 0, j = 0; i < n; i++, j += 3) key[i] = rgb[j] << 16 | rgb[j + 1] << 8 | rgb[j + 2];
    const sorted = key.slice().sort(), first = [], runs = [];
    for (let i = 0; i < n;) { let j = i + 1; while (j < n && sorted[j] === sorted[i]) j++; first.push(sorted[i]); runs.push(j - i); i = j; }
    this.colours = first.length;
    let top = 1; for (const r of runs) if (r > top) top = r;
    this.many = new Uint8Array(n);
    if (top > 1) {
      const level = new Map(), k = 255 / Math.log(top);
      first.forEach((c, i) => runs[i] > 1 && level.set(c, Math.round(Math.log(runs[i]) * k)));
      for (let i = 0; i < n; i++) this.many[i] = level.get(key[i]) ?? 0;
    }
    this.extent();
  }
  extent() {
    const rgb = this.rgb, n = rgb.length / 3, lo = [255, 255, 255], hi = [0, 0, 0];
    for (let c = 0; c < 3; c++) {   // ignore the outermost 1 in 500
      const h = new Uint32Array(256); for (let i = c; i < rgb.length; i += 3) h[rgb[i]]++;
      let s = 0; for (lo[c] = 0; (s += h[lo[c]]) <= n / 500 && lo[c] < 255;) lo[c]++;
      s = 0; for (hi[c] = 255; (s += h[hi[c]]) <= n / 500 && hi[c] > 0;) hi[c]--;
    }
    this.near = { mid: lo.map((l, c) => (l + hi[c]) / 510), span: Math.max(.04, ...lo.map((l, c) => (hi[c] - l) / 255)) };
    if (this.gl) this.upload();
  }
  // Which way the surface faces at each dot: the direction in which its neighbours, up to 3 steps away, spread least.
  faces(rgb) {
    if (rgb.BYTES_PER_ELEMENT > 1) rgb = Uint8Array.from(rgb, v => Math.round(v / 257));
    const grid = new Uint8Array(1 << 24), n = rgb.length / 3, out = new Uint8Array(rgb.length), R = 3, done = new Map();
    for (let j = 0; j < rgb.length; j += 3) grid[rgb[j] << 16 | rgb[j + 1] << 8 | rgb[j + 2]] = 1;
    for (let i = 0; i < n; i++) {
      const r = rgb[i * 3], g = rgb[i * 3 + 1], b = rgb[i * 3 + 2], key = r << 16 | g << 8 | b, was = done.get(key); let m = 0, x = 0, y = 0, z = 0, xx = 0, yy = 0, zz = 0, xy = 0, xz = 0, yz = 0;
      if (was !== undefined) { out.copyWithin(i * 3, was * 3, was * 3 + 3); continue; }
      done.set(key, i);
      for (let p = Math.max(-R, -r); p <= R && r + p < 256; p++) for (let q = Math.max(-R, -g); q <= R && g + q < 256; q++) for (let s = Math.max(-R, -b); s <= R && b + s < 256; s++)
        if (grid[r + p << 16 | g + q << 8 | b + s]) { m++; x += p; y += q; z += s; xx += p * p; yy += q * q; zz += s * s; xy += p * q; xz += p * s; yz += q * s; }
      xx -= x * x / m; yy -= y * y / m; zz -= z * z / m; xy -= x * y / m; xz -= x * z / m; yz -= y * z / m;
      const t = xx + yy + zz; let u = .4, v = .5, w = .6;   // power iteration on (t - spread) finds the direction of least spread
      for (let k = 0; k < 14 && t > 0; k++) { const a = t * u - xx * u - xy * v - xz * w, c = t * v - xy * u - yy * v - yz * w, d = t * w - xz * u - yz * v - zz * w, l = Math.hypot(a, c, d) || 1; u = a / l; v = c / l; w = d / l; }
      out[i * 3] = 127.5 + 127 * u; out[i * 3 + 1] = 127.5 + 127 * v; out[i * 3 + 2] = 127.5 + 127 * w;
    }
    return out;
  }
  upload() {
    const old = [this.points, this.level, this.normal, this.listed, this.listNormal, ...(this.held ?? [])]; for (const b of old) if (b) this.gl.deleteBuffer(b);
    this.normal = this.points = this.level = this.listed = this.listNormal = null; this.held = []; this.holder.querySelectorAll('.tag3d').forEach(t => t.remove());
    if (this.model) {
      for (const p of this.model) { p.where = this.buffer(p.at); p.colours = this.buffer(p.tint); this.held.push(p.where, p.colours); if (p.skin) this.held.push(p.wrap = this.buffer(p.skin, this.gl.ELEMENT_ARRAY_BUFFER)); }
      this.holder.append(...this.labels.map(l => l.tag));
    } else { this.points = this.buffer(this.rgb); this.level = this.buffer(this.many); if (this.seq) this.listed = this.buffer(this.seq); }
    if (getComputedStyle(this.holder).position === 'static') this.holder.style.position = 'relative';   // the words are placed in it
    this.holder.append(...this.marks.map(m => m.tag)); this.signs(); this.draw();
  }
  // Every point in the order it was sent, as 8-bit colours or 16-bit places. null goes back to one dot for each colour.
  list(seq) {
    if (seq === this.seq) return;
    if (this.gl) for (const b of [this.listed, this.listNormal]) if (b) this.gl.deleteBuffer(b);
    this.seq = seq; this.listSides = null; this.listNormal = this.listed = null; if (seq && this.gl) this.listed = this.buffer(seq); this.draw();
  }
  mark(marks) {
    for (const m of this.marks) m.tag.remove();
    this.marks = marks.map(m => ({ ...m, tag: Object.assign(document.createElement('span'), { className: 'tag3d mark3d', textContent: m.text }) }));
    this.holder.append(...this.marks.map(m => m.tag)); this.draw();
  }
  // The names of the axes, and the small arrows used when an end of an axis is out of sight.
  signs() {
    this.compass?.remove(); this.compass = null; for (const l of this.axisLabels) l.tag.remove(); this.axisLabels = [];
    if (!this.axes || this.model || this.noBox) return;
    const wheel = this.shape === 'cylinder', css = k => `rgb(${Cloud.AXES[k]})`;
    this.axisLabels = (wheel ? [[[1, 1, 1], 'white'], [[0, 0, 0], 'black'], ...['red', 'green', 'blue'].map((k, i) => [[0, 1, 2].map(c => +(c === i)), k, css(k)])]
      : ['red', 'green', 'blue'].map((k, i) => [[0, 1, 2].map(c => +(c === i)), `${k} 255`, css(k)]))
      .map(([at, text, colour = '#f3f3f1']) => { const tag = Object.assign(document.createElement('span'), { className: 'tag3d', textContent: text }); tag.style.color = colour; tag.style.transform = 'translateY(-50%)'; return { at, text, colour, axis: true, tag }; });
    this.holder.append(...this.axisLabels.map(l => l.tag));
    for (const l of this.axisLabels) l.wide = l.tag.offsetWidth;
    if (wheel) return;
    const svg = (tag, props) => { const e = document.createElementNS('http://www.w3.org/2000/svg', tag); for (const k in props) e.setAttribute(k, props[k]); return e; }, c = this.compass = svg('svg', { viewBox: '-60 -60 120 120', width: 108, height: 108, 'aria-hidden': true });
    Object.assign(c.style, { position: 'absolute', left: '4px', bottom: '4px', pointerEvents: 'none' }); c.append(svg('circle', { r: 58, fill: '#0c0c0cc0' }));
    c.arms = ['red', 'green', 'blue'].map(k => { const line = svg('line', { stroke: css(k), 'stroke-width': 2 }), word = svg('text', { fill: css(k), 'font-size': 14, 'text-anchor': 'middle', 'dominant-baseline': 'central' }); word.textContent = k; c.append(line, word); return { line, word }; });
    this.holder.append(c);
  }
  // Where the ends of the small arrows are, from the middle, in the order red, green, blue.
  arms() { const [cy, sy, cp, sp] = [Math.cos(this.yaw), Math.sin(this.yaw), Math.cos(this.pitch), Math.sin(this.pitch)]; return [[cy, -sp * sy], [0, -cp], [sy, sp * cy]].map(p => p.map(v => v * 32)); }
  // Every word on the picture with its place: { text, x, y, colour, back, ring }. Used for the page and for the saved picture.
  place() {
    const see = this.lens(), W = this.canvas.clientWidth, H = this.canvas.clientHeight, ends = this.axisLabels.map(l => see(...l.at)), out = ([x, y, w]) => w < .2 || x < 0 || y < 0 || x > W || y > H, lost = this.axisLabels.length === 3 && ends.some(out), [mx] = see(.5, .5, .5);
    const list = this.axisLabels.map((l, i) => { const [x, y] = ends[i]; return { l, hidden: lost || out(ends[i]), x: Math.max(2, Math.min(W - l.wide - 2, x < mx - 1 ? x - l.wide - 6 : x + 6)), y: Math.max(12, Math.min(H - 12, y)) }; });
    for (const l of [...(this.model ? this.labels : []), ...this.marks]) { const [x, y, w] = see(...l.at); list.push({ l, hidden: w < .2 || l.part != null && !this.model[l.part].shown, x, y }); }
    return { list, lost };
  }
  // Where a place from 0 to 1 is drawn: [pixels from the left, from the top, distance away]. The same sum as in the shader.
  lens() {
    const fit = this.fit && this.shape === 'cube' && this.near, scale = 1.2 * this.zoom * (fit ? 1 / fit.span : 1), [mx, my, mz] = fit ? fit.mid : [.5, .5, .5], wheel = this.shape === 'cylinder';
    const [cy, sy, cp, sp] = [Math.cos(this.yaw), Math.sin(this.yaw), Math.cos(this.pitch), Math.sin(this.pitch)], W = this.canvas.clientWidth, H = this.canvas.clientHeight, a = W / H, wide = 1.5 * W / Math.max(a, 1), high = 1.5 * H * Math.min(a, 1), side = Math.min(W, H), [px, py] = this.pan;
    return (r, g, b) => {
      let x = r - mx, y = g - my, z = b - mz;
      if (wheel) { const hi = Math.max(r, g, b), d = hi - Math.min(r, g, b); let h = 0; if (d > 0) h = (hi === r ? (g - b) / d : hi === g ? 2 + (b - r) / d : 4 + (r - g) / d) * Math.PI / 3; x = Math.cos(h) * d * .5; y = hi - .5; z = Math.sin(h) * d * .5; }
      x *= scale; y *= scale; z *= scale;
      const w = 3.4 + cp * sy * x - sp * y - cp * cy * z;
      return [W / 2 + side * px + (cy * x + sy * z) * wide / w, H / 2 - side * py - (sp * sy * x + cp * y - sp * cy * z) * high / w, w];
    };
  }
  // The nearest thing drawn under a press: { list: i } or { dot: i } or { part, point: i } or { part, face: i, corner }, each with its place `at`.
  pick(px, py) {
    const see = this.lens(), { slab } = this, inside = (x, y, z) => !slab || Math.abs((x - .5) * slab.axis[0] + (y - .5) * slab.axis[1] + (z - .5) * slab.axis[2] - slab.mid) <= slab.half;
    let best = null, front = 1e9, close = 14;
    const reach = Math.max(4, this.size / 2 + 1), weigh = (places, top, i, make) => {   // a dot under the press wins by being in front; otherwise the nearest one within 14 pixels
      const x = places[i * 3] / top, y = places[i * 3 + 1] / top, z = places[i * 3 + 2] / top, [a, b, w] = see(x, y, z); if (w < .1) return;
      const far = Math.hypot(a - px, b - py); if (far > close || far > reach && front < 1e9 || !inside(x, y, z)) return;
      if (far <= reach) { if (w >= front) return; front = w; } else close = far;
      best = { ...make(i), at: [x, y, z] };
    };
    if (this.model) {
      for (const [k, p] of this.model.entries()) if (p.shown && !p.lines) {
        const [a, z] = this.span(p), top = 65535, P = p.at;
        if (p.face && this.skin) {
          const seen = new Float32Array(p.n * 3); for (let i = 0; i < p.n; i++) seen.set(see(P[i * 3] / top, P[i * 3 + 1] / top, P[i * 3 + 2] / top), i * 3);
          for (let f = a; f < z; f++) for (const [u, v, w] of [[0, 1, 2], [0, 2, 3]]) {
            const A = p.face[f * 4 + u], B = p.face[f * 4 + v], C = p.face[f * 4 + w], ax = seen[A * 3], ay = seen[A * 3 + 1], bx = seen[B * 3] - ax, by = seen[B * 3 + 1] - ay, cx = seen[C * 3] - ax, cy = seen[C * 3 + 1] - ay, d = bx * cy - by * cx; if (!d) continue;
            const s = ((px - ax) * cy - (py - ay) * cx) / d, t = (bx * (py - ay) - by * (px - ax)) / d; if (s < 0 || t < 0 || s + t > 1) continue;
            const depth = seen[A * 3 + 2] * (1 - s - t) + seen[B * 3 + 2] * s + seen[C * 3 + 2] * t; if (depth >= front || depth < .1) continue;
            const spot = [0, 1, 2].map(c => (P[A * 3 + c] * (1 - s - t) + P[B * 3 + c] * s + P[C * 3 + c] * t) / top); if (!inside(...spot)) continue;
            const four = [0, 1, 2, 3].map(c => p.face[f * 4 + c]), gap = i => Math.hypot(seen[i * 3] - px, seen[i * 3 + 1] - py), corner = [0, 1, 2, 3].reduce((m, c) => gap(four[c]) < gap(four[m]) ? c : m, 0);
            front = depth; best = { part: k, face: f, corner, at: [0, 1, 2].map(c => P[four[corner] * 3 + c] / top) };
          }
        } else if (p.face) { for (let i = a * 4; i < z * 4; i++) weigh(P, top, p.face[i], point => ({ part: k, face: i >> 2, corner: i & 3 })); } else for (let i = 0; i < p.n; i++) weigh(P, top, i, point => ({ part: k, point }));
      }
    } else if (this.seq) { const [a, z] = this.order ? [this.order.from, this.order.until] : [0, this.seq.length / 3], top = this.seq.BYTES_PER_ELEMENT > 1 ? 65535 : 255; for (let i = a; i < z; i++) weigh(this.seq, top, i, list => ({ list })); }
    else if (this.rgb) for (let i = 0; i < this.rgb.length / 3; i++) weigh(this.rgb, 255, i, dot => ({ dot }));
    return best;
  }
  // Which faces of a part are in the stretch of the list being shown.
  span(p) {
    if (!p.number || !this.order) return [0, p.faces ?? 0];
    const place = v => { let lo = 0, hi = p.faces; while (lo < hi) { const m = lo + hi >> 1; if (p.number[m] < v) lo = m + 1; else hi = m; } return lo; };
    return [place(this.order.from), place(this.order.until)];
  }
  set(o) { const was = this.shape; Object.assign(this, o); if (this.gl && this.shape !== was) this.signs(); this.draw(); }
  look(yaw, pitch, zoom = this.zoom, pan) {
    const was = this.zoom; this.yaw = yaw; this.pitch = Math.max(-Math.PI / 2, Math.min(Math.PI / 2, pitch)); this.zoom = Math.max(.4, Math.min(40, zoom));
    const far = 1.5 * Math.max(1, this.zoom); this.pan = (pan ?? this.pan.map(v => v * this.zoom / was)).map(v => Math.max(-far, Math.min(far, v)));   // the middle of the view stays in the middle while zooming
    this.draw(); this.onview();
  }
  move(across, down) { const cv = this.canvas, side = Math.min(cv.clientWidth, cv.clientHeight) || 1; this.look(this.yaw, this.pitch, this.zoom, [this.pan[0] + across / side, this.pan[1] - down / side]); }
  draw() { if (!this.queued) { this.queued = true; requestAnimationFrame(() => { this.queued = false; this.paint(); }); } }
  paint() {
    const g = this.gl, cv = this.canvas; if (!g || !cv.clientWidth) return;
    const dpr = Math.min(devicePixelRatio || 1, 2), W = Math.round(cv.clientWidth * dpr), H = Math.round(cv.clientHeight * dpr);
    if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; }
    const back = Cloud.BACKS[this.back], fit = this.fit && this.shape === 'cube' && this.near;
    g.viewport(0, 0, W, H); g.clearColor(...back, 1); g.clear(g.COLOR_BUFFER_BIT | g.DEPTH_BUFFER_BIT);
    const [cy, sy, cp, sp] = [Math.cos(this.yaw), Math.sin(this.yaw), Math.cos(this.pitch), Math.sin(this.pitch)];
    g.uniformMatrix3fv(this.u.turn, false, [cy, sp * sy, -cp * sy, 0, cp, sp, sy, -sp * cy, cp * cy]);
    g.uniform3fv(this.u.mid, fit ? fit.mid : [.5, .5, .5]);
    g.uniform1f(this.u.scale, 1.2 * this.zoom * (fit ? 1 / fit.span : 1));
    g.uniform2fv(this.u.pan, this.pan); g.uniform1f(this.u.aspect, W / H); g.uniform1f(this.u.cylinder, this.shape === 'cylinder' ? 1 : 0);
    const bind = (b, at, size, type = g.UNSIGNED_BYTE) => { g.bindBuffer(g.ARRAY_BUFFER, b); g.enableVertexAttribArray(at); g.vertexAttribPointer(at, size, type, true, 0, 0); };
    const { u, at, slab, order } = this, one = (k, v) => g.uniform1f(u[k], v), off = (...names) => names.forEach(k => g.disableVertexAttribArray(at[k]));
    const faint = on => { one('fade', on ? .2 : 1); if (!on) g.clear(g.DEPTH_BUFFER_BIT); };   // what comes before and after the stretch of the list being shown lies behind it
    const sides = () => bind(this.normal ??= this.buffer(this.sides ??= this.faces(this.rgb)), at.facing, 3);
    g.uniform3fv(u.behind, back); one('own', 0); one('skin', 0); one('fade', 1); one('half_', 9); g.uniform4f(u.slab, 0, 0, 0, 0); if (this.model) one('cylinder', 0);
    off('tint', 'many', 'facing'); g.vertexAttrib1f(at.many, 0); one('solid', 0); one('grow', 0);
    if (this.shape === 'cube' && !this.noBox) {
      one('line', 1); one('round', 0); g.uniform3fv(u.ink, back.map(b => b > .6 ? .55 : b + .3));
      bind(this.box, at.rgb, 3); g.drawArrays(g.LINES, 0, 24);
      if (this.axes && !this.model) { g.depthFunc(g.LEQUAL); one('own', 1); bind(this.axisLines, at.rgb, 3); bind(this.axisTints, at.tint, 3); g.drawArrays(g.LINES, 0, 6); one('own', 0); off('tint'); g.depthFunc(g.LESS); }
    }
    if (slab) { g.uniform4f(u.slab, ...slab.axis, slab.mid); one('half_', slab.half); }
    if (this.model) {
      one('own', 1);
      if (order?.ghost && this.model.some(p => p.skin)) {
        faint(true); one('line', 0); one('round', 0); one('skin', 1);
        for (const p of this.model) if (p.shown && p.skin) { bind(p.where, at.rgb, 3, g.UNSIGNED_SHORT); bind(p.colours, at.tint, 3); g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, p.wrap); g.drawElements(g.TRIANGLES, p.faces * 6, g.UNSIGNED_SHORT, 0); }
        faint(false); one('skin', 0);
      }
      for (const p of this.model) if (p.shown) {
        const px = (p.size ?? 1) * this.size * dpr, [a, z] = this.span(p), skin = p.face && this.skin, dots = !p.face || this.corners || !this.skin;
        bind(p.where, at.rgb, 3, g.UNSIGNED_SHORT); bind(p.colours, at.tint, 3); one('line', p.lines ? 1 : 0); one('size', px);
        if (p.face) {
          g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, p.wrap); one('round', 0); one('skin', 1); g.enable(g.POLYGON_OFFSET_FILL);
          if (skin) g.drawElements(g.TRIANGLES, (z - a) * 6, g.UNSIGNED_SHORT, a * 12);
          one('skin', 0); g.disable(g.POLYGON_OFFSET_FILL);
        }
        one('round', !p.lines && px >= 3 ? 1 : 0);
        if (dots) { if (p.face && order) g.drawElements(g.POINTS, (z - a) * 6, g.UNSIGNED_SHORT, a * 12); else g.drawArrays(p.lines ? g.LINES : g.POINTS, 0, p.n); }
      }
    } else if (this.points) {
      const px = this.size * dpr, all = this.rgb.length / 3;
      one('line', 0); one('size', px); one('grow', this.counts ? 1 : 0); one('round', px >= 3 || this.counts ? 1 : 0);
      if (!this.seq || order?.ghost) {
        bind(this.points, at.rgb, 3); bind(this.level, at.many, 1); one('solid', this.solid ? 1 : 0); if (this.solid) sides();
        const later = this.seq && order.until - order.from >= this.seq.length / 3; if (!later) { if (this.seq) faint(true); g.drawArrays(g.POINTS, 0, all); if (this.seq) faint(false); } off('many', 'facing');
      }
      if (this.seq) {
        const [a, z] = order ? [order.from, order.until] : [0, this.seq.length / 3], wide = this.seq.BYTES_PER_ELEMENT > 1 ? g.UNSIGNED_SHORT : g.UNSIGNED_BYTE;
        bind(this.listed ??= this.buffer(this.seq), at.rgb, 3, wide); one('solid', this.solid ? 1 : 0); one('grow', 0); one('round', px >= 3 ? 1 : 0);
        if (this.solid) bind(this.listNormal ??= this.buffer(this.listSides ??= this.faces(this.seq)), at.facing, 3);
        g.drawArrays(g.POINTS, a, z - a);
        if (order?.line) { one('line', 1); one('round', 0); one('solid', 0); g.uniform3fv(u.ink, back.map(b => b > .6 ? .35 : .85)); g.drawArrays(g.LINE_STRIP, a, z - a); }
      }
    }
    if (this.marks.length > 1) {   // a line between the first two named points, over everything
      const b = this.buffer(new Float32Array(this.marks.slice(0, 2).flatMap(m => m.at))), tone = back[0] > .6 ? 0 : 1; g.enableVertexAttribArray(at.rgb); g.vertexAttribPointer(at.rgb, 3, g.FLOAT, false, 0, 0);
      off('tint', 'facing', 'many'); g.vertexAttrib3f(at.tint, tone, tone, tone); one('own', 1); one('line', 1); one('round', 0); one('solid', 0); one('half_', 9); g.disable(g.DEPTH_TEST); g.drawArrays(g.LINES, 0, 2); g.enable(g.DEPTH_TEST); g.deleteBuffer(b);
    }
    const { list, lost } = this.place();
    for (const { l, hidden, x, y } of list) { l.tag.hidden = hidden; l.tag.style.display = hidden ? 'none' : ''; l.tag.style.left = x + 'px'; l.tag.style.top = y + 'px'; }
    if (this.compass) {
      this.compass.style.display = lost ? '' : 'none';
      if (lost) this.arms().forEach(([x, y], i) => { const { line, word } = this.compass.arms[i], k = 1 + 14 / Math.max(14, Math.hypot(x, y)); line.setAttribute('x2', x); line.setAttribute('y2', y); word.setAttribute('x', x * k); word.setAttribute('y', y * k); });
    }
  }
  listen(cv) {
    const T = this.touches; let moved = 0, sliding = false;
    cv.style.touchAction = this.embedded ? 'pan-y' : 'none';   // on a wiki page, a finger moving up or down still scrolls the page
    cv.onpointerdown = e => { this.still(); cv.setPointerCapture(e.pointerId); T.set(e.pointerId, [e.clientX, e.clientY]); moved = T.size > 1 ? 99 : 0; sliding = e.button > 0 || e.shiftKey; cv.focus({ preventScroll: true }); };
    cv.onpointermove = e => {
      const p = T.get(e.pointerId); if (!p) return;
      if (this.onpress && T.size === 1 && (moved += Math.hypot(e.clientX - p[0], e.clientY - p[1])) < 5) return;   // still a press, not a drag
      if (T.size === 2) {
        const o = [...T].find(([id]) => id !== e.pointerId)[1], gap = q => Math.hypot(q[0] - o[0], q[1] - o[1]) || 1;
        this.look(this.yaw, this.pitch, this.zoom * gap([e.clientX, e.clientY]) / gap(p)); this.move((e.clientX - p[0]) / 2, (e.clientY - p[1]) / 2);
      } else if (sliding) this.move(e.clientX - p[0], e.clientY - p[1]);
      else if (T.size === 1) this.look(this.yaw + (e.clientX - p[0]) * .008, this.pitch + (e.clientY - p[1]) * .008);
      T.set(e.pointerId, [e.clientX, e.clientY]);
    };
    cv.onpointercancel = e => T.delete(e.pointerId);
    cv.onpointerup = e => { const b = cv.getBoundingClientRect(), one = T.size === 1 && T.has(e.pointerId); T.delete(e.pointerId); if (one && moved < 5 && !sliding) this.onpress?.(e.clientX - b.left, e.clientY - b.top, e); };
    cv.oncontextmenu = e => e.preventDefault();   // the right button moves the picture
    cv.addEventListener('wheel', e => {
      if (this.embedded && !e.ctrlKey && document.activeElement !== cv) return;   // don't trap someone who is scrolling past
      e.preventDefault(); this.look(this.yaw, this.pitch, this.zoom * Math.exp(-e.deltaY * (e.deltaMode ? 24 : 1) * (e.ctrlKey ? .01 : .0015)));
    }, { passive: false });
    cv.onkeydown = e => {
      const k = { ArrowLeft: [-.1, 0, 1], ArrowRight: [.1, 0, 1], ArrowUp: [0, -.1, 1], ArrowDown: [0, .1, 1], '+': [0, 0, 1.2], '=': [0, 0, 1.2], '-': [0, 0, 1 / 1.2] }[e.key];
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      if (e.key === '0' || e.key === 'Home') { e.preventDefault(); this.still(); return this.look(...this.home, 1, [0, 0]); }
      if (k?.[2] === 1 && e.shiftKey) { e.preventDefault(); this.still(); return this.move(k[0] * 300, k[1] * 300); }
      if (k) { e.preventDefault(); this.still(); this.look(this.yaw + k[0], this.pitch + k[1], this.zoom * k[2]); }
    };
  }
  // The picture with the words that lie on it.
  shot() {
    this.paint(); const out = document.createElement('canvas'), W = out.width = this.canvas.width, H = out.height = this.canvas.height, c = out.getContext('2d'), k = W / this.canvas.clientWidth; c.drawImage(this.canvas, 0, 0); c.scale(k, k);
    c.font = '14px system-ui, sans-serif'; c.textBaseline = 'middle'; const { list, lost } = this.place();
    for (const { l, hidden, x, y } of list) if (!hidden) {
      const mark = this.marks.includes(l), left = l.axis ? x + 5 : l.mid ? x - c.measureText(l.text).width / 2 : x + 15; c.fillStyle = '#0c0c0cc0'; c.fillRect(left - 5, y - 10, c.measureText(l.text).width + 10, 20); c.fillStyle = l.colour ?? '#f3f3f1'; c.fillText(l.text, left, y);
      if (mark) for (const [wide, tone] of [[4, '#000'], [2, '#fff']]) { c.lineWidth = wide; c.strokeStyle = tone; c.beginPath(); c.arc(x, y, 6, 0, 7); c.stroke(); }
    }
    if (lost) { c.translate(58, H / k - 58); c.fillStyle = '#0c0c0cc0'; c.beginPath(); c.arc(0, 0, 52, 0, 7); c.fill(); c.textAlign = 'center'; c.lineWidth = 2; c.scale(.9, .9);
      this.arms().forEach(([x, y], i) => { const name = ['red', 'green', 'blue'][i], f = 1 + 14 / Math.max(14, Math.hypot(x, y)); c.strokeStyle = c.fillStyle = `rgb(${Cloud.AXES[name]})`; c.beginPath(); c.moveTo(0, 0); c.lineTo(x, y); c.stroke(); c.fillText(name, x * f, y * f); }); }
    return out;
  }
  static save(canvas, name) { canvas.toBlob(b => { const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(b), download: name }); a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000); }); }
  png(name) { Cloud.save(this.shot(), name); }

  // The pixels of any picture, left to right then top to bottom. See-through pixels are skipped. Very large pictures are thinned evenly.
  static async picture(source, most = 4e6) {
    const bmp = await createImageBitmap(source instanceof Blob ? source : await (await fetch(source)).blob(), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' });
    const cv = document.createElement('canvas'); cv.width = bmp.width; cv.height = bmp.height;
    const c = cv.getContext('2d', { willReadFrequently: true }); c.drawImage(bmp, 0, 0);
    const d = c.getImageData(0, 0, bmp.width, bmp.height).data, step = Math.max(1, Math.ceil(d.length / 4 / most)), out = new Uint8Array(Math.ceil(d.length / 4 / step) * 3); let n = 0;
    for (let i = 0; i < d.length; i += 4 * step) if (d[i + 3] > 127) { out[n++] = d[i]; out[n++] = d[i + 1]; out[n++] = d[i + 2]; }
    return { rgb: out.slice(0, n), width: bmp.width, height: bmp.height, step };
  }
}
