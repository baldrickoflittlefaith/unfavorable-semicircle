"""structure.py OUT : heads by the new finder; the list of values after each head (sizes and types, set by the format); record numbers; blocks. Prints format fields only, nothing after the list, no text."""
import sys, os, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np; from head import *
OUT = sys.argv[1]; P = np.array([18, 0, 0, 0, 1, 0, 4, 0, 1, 0, 4, 0, 2, 0, 6, 0, 2, 0, 6, 0.]); ELF = np.frombuffer(b"ElfChnk\0", "u1").astype("f8")
H = []; rng = np.random.default_rng(1); SH_ = [P]+[rng.permutation(P) for _ in range(300)]; L = []; blocks = []
for f in sorted(glob.glob(OUT+"/fit_*.npz")):
    q = np.load(f); v = np.nan_to_num(q["v"], nan=300.); g = f[-9:-4]; h = [(k, e) for k, e in find(v) if k+120 < len(v)]
    for i, (k, e) in enumerate(h): nx = h[i+1][0]-k if i+1 < len(h) else 0; H.append((int(g), k, e, nx, v[k+4], v[k+5], v[k+8], v[k+9], v[k+10])); L.append(v[k+30:k+114])
    W = np.lib.stride_tricks.sliding_window_view(v, 8); d = np.sqrt(((W-ELF)**2).mean(1))
    for k in np.flatnonzero(d < 7):
        if any(abs(k-b[1]) < 20 and b[0] == g for b in blocks): continue
        a = [x for x, _ in h if abs(x-k-512) <= 1]; blocks.append((g, int(k), d[k], len(a), v[k+8:k+12], v[k+16:k+20], v[a[0]+8:a[0]+10] if a else None))
H = np.array(H); L = np.array(L); np.save(OUT+"/heads.npy", H); nx = H[:, 3]; ok = nx > 0
print("heads %d; distances %d, multiples of 8: %d; commonest:" % (len(H), ok.sum(), (nx[ok] % 8 == 0).sum()), " ".join("%dx%d" % (a, b) for b, a in sorted(zip(*np.unique(nx[ok], return_counts=True)[::-1]), reverse=True)[:0]) or dict(sorted(zip(*map(lambda z: z.astype(int).tolist(), np.unique(nx[ok], return_counts=True))), key=lambda q: -q[1])[:12]))
r = np.array([np.sqrt(((L[:, 8:28]-p)**2).mean(1)) for p in SH_]); print("list pattern (18 values, sizes and types) at +38: rms median %.2f, under 3 at %.2f of the heads; best shuffled order: median rms %.2f" % (np.median(r[0]), (r[0] < 3).mean(), np.median(r[1:], 1).min()))
g = r[0] < 6; print("heads with the list: %d. Sizes and types, medians by value:" % g.sum()); m = np.median(L[g, 12:], 0)
for i in range(18): print("   value %2d: %s" % (i, " ".join("%5.1f" % q for q in m[4*i:4*i+4])))
print("count field:", np.median(L[g, 8:12], 0).round(1)); n = H[:, 6]+256*np.round(H[:, 7]); print("number, low byte %.0f to %.0f; second byte, share by whole number: %s; third byte median %.1f" % (H[:, 6].min(), H[:, 6].max(), dict(zip(*map(lambda z: z.astype(int).tolist(), np.unique(np.round(H[:, 7]), return_counts=True)))), np.median(H[:, 8])))
print("blocks:"); [print("   run %s at %d rms %.1f, head at +512: %d; first number %s, last number %s, head's number %s" % (b[0], b[1], b[2], b[3], b[4].round(1), b[5].round(1), b[6].round(1) if b[6] is not None else "-")) for b in blocks]
