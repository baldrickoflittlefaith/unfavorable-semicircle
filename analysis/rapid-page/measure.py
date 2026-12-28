"""RAPID's picture and sound, measured again for its page. Run from the project folder:
nice python3 -I analysis/rapid-page/measure.py > analysis/rapid-page/measure.txt        (numpy and ffmpeg, under a minute)"""
import glob, subprocess, numpy as np
x = np.fromfile("viewer/composites/one-offs/rapid.rgb", np.uint8).reshape(-1, 3); g = x.max(1).astype(np.uint8); N = len(g); sp = np.ptp(x, axis=1)
print("1. Frames", N, "| 500 x 500 =", 500 * 500, "| 499 x 501 =", 499 * 501, "| red, green and blue equal in", int((sp == 0).sum()), "frames; largest difference", int(sp.max()), "in", int((sp > 2).sum()), "frames over 2")
print("   brightest channel at most 24:", f"{(g <= 24).mean():.4f}", "| at least 231:", f"{(g >= 231).mean():.4f}", "| between:", f"{((g > 24) & (g < 231)).mean():.4f}")
p = g[:250000].reshape(500, 500); lit = p > 127; bar = p[:, :78]
print("   greys between 25 and 230: in columns 0 to 77", int(((bar > 24) & (bar < 231)).sum()), "| elsewhere", int(((p[:, 78:] > 24) & (p[:, 78:] < 231)).sum()))
v = lit.mean(0); print("   columns with more than 70% lit:", np.flatnonzero(v > .7).min(), "to", np.flatnonzero(v > .7).max(), "| rows of the bar with less than 20% lit (0 to 77):", (lambda k: (int(k.min()), int(k.max()), len(k)))(np.flatnonzero(lit[:, :78].mean(1) < .2)))
print("2. Row length: likeness of a frame's brightness with the frame DISTANCE later (1 the same, 0 unrelated)")
y = x.astype(np.float64) @ [.299, .587, .114]
def corr(a, b): return float(np.corrcoef(a, b)[0, 1])
L = np.arange(5, 2200); s = np.array([corr(y[:-l], y[l:]) for l in L]); o = np.argsort(-s)[:8]
print("   best:", ", ".join(f"{L[i]} {s[i]:.3f}" for i in o), "| at 497, 498, 500, 501:", ", ".join(f"{s[l - 5]:.3f}" for l in (497, 498, 500, 501)), "| middle of all", f"{np.median(s):.3f}")
back = y.copy(); q = back[:250000].reshape(500, 500); q[:, :80] = 0; q[60:225, 80:275] = 0   # background only: bar and fan blanked
part = {"bar (columns 0 to 77)": y[:250000].reshape(500, 500)[:, :78], "background (columns 80 to 499, rows 230 to 409)": q[230:410, 80:]}
print("3. How far a part moves sideways from one row to a later one, at 500 wide: best whole shift for rows K apart, and shift / K")
def slide(a, K, lo, hi):
    H, W = a.shape; best = []
    for d in range(lo, hi):
        l, r = max(0, -d), min(W, W - d); u = a[:H - K, l:r]; w = a[K:, l + d:r + d]; best.append((corr(u.ravel(), w.ravel()), d))
    return max(best)
for n, a in part.items():
    for K in (1, 2, 10, 20, 40, 60, 80, 100):
        c, d = slide(a, K, -K - 8, 9 if a.shape[1] > 100 else min(K, 20) + 1) if a.shape[1] > 100 else slide(a, K, -min(K, 20), min(K, 20) + 1)
        print(f"   {n}: {K} rows apart, best shift {d} (likeness {c:.3f}), {d / K:.4f} a row")
print("4. The same lean by another route: the slope at which the background's lit pixels gather in the fewest columns (rows 194 to 408), band by band; and at slope -1")
r, c = np.nonzero(lit[194:409, 80:]); c = c + 80
def crowd(k): return np.mean([(np.bincount(np.floor(k - k.min() + d).astype(int)).astype(float) ** 2).sum() for d in (0, .25, .5, .75)]) / len(k)
S = np.arange(-1.06, -.8999, .0025)
for o in (240, 300, 360, 420, 480):
    u = (c + .976 * r >= o) & (c + .976 * r < o + 60); z = [crowd(c[u] - s * r[u]) for s in S]; print(f"   band at {o}: {u.sum()} pixels, best slope {S[int(np.argmax(z))]:.4f} (crowding {max(z):.1f}); at -1.0000 {crowd(c[u] + r[u]):.1f}")
print("   level edges: the last lit row before three empty bands, in seven blocks of 60 columns from column 80")
for lo in (285, 408, 446): print("     ", f"band after row {lo}:", [max((k for k in range(lo - 9, lo + 4) if lit[k, c0:c0 + 60].any()), default=None) for c0 in range(80, 500, 60)])
b = [int(k) for k in np.flatnonzero(p[:, 5:70].mean(1) > 60)]; print("   rows of the bar whose average is over 60:", len(b), "| longest gap:", max((b[i + 1] - b[i] - 1, b[i] + 1, b[i + 1] - 1) for i in range(len(b) - 1)), "(length, first, last)")
print("5. Sound"); f = glob.glob("one-offs/second-channel/*RAPID*.webm")[0]; R = 44100
a = np.frombuffer(subprocess.run(["nice", "ffmpeg", "-v", "error", "-threads", "1", "-t", "60", "-i", f, "-f", "f32le", "-ac", "1", "-"], capture_output=True).stdout, np.float32)
k = np.flatnonzero(np.abs(a) > 1e-4); print(f"   first and last sample over 0.0001: {k[0] / R:.3f} s, {k[-1] / R:.3f} s; largest {np.abs(a).max():.3f}; over 0.8: {(np.abs(a[k[0]:k[-1]]) > .8).mean():.3f}; within 0.2 of zero: {(np.abs(a[k[0]:k[-1]]) < .2).mean():.3f}")
