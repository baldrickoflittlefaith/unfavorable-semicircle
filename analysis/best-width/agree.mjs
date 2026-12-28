// Do the browser's calculation and tools/best_width.py agree? Takes the part between two marks out of viewer/web/index.html and runs it here.
// Run from the project folder:  nice node analysis/best-width/agree.mjs LIST.tsv OUT.tsv   (LIST: name, new frames in 30 or 0, files; written by everything.py, which also has Python's answers)
import fs from 'fs';
const page = fs.readFileSync(process.env.FINDER ?? 'viewer/web/index.html', 'utf8'), a = page.indexOf('// ---- The best row length'), b = page.indexOf('// ---- End of the calculation');
const finder = new Function(page.slice(a, b) + '; return finder;')();
const out = [];
for (const line of fs.readFileSync(process.argv[2], 'utf8').trim().split('\n')) {
  const [name, , ...files] = line.split('\t'), parts = files.map(f => new Uint8Array(fs.readFileSync(f))), rgb = new Uint8Array(parts.reduce((s, p) => s + p.length, 0));
  let at = 0; for (const p of parts) { rgb.set(p, at); at += p.length; }
  const start = performance.now(), work = finder.run(rgb, parts.map(p => p.length / 3)); let longest = 0, last = start, step;
  while (!(step = work.next()).done) { const now = performance.now(); longest = Math.max(longest, now - last); last = now; }
  const r = step.value, s = r.slip;
  out.push([name, r.width?.toFixed(4) ?? '-', r.word, (r.score ?? 0).toFixed(2), (r.control ?? 0).toFixed(2), s ? `${s.row.toFixed(3)} ${s.late} ${s.score.toFixed(1)}` : '-', ((performance.now() - start) / 1000).toFixed(1), longest.toFixed(0)].join('\t'));
  console.log(out.at(-1));
}
if (process.argv[3]) fs.writeFileSync(process.argv[3], out.join('\n') + '\n');
