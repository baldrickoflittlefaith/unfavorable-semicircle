"""CLEAN: 32,771 colours a video (set.npz) or 32,768 (picture of the wiki page)? Later addition 1.   PY -B analysis/leaning/clean.py GALLERY.npz > analysis/leaning/clean.txt"""
import sys, numpy as np
Z = np.load("analysis/shared-sources/set.npz")["CLEAN"].astype(np.float32); G = np.load(sys.argv[1])["CLEAN"].astype(np.float32); D = range(-8, 9)
def fill(a):
    a = a.reshape(-1, 3).copy(); i = np.maximum.accumulate(np.where(a[:, 0] >= 0, np.arange(len(a)), 0)); return a[i].reshape(512, 512, 3)
def curve(a, y):
    "likeness of the steps in rows y-4..y-1 and y..y+3, the lower moved"
    d = np.diff(a.mean(2), axis=1); d3 = np.concatenate([d[..., None], np.diff(a, axis=1)], 2); u, v = d3[y - 4:y].mean(0), d3[y:y + 4].mean(0); o = []
    for e in D: p, q = u[max(0, -e):511 - max(0, e)], v[max(0, e):511 + min(0, e)]; o.append(np.corrcoef(p.ravel(), q.ravel())[0, 1])
    return np.array(o)
for n, a in (("set.npz, 32,771 a video", fill(Z)), ("wiki page, 32,768 a video", G)):
    J = [64 * k for k in range(1, 8)]; j = np.array([curve(a, y) for y in J]); r = np.array([curve(a, y) for y in range(8, 512, 8) if y not in J]); b = j.argmax(1) - 8; c = r.argmax(1) - 8
    print(n, "| best shift at the 7 joins", b.tolist(), "| mean curve -8 to 8", j.mean(0).round(2).tolist(), "peak", int(j.mean(0).argmax()) - 8, "| other cuts at 0:", int((c == 0).sum()), "of", len(c), "peak", int(r.mean(0).argmax()) - 8)
print("frames:")
for i in range(8): v = np.fromfile(f"viewer/composites/series/clean-{i}.rgb", np.uint8).reshape(-1, 3); print(i, len(v), "first", v[:4].tolist(), "last", v[-7:].tolist())
