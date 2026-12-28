"""HARVEST's sentence drawn by Java 2D. python -B analysis/golden-line/java.py"""
import sys, subprocess, tempfile; sys.path.insert(0, 'analysis/golden-line')
from ways2 import *
def java(rows):
    f = tempfile.NamedTemporaryFile(); subprocess.run(['java', '-Djava.awt.headless=true', '-Xmx1g', 'analysis/golden-line/J.java', f.name], input='\n'.join('\t'.join(map(str, r)) for r in rows), text=True, check=True)
    b = open(f.name, 'rb').read(); i = 0; out = []
    while i < len(b): w = int.from_bytes(b[i:i + 4], 'big'); out.append((np.frombuffer(b, np.uint8, 40 * (w + 60), i + 4).reshape(40, w + 60).astype(int), w)); i += 4 + 40 * (w + 60)
    return out
if __name__ == '__main__':
    T, S = harvest()
    for p in (FONTS[0], FONTS[6]):
        R = []; rows = [(p, s, k, S) for s in range(4, 9) for k in (0, 1)]
        for (_, s, k, _), (g, w) in zip(rows, java(rows)):
            if not 295 <= w <= 350: continue
            for thr in (0, 1, 3, 10, 30, 60, 110, 160):
                o = outline(np.pad(g > thr, ((0, 0), (0, 40)))).astype(float); at = [(y, x) for y in range(-10, 5) for x in range(-6, 7)]; at = [z for z in at if 0 <= 14 + z[0]]
                q = unit(np.array([o[14 + y:26 + y, 20 + x:342 + x] for y, x in at])).reshape(len(at), -1) @ T; i = q.argmax(); R.append((round(float(q[i]), 3), s, w, 'smooth' if k else 'hard', thr) + at[i])
        R.sort(reverse=True); print(os.path.basename(p), 'Java', R[:4])
