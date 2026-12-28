"""Added to step 2: do quiet stretches of the right piece score as the four weak ends do, and does the grid come out by itself? PYTHON -B quiet.py WORK > quiet.txt"""
from lib import *; WORK = pathlib.Path(sys.argv[1]); C = np.load(WORK/"pieces.npy"); Z = np.load(WORK/"places.npz"); EDGE = 441; A = bp(C, 200, 1700); B = bp(C, 40, 1700)
WEAK = [("B3", 56), ("B2", 18), ("B2", 97), ("B8", 76)]
def slot(p, k, s): a, o0, o1, t0, g = Z[f"{p}/grid"]; b = int(round(t0+s*STEP)); return b, int(max(o0+EDGE, b+N)), int(min(o1-EDGE, b+LEN-N))
for p, k in WEAK:
    s = dict(SL[p])[k]; b, u, v = slot(p, k, s); n = v-u; lv = db((A[k-1, u-b:v-b]**2).mean()); y = bp(Z[f"{p}/joined"], 200, 1700); mine = like(y[u:v], A[k-1, u-b:v-b]); r = []; loud = db((A**2).mean())
    for q in PL:
        yq = bp(Z[f"{q}/joined"], 200, 1700)
        for k2, s2 in SL[q]:
            if (q, k2) in WEAK: continue
            b2, u2, v2 = slot(q, k2, s2)
            for i in range(u2, v2-n, 1102):
                x = A[k2-1, i-b2:i-b2+n]
                if abs(db((x**2).mean())-lv) < 2: r.append(like(yq[i:i+n], x))
    r = np.array(r); print(f"{p} piece {k}, {n/R:.2f} s, hum removed: level {lv-loud:.0f} dB against the average piece, likeness {mine:.3f} | {len(r)} stretches of certain slots as quiet:", f"5% {np.quantile(r, .05):.3f}, middle {np.median(r):.3f}, 95% {np.quantile(r, .95):.3f}; {'inside' if np.quantile(r, .05) <= mine <= np.quantile(r, .95) else 'above' if mine > np.quantile(r, .95) else 'below'}" if len(r) else "none")
for p in PL:
    for k, s in SL[p]:
        b, u, v = slot(p, k, s); n = v-u
        if n < .1*R: continue
        q = bp(Z[f"{p}/joined"], 40, 1700)[u:v]; o = []
        for j in range(100): i, l = slide(B[j], q, 40, 1700); o.append((l, j+1, i-(u-b)))
        o.sort(reverse=True); a, o0, o1, t0, g = Z[f"{p}/grid"]; print(f"{p} slot of {k}, {n/R:.2f} s, no grid given: best piece {o[0][1]} ({o[0][0]:.3f}), {o[0][2]-(b-t0-s*STEP)*-1:+.2f} samples from the grid; next piece {o[1][1]} ({o[1][0]:.3f})")
