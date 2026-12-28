"""heads.py DIR : all record heads: distances by 8, rising numbers; and the format's own marks ElfChnk and ElfFile. Prints no text of the log."""
import sys, glob, numpy as np; from records import heads
D = sys.argv[1]; dist = []; step = []; rng = {}; marks = []
for f in sorted(glob.glob(D+"/f_*.npz")):
    v = np.nan_to_num(np.load(f)["v"], nan=300.); g = f[-9:-4]; h = heads(v, 4.5); r = []
    for (a, _), (b, _) in zip(h, h[1:]):
        dist.append(b-a)
    for (a, _), (b, _) in zip(h, h[1:]):
        if b-a <= 1400: step.append(v[b+8]-v[a+8])
    if h: q = np.array([v[k+8] for k, _ in h]); rng[g] = (len(h), q.min(), q.max())
    for w in (b"ElfChnk\0", b"ElfFile\0"):
        t = np.frombuffer(w, "u1").astype("f8"); W = np.lib.stride_tricks.sliding_window_view(v, 8); e = np.sqrt(((W-t)**2).mean(1)); k = int(e.argmin())
        if e[k] < 7: marks.append((g, w[:7].decode(), k, e[k], v[k+8:k+40]))
d = np.array(dist); s = np.array(step); print("heads %d in %d runs; distances %d, multiples of 8: %d (%.3f; luck 0.125); remainders 0 to 7: %s" % (sum(q[0] for q in rng.values()), len(rng), len(d), (d % 8 == 0).sum(), (d % 8 == 0).mean(), np.bincount(d % 8, minlength=8)))
print("number of the next record less this one (distances to 1,400): median %.2f; within 2.5 of +1: %d of %d; histogram -6..8: %s" % (np.median(s), (abs(s-1) < 2.5).sum(), len(s), np.histogram(s, np.arange(-6.5, 9))[0]))
u, c = np.unique(d, return_counts=True); print("commonest distances:", ", ".join("%d x%d" % (u[i], c[i]) for i in c.argsort()[::-1][:12]))
print("format marks:"); [print("   run %s %s at %d, rms %.1f" % q[:4]) for q in marks]
for g, q in rng.items(): print("   run %s: %3d heads, numbers %4.0f to %4.0f" % (g, *q))
