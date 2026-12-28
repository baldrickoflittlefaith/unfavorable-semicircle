"""Added to step 3: each shift that passed, beside the piece known to be there, over the same samples. PYTHON -B passes.py WORK > passes.txt"""
import re; from lib import *; WORK = pathlib.Path(sys.argv[1]); C = np.load(WORK/"pieces.npy"); Z = np.load(WORK/"places.npz"); Q = [(bp(C, *b), b) for b in ((200, 1700), (40, 1700))]; EDGE = 441
known = sorted({k for v in SL.values() for k, _ in v}|{36, 45, 51, 52, 95, 26, 71, 48, 6, 1}); t = load(T5).mean(0); RUN = [36, 45, 51, 52, 95, 26, 71, 48, 6]
tl = bp(t, 40, 1700); T0 = {k: slide(tl, Q[1][0][k-1][N:-N])[0]-N for k in RUN}; T0[1] = T0[6]+STEP; n = LEN; bad = []; rows = []
for p in [*PL, "574016"]:
    if p == "574016": Y = [tl*0+bp(t, *b) for _, b in Q]; lo, hi, sl = int(.02*R), int(21.2*R), T0
    else: a, o0, o1, t0, g = Z[f"{p}/grid"]; Y = [bp(Z[f"{p}/joined"], *b) for _, b in Q]; lo, hi, sl = int(o0+EDGE), int(o1-EDGE), {k: t0+s*STEP for k, s in SL[p]}
    y = Y[0].astype("f8"); e = np.r_[0, np.cumsum(y**2)]; seen = []
    for j in range(100):
        x = Q[0][0][j][N:-N].astype("f8"); ex = np.r_[0, np.cumsum(x**2)]; m = len(x); s = np.arange(lo-m+int(.2*R), hi-int(.2*R)); u, v = np.maximum(s, lo), np.minimum(s+m, hi); L = sf.next_fast_len(len(y)+m); c = sf.irfft(sf.rfft(y, L)*np.conj(sf.rfft(x, L)), L)
        seg = np.where((np.arange(L) >= lo) & (np.arange(L) < hi), np.r_[y, np.zeros(L-len(y))], 0); c = sf.irfft(sf.rfft(seg)*np.conj(sf.rfft(x, L)), L); r = c[s % L]/np.sqrt((e[v]-e[u])*(ex[v-s]-ex[u-s])+1e-12)
        if j+1 in sl: r[np.abs(s-N-sl[j+1]) < 400] = 0
        i = int(r.argmax()); rows.append((float(r[i]), j+1, p, int(s[i]), int(u[i]), int(v[i])))
        if r[i] < .8 : continue
        o = []
        for b in (0, 1):
            f = lambda k, st: (Y[b][max(u[i], int(round(st))+N):min(v[i], int(round(st))+LEN-N)], Q[b][0][k-1][max(u[i], int(round(st))+N)-int(round(st)):min(v[i], int(round(st))+LEN-N)-int(round(st))]); full = like(Y[b][u[i]:v[i]], Q[b][0][j][N:-N][u[i]-s[i]:v[i]-s[i]]); ks = []
            for k, st in sl.items():
                q, w = f(k, st)
                if len(q) > .1*R: z = Q[b][0][j][N:-N][max(u[i], int(round(st))+N)-s[i]:][:len(q)]; ks.append((k, round(len(q)/R, 2), round(like(q, w), 3), round(like(q, z), 3)))
            o.append((full, ks))
        same = bool(o[1][1]) and all(kk[3] >= kk[2]-.05 for f_, ks in o for kk in ks); print(f"piece {j+1} in {p}, {(v[i]-u[i])/R:.2f} s in common: hum removed {o[0][0]:.3f}, with hum {o[1][0]:.3f} | part by part (known piece, s, its likeness, this one's), hum removed {o[0][1]}; with hum {o[1][1]} | {'SAME SOUND' if same else 'another, similar event'}", "" if j+1 not in known else "(a placed piece)")
f = lambda q: np.sort([r[0] for r in rows if q(r[1])])[::-1]; a, b = f(lambda k: k not in known), f(lambda k: k in known); print(f"best shift per place off the known slots: 73 unplaced, middle {np.median(a):.3f}, highest {a[0]:.3f}, 0.80 or more {np.mean(a >= .8):.1%}; 27 placed (certainly wrong there), middle {np.median(b):.3f}, highest {b[0]:.3f}, 0.80 or more {np.mean(b >= .8):.1%}")
