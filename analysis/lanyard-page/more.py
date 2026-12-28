"""LANYARD: the two copies against each other, and test A without the whole pictures. Later additions 1 and 2 of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lanyard-page/more.py MP4 > analysis/lanyard-page/more.txt"""
import sys; sys.path.insert(0, "analysis/lanyard-page")
from measure import *
a, b = frames(FILE).astype(np.float32).mean(3), frames(sys.argv[1]).astype(np.float32).mean(3); x = sound(FILE); N = list(range(2, 31))
types = lambda f: run("ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "frame=pict_type", "-of", "csv=p=0", f).decode().replace(",", "").split()
print("mean of the first 18 frames: here", a[:18].mean((1, 2)).round(1), "\n  archive", b[:18].mean((1, 2)).round(1))
r = [(float(np.abs(a[30:420] - b[30 + s:420 + s]).mean()), s) for s in range(-20, 21)]; print("one delay for all frames: difference, delay (frames by which the archive's copy is later):", [(round(v, 2), s) for v, s in sorted(r)[:4]], "| no delay", round(dict((s, v) for v, s in r)[0], 2))
M = np.array([[np.abs(a[i] - b[j]).mean() if 0 <= j < 450 else 999 for j in range(i - 20, i + 21)] for i in range(14, 450)]); near = M.argmin(1) - 20
print("frame by frame, the nearest within 20: delays", sorted(Counter(near.tolist()).items()), "| difference at the nearest: middle", round(float(np.median(M.min(1))), 2), "largest", round(float(M.min(1).max()), 2)); print("  delay from frame 14 on:", near.tolist())
A, B = a[14:].mean(0), b[16:].mean(0); print("average pictures: likeness %.4f" % like(A.ravel(), B.ravel()), "| brightest and darkest: here", a[14:].max(), a[14:].min(), "archive", b[16:].max(), b[16:].min())
for n, q, f in (("here", a, FILE), ("archive", b, sys.argv[1])):
    d = np.abs(np.diff(q, axis=0)).mean((1, 2)); first = int(np.flatnonzero(q.mean((1, 2)) > 10)[0]); t = np.array(types(f)); I = np.flatnonzero(t == "I"); d = d[first:]
    print(f"\n{n}: first lit frame {first}; types {Counter(t.tolist())}; whole pictures at {I.tolist()}; steps {len(d)}, of 4 or more {(d >= 4).sum()}, no change {(d == 0).sum()}")
    k = np.arange(first + 1, first + 1 + len(d)); keep = ~np.isin(k, np.r_[I, I + 1])
    for s, m in (("all steps", np.ones(len(d), bool)), ("without whole pictures and the step after", keep)):
        e = d.copy(); e[~m] = 0; mu = [max(e[r::n_].sum() / max(m[r::n_].sum(), 1) for r in range(n_)) for n_ in N]; c = []
        for _ in range(2000): u = np.zeros(len(d)); u[m] = rng.permutation(d[m]); c.append([max(u[r::n_].sum() / max(m[r::n_].sum(), 1) for r in range(n_)) for n_ in N])
        c = np.array(c); z = (mu - c.mean(0)) / c.std(0); top = ((c - c.mean(0)) / c.std(0)).max(1); o = np.argsort(-z)[:3]; print(f"  A1, {s}: best {[(N[i], round(float(z[i]), 1)) for i in o]}; random orders as high {100 * (top >= z.max()).mean():.2f}%")
    g = d >= 4; rn = lambda g: int((np.diff(g.astype(int)) == 1).sum() + g[0]); c = np.array([rn(rng.permutation(g)) for _ in range(5000)]); print(f"  A2: runs {rn(g)}, random {c.mean():.1f}; as few {100 * (c <= rn(g)).mean():.1f}%, as many {100 * (c >= rn(g)).mean():.1f}%")
    F = features(x, len(d), first); v, c, s = insync(d, F); v2, _, s2 = insync(d, F, range(-5, 6)); print(f"  A3: {v:.3f}, reached by {100 * s:.1f}% of the shifts; with delays {v2:.3f}, {100 * s2:.1f}%")
