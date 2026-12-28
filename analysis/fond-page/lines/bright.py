"""FOND: does the brightness of the pixels of the lines follow the list? Marks in CHECKS.txt. Run from the project folder: python3 analysis/fond-page/lines/bright.py   needs numpy"""
import sys, numpy as np; sys.path.insert(0, "analysis/mnat-repo/solids")
from fond_load import colours
c = colours(); g = c.reshape(-1, 6, 3); full = (g >= 12).all(2); line = (g < 6).any(2) & (g.max(2) >= 20); kind = (g >= 8) @ [1, 2, 4]; B = g.max(2)
rk = lambda x: np.argsort(np.argsort(x)).astype(float); like = lambda a, b: np.corrcoef(rk(a), rk(b))[0, 1]; rng = np.random.default_rng(0)
def pairs(i, j, ka, kb, shift=0): f = np.arange(len(g)); h = (f + shift) % len(g); k = ka[f, i] & kb[h, j]; return B[f, i][k], B[h, j][k], kind[h, j][k]
for n, i, j in (("places 3 and 4 (one corner)", 2, 3), ("places 1 and 6 (one corner)", 0, 5), ("places 4 and 3", 3, 2), ("places 6 and 1", 5, 0)):
    a, b, k = pairs(i, j, full, full); print(f"{n:28s} list and list: {like(a, b):6.3f} of {len(a)} pairs", end=" | list and line: ")
    out = []
    for s in (0, 7, 19, 50):
        a, b, k = pairs(i, j, full, line, s); b = np.concatenate([[0]] + [rk(b[k == q]) / max((k == q).sum(), 1) for q in range(8)])[1:]; a = np.concatenate([a[k == q] for q in range(8)]); out.append((s, round(like(a, b), 3), len(a)))
    print("same square %.3f of %d pairs; squares 7, 19 and 50 later %s" % (out[0][1], out[0][2], [o[1] for o in out[1:]]))
