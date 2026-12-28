"""Every place left out in 574016. See CHECKS.txt. From the project folder: PYTHON -B analysis/574016-frames/places.py WORK > analysis/574016-frames/places.txt"""
import sys, subprocess; sys.path.insert(0, "analysis/frame-rule")
import numpy as np
from fractions import Fraction as Fr
from rule import kept
W = sys.argv[1]; J = np.fromfile("viewer/composites/one-offs/jalvinsach.rgb", np.uint8).reshape(-1, 3)[:900].astype(float); X = np.fromfile("viewer/composites/one-offs/574016.rgb", np.uint8).reshape(-1, 3).astype(float); rng = np.random.default_rng(1)
RULES = {"ffmpeg 2.8 to 3.4 (2.1)": Fr(21, 10), "today's ffmpeg (1.957)": Fr(11, 10) + Fr(30, 35), "first picture on the nearest place (0.5)": Fr(1, 2)}; K = {k: kept(900, 35, e) for k, e in RULES.items()}; OUT = {k: np.setdiff1d(np.arange(900), v) for k, v in K.items()}
def lay(x, j):
    "rising order, any number left out, also before the first and after the last; least total difference"
    c = np.abs(x[:, None] - j[None]).sum(2); n, m = c.shape; best = c[0].copy(); back = np.zeros((n, m), int)
    for i in range(1, n):
        q = np.r_[np.inf, best[:-1]]; a = np.arange(m) - 1; run = np.minimum.accumulate(q); a = np.maximum.accumulate(np.where(q <= run, np.arange(m) - 1, -1)); back[i] = a; best = run + c[i]
    k = [int(best.argmin())]; t = best.min()
    for i in range(n - 1, 0, -1): k.append(int(back[i, k[-1]]))
    return np.array(k[::-1]), t / n / 3
def report(tag, x):
    k, e = lay(x, J); out = np.setdiff1d(np.arange(900), k); d = lambda a, b: np.abs(J[a] - J[b]).max(1); q = out.clip(1, 898); dec = (d(q, q - 1) > 6) & (d(q, q + 1) > 6) & (out > 0) & (out < 899); s = []
    for name, o in OUT.items():
        n = min(len(o), len(out)); s.append((out[:n] == o[:n])[dec[:n]].sum() / max(1, dec.sum()))
    b = int(np.argmax(s)); met = s[b] >= .95 and max(v for i, v in enumerate(s) if i != b) <= .2
    print("%s: %d frames, %d left out, first %s, last %s; mean difference %.2f; decided %d; agreement %s; mark %s" % (tag, len(x), len(out), out[:4].tolist(), out[-3:].tolist(), e, dec.sum(), ", ".join("%.3f" % v for v in s), "met by " + list(OUT)[b] if met else "missed")); return k, out, dec
def film(v, crf):
    f = W + "/f.mp4"; p = np.repeat(v.astype(np.uint8)[:, None], 64 * 64, 1).tobytes(); s = ["-f", "rawvideo", "-pix_fmt", "rgb24"]
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", *s, "-s", "64x64", "-r", "30", "-i", "pipe:0", "-threads", "1", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", str(crf), f], input=p, check=True); r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, *s, "-"], capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, 4096, 3).mean(1)
print("rules, left out:", "; ".join("%s: %d, first %s, last %s" % (k, len(v), v[:4].tolist(), v[-3:].tolist()) for k, v in OUT.items())); print("order of the agreements below:", list(OUT))
for crf in (23, 33):
    for k, v in K.items(): report("planted, %s, crf %d" % (k, crf), film(J[v], crf))
k, out, dec = report("574016", X)
print("undecided places:", out[~dec].tolist()); o = OUT["ffmpeg 2.8 to 3.4 (2.1)"]; print("decided places off the old rule:", [(int(a), int(b)) for a, b, c in zip(out, o, dec) if a != b and c], "| undecided places off it:", [(int(a), int(b)) for a, b, c in zip(out, o, dec) if a != b and not c])
print("frames 0, 1, 2 against pixels 0 to 3, mean difference:", np.abs(X[:3, None] - J[None, :4]).mean(2).round(1).tolist())
for name, v in K.items():
    n = min(len(v), 773); print("mean difference of all frames if the rule is laid without fitting, %s: %.2f" % (name, np.abs(X[:n] - J[v[:n]]).mean()))
t = [lay(X, J[rng.permutation(900)])[1] for _ in range(200)]; print("pixels in 200 random orders: mean difference %.2f to %.2f" % (min(t), max(t)))
a = np.array([[(np.arange(127) * 7 + 15 + rng.integers(-3, 4, 127) == v[:127]).mean() for v in OUT.values()] for _ in range(2000)]); print("one gap at random in every seven: agreement at most", a.max(0).round(3).tolist())
c = [i for i in range(0, 300) if np.array_equal(kept(900, 35, Fr(i, 100)), K["ffmpeg 2.8 to 3.4 (2.1)"])]; print("the old list follows from every limit from %.2f to %.2f" % (min(c) / 100, max(c) / 100))
