"""python read.py SCRATCH : check 1 of CHECKS.txt. Run in the project folder after decode.py. Writes marks.txt (H and L as 0 and 1)."""
import sys, numpy as np
from PIL import Image
S = sys.argv[1]; y = np.load(S + "/harvest.npy").astype(int); z = np.load(S + "/harvest-ends.npz")
F = y.reshape(700, 750, 3); rep = np.arange(8, 750, 15); keep = np.delete(np.arange(750), rep); G = F[:, keep]
print("repeated columns equal to the one before, all 700 rows: %.4f" % (F[:, rep] == F[:, rep - 1]).all(2).mean())
bits = []
for name, r, fr in (("H, row 1", 0, z["first"]), ("L, row 700", 699, z["last"])):
    v = G[r]; print("\n" + name); u, n = np.unique(v[:, 0], return_counts=True); print("  brightness value: how often  ", " ".join(f"{a}:{b}" for a, b in zip(u, n)))
    g = np.diff(u); k = g.argmax(); lo, hi = u[k], u[k + 1]; rng = u[-1] - u[0]; b = v[:, 0] >= hi
    print("  widest empty gap %d to %d = %.2f of the range; lower group %d wide, upper %d wide" % (lo, hi, (hi - lo) / rng, lo - u[0], u[-1] - hi), "| TWO-VALUED:", bool((hi - lo) / rng > .5 and max(lo - u[0], u[-1] - hi) < rng / 4))
    for nm, m in (("lower", ~b), ("upper", b)):
        q = v[m]; print("  %s group: %d marks; middle Y U V" % (nm, m.sum()), np.median(q, 0), "| lowest", q.min(0), "highest", q.max(0))
        Y, U, V = np.median(q, 0); Y = (Y - 16) * 255 / 219; U = (U - 128) * 255 / 224; V = (V - 128) * 255 / 224; print("    as red green blue: %.0f %.0f %.0f" % tuple(np.clip((Y + 1.402 * V, Y - .344 * U - .714 * V, Y + 1.772 * U), 0, 255)))
    mid = (np.median(v[b, 0]) + np.median(v[~b, 0])) / 2; px = fr[keep][:, :2500] > mid; cert = np.where(b, px.mean(1), 1 - px.mean(1)); print("  certainty of a mark: lowest %.4f, middle %.4f; under 0.9: %d" % (cert.min(), np.median(cert), (cert < .9).sum()))
    bits.append(b); print("  neighbouring row, brightest:", G[1 if r == 0 else 698, :, 0].max(), "| changes of value in it:", (np.diff(G[1 if r == 0 else 698, :, 0]) != 0).sum())
open("analysis/harvest-marks/marks.txt", "w").write("\n".join("".join("01"[int(x)] for x in b) for b in bits) + "\n")
d = np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")).astype(int); ok = d[0, :, 3] > 0; db = d[0, :, :3].mean(1) > 128
pure = (d[0, :, :3].max(1) < 13) | (d[0, :, :3].min(1) > 242)
print("\nDEPTH row 1: known %d, the same as H %d" % ((ok).sum(), (db == bits[0])[ok].sum()), "| pure black or white:", (pure & ok).sum())
def markrow(a, need=50):
    """a: n x 3. Two colours, 95% within 12 of one, 40 apart, 20% each, 50 changes."""
    n = len(a); c = a[np.abs(a - np.median(a, 0)).max(1).argmin()]
    best = 0; res = None; u, cnt = np.unique(a // 6, axis=0, return_counts=True); o = cnt.argsort()[::-1][:6]; cand = []
    for i in o:
        p = np.median(a[(a // 6 == u[i]).all(1)], 0); cand.append(np.median(a[np.abs(a - p).max(1) <= 12], 0))
    for i in range(len(cand)):
        for j in range(i):
            if np.abs(cand[i] - cand[j]).max() < 40: continue
            A = np.abs(a - cand[i]).max(1); B = np.abs(a - cand[j]).max(1); s = (np.minimum(A, B) <= 12).mean(); w = (A < B)
            if s > best and .2 <= w.mean() <= .8 and (w[1:] != w[:-1]).sum() >= need: best = s; res = (round(float(s), 3), cand[i].astype(int).tolist(), cand[j].astype(int).tolist(), round(float(w.mean()), 2), int((w[1:] != w[:-1]).sum()))
    return res
rgb = np.delete(np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3), rep, 1).astype(int)
def scan(nm, P, q=.95):
    R = []
    for way, Q in (("row", P), ("column", P.transpose(1, 0, 2))):
        for i in range(len(Q)):
            m = markrow(Q[i], min(50, Q.shape[1] // 14))
            if m and m[0] >= q: R.append((way, i + 1) + m)
    print(nm, P.shape[:2], "mark rows:", len(R)); [print("   ", r) for r in R[:12]]
print("\nMARK ROWS (share in the two colours, the colours, share of the first, changes)"); scan("HARVEST", rgb)
print("  named rows and edges, share in two colours whatever the mark:"); 
for nm, a in [("row %d" % r, rgb[r - 1]) for r in (2, 325, 326, 327, 628, 629, 630, 699)] + [("column 1", rgb[:, 0]), ("column 2", rgb[:, 1]), ("column 699", rgb[:, 698]), ("column 700", rgb[:, 699])]: print("   ", nm, markrow(a, 1), "| different colours (8-level steps)", len(np.unique(a // 8, axis=0)))
r = {n: rgb[n - 1] for n in (325, 326, 628, 629)}
for a, b in ((325, 326), (628, 629), (325, 628), (326, 629), (325, 629), (326, 628)): print("    rows %d and %d, within 12: %.3f" % (a, b, (np.abs(r[a] - r[b]).max(1) <= 12).mean()))
