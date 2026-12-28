"""Rival check of test 5.   WORK=.. python -B inside.py > inside.txt"""
import os, numpy as np, voices; from pathlib import Path
W = Path(os.environ["WORK"]); A = voices.load(W / "notes-16-0.40.tsv"); B = voices.load(W / "with-16-RATE.tsv"); _, mem = voices.voices(W / "notes-16-0.40.tsv"); R = []; O = []
def dist(N, i, j, d, p):                         # distances of j after i near d, same pitch as when learned
    o = [u - t for t, s in N.get(i, ()) for u, q in N.get(j, ()) if s == 0 and q - s == p and abs(u - t - d) < .025 + .02 * abs(d)]; return np.array(o)
for r, m in mem.items():
    for x in range(len(m)):
        for y in range(x + 1, len(m)):
            (i, di, pi), (j, dj, pj) = m[x], m[y]; d = dj - di
            if not .05 < abs(d) < .7: continue
            a = dist(A, i, j, d, pj - pi); b = dist(B, i, j, d * 1.138, pj - pi)
            if len(a) >= 5 and len(b) >= 5:
                q = np.median(b) / np.median(a); e = q * np.hypot(1.25 * a.std() / len(a) ** .5 / abs(np.median(a)), 1.25 * b.std() / len(b) ** .5 / abs(np.median(b))); R.append((q, max(e, 1 / 6000 / abs(d)))); print("%s to %s: %.4f s in 16 (%d, spread %.1f ms), %.4f s in RATE (%d, spread %.1f ms): ratio %.4f +- %.4f" % (i, j, np.median(a), len(a), 1000 * a.std(), np.median(b), len(b), 1000 * b.std(), q, e))
R = np.array(R); w = 1 / R[:, 1] ** 2; print("weighted ratio inside the sounds %.4f +- %.4f; median %.4f; pitch factor 1.1320, factor between the notes 1.1440" % ((R[:, 0] * w).sum() / w.sum(), w.sum() ** -.5, np.median(R[:, 0])))
