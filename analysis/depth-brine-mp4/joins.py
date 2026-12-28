"""Step 2: every slot of every place, read on the grid of its fixed piece. PYTHON -B joins.py WORK > joins.txt"""
from lib import *; WORK = pathlib.Path(sys.argv[1]); C = np.load(WORK/"pieces.npy"); Z = np.load(WORK/"places.npz"); EDGE = int(.010*R)
B2 = {"40-1700": (40, 1700), "200-1700": (200, 1700)}; CB = {b: bp(C, *v) for b, v in B2.items()}
def scores(seg, X):                                                                              # best over +-12 samples; seg has 12 spare samples at both ends; X (k, n)
    n = X.shape[1]; e = np.sqrt((X**2).sum(1)); return np.max([X@seg[d:d+n]/(e*np.linalg.norm(seg[d:d+n])+1e-12) for d in range(25)], 0)
CR = {q: x[:, ::-1].copy() for q, x in CB.items()}; rows = {}
for p in PL:
    a, o0, o1, t0, g = Z[f"{p}/grid"]
    for k, s in SL[p]:
        b = int(round(t0+s*STEP)); u, v = int(max(o0+EDGE, b+N)), int(min(o1-EDGE, b+LEN-N))
        if v-u < .1*R: continue
        for ver in ("webm", "mp4", "webmw", "joined"):
            y = Z[f"{p}/{ver}"]
            for bn, bv in B2.items():
                yb = bp(y, *bv); seg = yb[u-12:v+12]; X = CB[bn][:, u-b:v-b]; sc = scores(seg, X); o = np.argsort(-sc); bk = scores(seg, CR[bn][:, u-b:v-b]).max()
                q = seg[12:-12]; n = len(q); m = sf.next_fast_len(LEN+n); el = {1: 0, -1: 0}    # the same bit of BRINE at every other place of every piece, forwards and backwards
                for w in (1, -1):
                    F = np.conj(sf.rfft(q[::w].copy(), m))
                    for j in range(100):
                        x = CB[bn][j]; c = sf.irfft(sf.rfft(x, m)*F, m)[:LEN-n+1]; e = np.r_[0, np.cumsum(x.astype("f8")**2)]; r = c/np.sqrt((e[n:]-e[:-n])*(q@q)+1e-12)
                        if w == 1 and j == k-1: r[max(0, u-b-300):u-b+300] = 0
                        el[w] = max(el[w], float(r.max()))
                rows[p, k, ver, bn] = (float(sc[k-1]), int((sc > sc[k-1]).sum())+1, [(int(i+1), round(float(sc[i]), 3)) for i in o[:3] if i != k-1][:2], float(bk), el[1], el[-1], (v-u)/R)
for bn in B2:
    print(f"== {bn} Hz.  place piece, seconds heard | version: right piece's likeness (rank of 100); next best; best backwards there; any other place in all pieces, forwards / backwards")
    for p in PL:
        for k, s in SL[p]:
            if (p, k, "webm", bn) not in rows: continue
            print(f"{p} piece {k}, {rows[p, k, 'webm', bn][-1]:.2f} s", "(fixes the grid)" if s == 0 else "")
            for ver in ("webm", "mp4", "webmw", "joined"):
                r = rows[p, k, ver, bn]; nx = r[2][0][1]; ctl = max(r[3:6]); firm = r[1] == 1 and r[0] >= .8 and r[0]-nx >= .2 and r[0] > ctl; print(f"      {ver:7s} {r[0]:.3f} ({r[1]}) | {r[2]} | {r[3]:.3f} | {r[4]:.3f} / {r[5]:.3f} | {'FIRM' if firm else 'not firm'}")
# the end of B3
print("== the start of the slot after piece 64 in B3, as in after64.py (40-1700 Hz, coder's fade done to BRINE); check at slots whose piece is known")
w = np.sin(np.pi/2*(np.arange(1024)+.5)/1024); low = lambda v: (lambda F: np.fft.irfft(np.where(np.fft.rfftfreq(8192, 1/R) > 1700, 0, F))[..., :v.shape[-1]])(np.fft.rfft(v, 8192))
fade = lambda y: np.concatenate([w*(w*y[..., :1024]-w[::-1]*y[..., :1024][..., ::-1]), y[..., 1024:]], -1)
KN = [("B2", 1, 30), ("B2", 2, 97), ("B7", 0, 13), ("B7", 1, 68), ("B8", 0, 39), ("B8", 1, 34), ("B0c", 1, 50), ("B9", 0, 47), ("B3", 1, 38)]
for L in (2000, 2800):
    for ver in ("webm", "mp4", "joined"):
        out = []; good = 0
        for p, s, k in KN:
            a, o0, o1, t0, g = Z[f"{p}/grid"]; b = int(round(t0+s*STEP)); y = low(fade(Z[f"{p}/{ver}"][b:b+L].astype("f8")))/g; D = low(C[:, :L].astype("f8")); r = 1-((D-y)**2).sum(1)/((D**2).sum(1)+y@y); o = np.argsort(-r)
            if p != "B3": good += o[0] == k-1
            else:
                ot = max(float((1-((v-y)**2).sum(1)/((v**2).sum(1)+y@y)).max()) for v in (low(fade(np.lib.stride_tricks.sliding_window_view(c, L)[2000:LEN-L-1100:200].astype("f8"))) for c in C)); out = f"best {[(int(i+1), round(float(r[i]), 3)) for i in o[:3]]}, other places in the pieces {ot:.3f}"
        print(f"   {L} samples, {ver:7s} known slots right first {good} of 8 | B3: {out}; place still on until {(o1-b)/R*1000:.0f} ms after the slot's start")
