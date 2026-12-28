"""Step 1: WebM and MP4 of BRINE joined into one clean sound. ORDER=... PYTHON -B joined.py WORK > joined.txt      writes WORK/places.npz (all versions, the grid) and weights
Each place is weighted with numbers learnt from the OTHER BRINE videos only."""
from lib import *; WORK = pathlib.Path(sys.argv[1]); PAD = 12*R; NB = 24; EDGE = int(.010*R); LV = 3
BANDS = ((40, 300), (300, 800), (800, 1700), (1700, 4000), (40, 1700), (200, 1700))
def fit(A, B, k): return np.array([(A[k][:, a:b]*B[k][:, a:b]).sum()/(A[k][:, a:b]**2).sum() for a, b in zip(SFB, SFB[1:])])
wide = np.repeat(np.arange(49), np.diff(SFB))
def basis(w, m, on, off):
    """MDCT numbers of the three signals and the class of every block-band. on, off in samples of w: the hiss is fitted outside them"""
    LW, RW, LM, RM = [mdct(x) for x in (*w, *m)]; i = np.arange(len(LW))*N; hiss = (i+2*N < on-R//2) | (i > off+R//2)
    g = fit(LW, RW, hiss); c = fit(LM, LW, hiss); D, E, X = RW-g[wide]*LW, RM-G3*LM, LW-c[wide]*LM
    s = lambda Z: np.add.reduceat(Z**2, SFB[:-1], 1); lev = s(D); lev = (lev+np.r_[lev[:1], lev[:-1]]+np.r_[lev[1:], lev[-1:]])/3/np.median(s(LW)[hiss], 0)
    k = np.add.reduceat(RM*LM, SFB[:-1], 1)/(s(LM)+1e-20); lock = s(RM-k[:, wide]*LM)/(s(RM)+1e-20) < 1e-4
    return np.stack([D, E, X]), lev, lock, hiss, g
F = {}
def places():
    cache = {}
    for p, (n, on, off) in PL.items():
        if n not in cache: cache = {n: (webm(n), mp4(n))}
        w, m = cache[n]; a = int(on*R)-PAD; a = a//N*N+448; L = (int((off-on)*R)+2*PAD)//N*N; L = min(L, (min(w.shape[1], m.shape[1])-a)//N*N); w, m = w[:, a:a+L], m[:, a:a+L]; o0, o1 = int(on*R)-a, int(off*R)-a
        B, lev, lock, hiss, g = basis(w, m, o0, o1); D, E = imdct(B[0]), imdct(B[1])
        anc = [k for k, s in SL[p] if s == 0][0]; pc = C[anc-1]; q0 = None; mix = (D+E)/2
        # the piece that fixes the grid is laid only where the place is on
        best = None; lo = bp(mix, 40, 1200); lp = bp(pc, 40, 1200)
        for st in range(o0-LEN, o1, 4410):                                                       # rough: which part of it is heard
            u, v = max(o0+EDGE, st+N), min(o1-EDGE, st+LEN-N)
            if v-u < .5*R: continue
            i, l = slide(mix[max(0, u-4600):v+4600], pc[u-st:v-st]); 
            if best is None or l*np.sqrt(v-u) > best[0]: best = (l*np.sqrt(v-u), max(0, u-4600)+i-(u-st), l)
        t0 = best[1]; ruler = np.zeros(L); ok = np.zeros(L, bool)
        for k, s in SL[p]:
            b = t0+s*STEP; i = int(np.floor(b)); x = move(C[k-1], b-i); u, v = max(o0+EDGE, i+N), min(o1-EDGE, i+LEN-N)
            ruler[max(0, i):i+LEN][:] = x[max(0, -i):][:max(0, min(L, i+LEN)-max(0, i))]; ok[max(u, 0):max(v, 0)] = True
        r = bp(ruler, 40, 1700)[ok]; z = bp(mix, 40, 1700)[ok]; ga = (r@z)/(r@r); S = mdct((ruler*ga).astype("f4")); good = np.array([ok[i*N:i*N+2*N].all() for i in range(len(S))])
        F[p] = dict(hiss=hiss, hissL=np.median(np.add.reduceat(mdct(w[0])**2, SFB[:-1], 1)[hiss], 0), n=n, a=a, o0=o0, o1=o1, t0=t0, B=B, lev=lev, lock=lock, S=S, good=good, ok=ok, ruler=ruler*ga, D=D, E=E, g=g, gain=ga)
        print(f"{p:4s} grid piece {anc} at {(a+t0)/R:.5f} s ({best[2]:.3f}); {good.sum()} blocks to compare; hiss left/right in WebM {1/np.median(g[:16]):.4f}; MP4 right is a multiple of left in {lock[hiss][:, :16].mean():.0%} of block-bands under 1,700 Hz in hiss, {lock[good][:, :16].mean():.0%} in the place")
def learn(ps, use):
    M = {}
    for b in range(NB):
        lv = np.concatenate([F[p]["lev"][F[p]["good"], b] for p in ps]); cut = np.quantile(lv, np.arange(1, LV)/LV); lk = np.concatenate([F[p]["lock"][F[p]["good"], b] for p in ps]); cl = np.digitize(lv, cut)+LV*lk
        X = np.concatenate([F[p]["B"][:, F[p]["good"], SFB[b]:SFB[b+1]] for p in ps], 1); y = np.concatenate([F[p]["S"][F[p]["good"], SFB[b]:SFB[b+1]] for p in ps]); w = np.zeros((2*LV, 3))
        for c in range(2*LV):
            for q in ((cl == c), (cl//LV == c//LV), np.ones(len(cl), bool)):                 # too few blocks of a class: the wider class
                if q.sum() >= 30: break
            u = [i for i in use if not (i == 1 and c >= LV and q.sum() and lk[q].all())]
            if not u: continue
            Z = X[u][:, q].reshape(len(u), -1).astype("f8"); G = Z@Z.T; w[c, u] = np.linalg.solve(G+1e-3*np.diag(np.diag(G))+1e-18*np.eye(len(u)), Z@y[q].reshape(-1))
        M[b] = (cut, w)
    return M
def apply(B, lev, lock, M):
    o = np.zeros_like(B[0])
    for b in range(NB): cut, w = M[b]; c = np.digitize(lev[:, b], cut)+LV*lock[:, b]; o[:, SFB[b]:SFB[b+1]] = np.einsum("ic,icb->cb", w[c].T, B[:, :, SFB[b]:SFB[b+1]])
    return o
if __name__ == "__main__":
    C = pieces(); np.save(WORK/"pieces.npy", C); places()
    V = ["WebM plain", "MP4 plain", "WebM weighted", "MP4 weighted", "joined"]; T = {}; out = {}
    for p in PL:
        f = F[p]; ps = [q for q in PL if F[q]["n"] != f["n"]]; y = [f["D"], f["E"]]+[imdct(apply(f["B"], f["lev"], f["lock"], learn(ps, u))) for u in ((0,), (1,), (0, 1, 2))]; ok = f["ok"]
        for v, x in zip(V, y):
            for b in BANDS: r, z = bp(f["ruler"], *b)[ok], bp(x, *b)[ok]; l = like(r, z); T[p, v, b] = (l, 10*np.log10(1/l**2-1))
        out.update({f"{p}/{i}": x.astype("f4") for i, x in zip(("webm", "mp4", "webmw", "mp4w", "joined"), y)}); out[f"{p}/grid"] = np.array([f["a"], f["o0"], f["o1"], f["t0"], f["gain"]]); out[f"{p}/ruler"] = f["ruler"].astype("f4")
    np.savez(WORK/"places.npz", **out); import pickle; pickle.dump(learn(list(PL), (0, 1, 2)), open(WORK/"weights_all.pkl", "wb"))
    for b in BANDS:
        print(f"== {b[0]} to {b[1]} Hz: likeness with DEPTH's piece, and what the piece leaves over (dB under it)")
        for p in PL: print(f"   {p:4s}", " | ".join(f"{v} {T[p, v, b][0]:.4f} {T[p, v, b][1]:6.1f}" for v in V))
        gain = np.array([min(T[p, V[2], b][1], T[p, V[3], b][1])-T[p, V[4], b][1] for p in PL]); g0 = np.array([min(T[p, V[0], b][1], T[p, V[1], b][1])-T[p, V[4], b][1] for p in PL])
        print(f"   joined better than the better weighted single copy in {(gain > 0).sum()} of 8, by {np.median(gain):.1f} dB in the middle; than the better plain copy in {(g0 > 0).sum()} of 8, by {np.median(g0):.1f} dB; than the plain WebM by {np.median([T[p, V[0], b][1]-T[p, V[4], b][1] for p in PL]):.1f} dB")
