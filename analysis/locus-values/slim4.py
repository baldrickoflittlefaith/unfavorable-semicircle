"""slim4.py VDIR OUTDIR: SLIM's right side as groups of four values: common groups, runs, row length."""
import sys, numpy as np, scipy.fft as sf, scipy.ndimage as nd
V, O = sys.argv[1:3]; R = np.array([8, -87, -128, -79.])
for nm in ("SLIM0", "SLIM1"):
    x = np.load(f"{V}/{nm}.npy").astype("f8")*128; best = None; line = []
    for p in range(4):
        G = x[p:p+(len(x)-p)//4*4].reshape(-1, 4); a = (np.abs(G-R).max(1) < 8).mean(); t = (np.abs(G-129).max(1) < 8).mean(); line.append((p, round(float(a), 3), round(float(t), 3)))
        if best is None or a > best[0]: best = (a, p, G)
    a, p, G = best; print("\n"+nm, "phase, share of resting groups, share all at the top:", line); np.save(f"{O}/{nm}.groups.npy", G.astype("f4"))
    s = np.where(np.abs(G-R).max(1) < 8, 0, np.where(np.abs(G-129).max(1) < 8, 1, 2)); ch = np.flatnonzero(np.diff(s)); r = np.diff(ch); print(" runs: middle", np.median(r), "longest", r.max(), "| kinds: rest, top, other", np.bincount(s)/len(s))
    def ac(H):
        H = H-H.mean(0); n = len(H); F = sf.rfft(H, 2*n, axis=0); c = sf.irfft((np.abs(F)**2).sum(1))[:n]; c = c/c[0]*n/(n-np.arange(n)); c = c[:20042]; d = c-nd.median_filter(c, 41); d[:20] = 0; return c, d/(1.4826*np.median(np.abs(d[20:20000])))
    c, z = ac(G); q = np.argsort(z[20:20000])[::-1][:12]+20; print(" row length:", [(int(k), "likeness %.3f" % c[k], "over scatter %.1f" % z[k], "at twice %.1f" % (z[2*k] if 2*k < 20000 else np.nan)) for k in q])
    g = np.random.default_rng(1); H = G[:len(G)//64*64].reshape(-1, 64, 4); c, z = ac(H[g.permutation(len(H))].reshape(-1, 4)); print(" luck, pieces shuffled: highest over scatter %.1f" % z[20:20000].max())
