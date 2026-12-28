"""Step 3: all 100 pieces at every shift with 0.2 s or more in common, over each BRINE place and 574016; hum removed; control backwards. PYTHON -B slide.py WORK > slide.txt"""
from lib import *; WORK = pathlib.Path(sys.argv[1]); C = np.load(WORK/"pieces.npy"); Z = np.load(WORK/"places.npz"); EDGE = 441; CL = ((.2, .4), (.4, .8), (.8, 1.5), (1.5, 9)); known = sorted({k for v in SL.values() for k, _ in v}|{36, 45, 51, 52, 95, 26, 71, 48, 6, 1})
lo, hi = (200, 1700); X = bp(C, lo, hi)[:, N:-N].astype("f8"); n = X.shape[1]
S = {}
for p in PL: a, o0, o1, t0, g = Z[f"{p}/grid"]; o0, o1 = int(o0+EDGE), int(o1-EDGE); S[p] = (bp(Z[f"{p}/joined"], lo, hi)[o0:o1], {k: t0+s*STEP+N-o0 for k, s in SL[p]})
t = load(T5).mean(0)[int(.02*R):int(21.2*R)]; o = {}; bt = bp(t, lo, hi); S["574016"] = (bt, {}); from_grid = {}
res = []
for p, (y, sl) in S.items():
    y = y.astype("f8"); m = len(y); L = sf.next_fast_len(m+n); Fy = sf.rfft(y, L); ey = np.r_[0, np.cumsum(y**2)]
    sh = np.arange(-(n-1), m); u, v = np.maximum(sh, 0), np.minimum(sh+n, m); com = (v-u)/R; Ey = ey[v]-ey[u]
    for w in (1, -1):
        for j in range(100):
            x = X[j][::w]; c = sf.irfft(Fy*np.conj(sf.rfft(x, L)), L); c = np.r_[c[L-(n-1):], c[:m]]; ex = np.r_[0, np.cumsum(x**2)]; r = c/np.sqrt(Ey*(ex[v-sh]-ex[u-sh])+1e-12)
            r[(com < .2)] = 0
            for a, b in CL:
                k = (com >= a) & (com < b)
                if not k.any(): continue
                q = np.where(k, r, 0); i = int(q.argmax()); at = sl.get(j+1); res.append((p, w, j+1, (a, b), float(q[i]), sh[i], com[i], at is not None and abs(sh[i]-at) < 30))
for c in CL:
    bk = [r for r in res if r[1] == -1 and r[3] == c]; B = max(bk, key=lambda r: r[4]); fw = [r for r in res if r[1] == 1 and r[3] == c]; un = sorted([r for r in fw if r[2] not in known], key=lambda r: -r[4]); kn = sorted([r for r in fw if r[2] in known], key=lambda r: -r[4])
    print(f"== {c[0]} to {c[1]} s in common: best backwards of {len(bk)}: {B[4]:.3f} (piece {B[2]}, {B[0]})"); print("   73 unplaced, best:", "; ".join(f"{r[2]} in {r[0]} {r[4]:.3f} ({r[6]:.2f} s)" for r in un[:6]), "| above every backwards score and 0.80:", [(r[2], r[0], round(r[4], 3)) for r in un if r[4] > max(B[4], .8)])
    print("   27 placed, above every backwards score and 0.80:", [(r[2], r[0], round(r[4], 3), "at its slot" if r[7] else "") for r in kn if r[4] > max(B[4], .8)])
print("== unplaced pieces against each place, best of all shifts (score, piece, s in common), and best backwards there")
for p in S:
    f = max((r for r in res if r[0] == p and r[1] == 1 and r[2] not in known), key=lambda r: r[4]); b = max((r for r in res if r[0] == p and r[1] == -1), key=lambda r: r[4]); print(f"   {p:7s} {f[4]:.3f} piece {f[2]} ({f[6]:.2f} s) | {b[4]:.3f} piece {b[2]} ({b[6]:.2f} s)")
