"""find.py DIR FILE [BLOCK] [COUNT] [SOUNDTRACKS]: COUNT blocks of BLOCK bytes, evenly spread over each soundtrack (DIR/F<n>.bin), against FILE at every place, as A-law heights. Likeness = correlation, block less its mean. Run with python3 -I -B."""
import sys, pathlib, collections, resource, numpy as np, scipy.fft as sf
resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
def heights():
    a = np.arange(256) ^ 0x55; s = (a & 0x70) >> 4; m = (a & 15) << 4; v = np.where(s == 0, m+8, (m+0x108) << np.maximum(s-1, 0)); return (np.where(a & 128, v, -v)/256).astype("f4")
L = heights()
if __name__ == "__main__":
    D, f = sys.argv[1:3]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 4096; C = int(sys.argv[4]) if len(sys.argv) > 4 else 24; T = [int(v) for v in sys.argv[5].split(",")] if len(sys.argv) > 5 else [2, 0, 13, 4, 9, 3, 1, 15, 12, 8, 6, 14]
    b = np.fromfile(f, "u1"); M = 1 << 23; P = []; print(pathlib.Path(f).name, len(b), "bytes; blocks of", W)
    for o in range(0, max(1, len(b)-W), M-W):                    # the file in overlapping parts, spectra kept
        x = L[b[o:o+M]]; c = np.cumsum(np.r_[0, x.astype("f8")]); q = np.cumsum(np.r_[0, x.astype("f8")**2]); P.append((o, sf.rfft(x, M), np.sqrt(np.maximum((q[W:]-q[:-W])-(c[W:]-c[:-W])**2/W, W*4)).astype("f4")))
    def best(z):
        z = z-z.mean(); Z = np.conj(sf.rfft(z, M)); e = np.sqrt((z*z).sum()+1e-9); h = []
        for o, X, sd in P:
            r = sf.irfft(X*Z, M)[:len(sd)]/sd/e; k = int(r.argmax()); v = float(r[k]); r[max(0, k-5):k+6] = 0; h += [(v, k+o), (float(r.max()), o+int(r.argmax()))]
        h.sort(reverse=True); return h[0][0], h[0][1], next(v for v, k in h[1:] if abs(k-h[0][1]) > 5)
    for t in T:
        u = L[np.fromfile(f"{D}/F{t}.bin", "u1")]; R = []; B = []
        for a in np.linspace(0, len(u)-W, C).astype(int):
            z = u[a:a+W]
            if z.std() < 2: continue
            v, k, o = best(z); R.append((v, k-a, a, o))
            if len(B) < 4: B.append(best(z[::-1].copy())[0])
        g = collections.Counter(int(r[1]) for r in R if r[0] >= .95).most_common(5); print(f"LOCUS {t:2d}: {sum(r[0] >= .95 for r in R):2d} of {len(R)} blocks at 0.95; middle {np.median([r[0] for r in R]):.3f}, highest {max(r[0] for r in R):.3f}, second places {np.median([r[3] for r in R]):.3f}, backwards {max(B):.3f}; lines", g, "best", [(round(r[0], 2), int(r[1])) for r in sorted(R, reverse=True)[:3]], flush=True)
