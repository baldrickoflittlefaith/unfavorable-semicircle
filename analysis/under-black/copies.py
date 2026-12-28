"""Two copies of the same upload, VP8 and H.264: does what lies under black agree? (step 5 of CHECKS.txt; the pairs of BROAD were found later and added)
  python3 analysis/under-black/copies.py SCANFOLDER REMAKEFOLDER SCRATCHFOLDER"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as M
from table import rows, load, name
from under import scan, frames
A = sys.argv[1]; S = sys.argv[3]
def pair(p, q):
    out = []
    for k, t in (("lo_", "under black"), ("hi_", "over white")):
        if k + "m" not in p or k + "m" not in q: continue
        a, b = M.maps(p, k), M.maps(q, k); n = min(len(p["ground"]), len(q["ground"])); s = f"{t}: average maps {M.corr(a[0].ravel(), b[0].ravel()):.2f}, remainders {M.corr(a[2].ravel(), b[2].ravel()):.2f}"
        x, y = M.left(p["ground"][:n], k), M.left(q["ground"][:n], k); w = x[1] & y[1]
        if w.sum() > 100: s += f", ground of {w.sum()} frames black in both {M.corr(x[0][w], y[0][w]):.2f} (shifted by 1 frame {M.corr(x[0][1:][w[1:] & w[:-1]], y[0][:-1][w[1:] & w[:-1]]):.2f})"
        out.append(s)
    return " | ".join(out)
by = {}
for r in rows:
    if r[0].split(",")[0] in ("second channel", "Stabilitory Newing") and "BRILL" not in r[0]:
        z = load(A, r)
        if z is not None: by.setdefault((r[1].rsplit(".", 1)[0] if r[1].startswith("RATE") else r[1].rsplit(".", 1)[0]), {})[str(z["codec"])] = z
for n, d in by.items():
    if len(d) == 2: a, b = d.values(); print(n, "|", pair(a, b), flush=True)
from plant import dots, drawing, encode, gray, R
import plant; W, H = 100, 150; n = W * H
P = drawing(W, H).ravel(); vis = np.kron(R.choice([16, 16, 16, 60, 130, 220], (H // 10, W // 10)), np.ones((10, 10), int)).ravel()
for d in (0, 1, 3):
    y = dots(np.broadcast_to(np.where((vis == 16) & (P > 0), 16 - d, vis).astype(np.uint8)[:, None, None], (n, 50, 50)).copy()); print(f"planted, one level a frame, {d} under black |", pair(scan(encode("t2", y, gray(n), gray(n), 40, "h264")), scan(encode("t2", y, gray(n), gray(n), 40, "chain"))), flush=True)
