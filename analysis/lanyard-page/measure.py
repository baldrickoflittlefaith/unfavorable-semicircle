"""LANYARD measured again: the lit frames, the pulse, the pauses, both copies. Marks in CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lanyard-page/measure.py MP4 > analysis/lanyard-page/measure.txt      (numpy, scipy; ffmpeg; under 1 GB)
MP4 = the file "Second YouTube/♐LANYARD.mp4" from the archive of 2023"""
import glob, subprocess, sys, numpy as np
from collections import Counter
from scipy.signal import butter, sosfiltfilt
O = "one-offs/second-channel/"; FILE = O + "♐LANYARD-s-H9-8YWU9c.mp4"; R = 44100; FIRST = 14; STEP = 2940; rng = np.random.default_rng(1)
run = lambda *a: subprocess.run(a, capture_output=True, check=True).stdout
raw = lambda f, *a: run("ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, *a, "-")
frames = lambda f, n=50: np.frombuffer(raw(f, "-map", "0:v", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24"), np.uint8).reshape(-1, n, n, 3)
sound = lambda f: np.frombuffer(raw(f, "-map", "0:a", "-f", "f32le"), np.float32).astype(float)
change = lambda p: np.abs(np.diff(p.astype(np.float32).mean(3), axis=0)).mean((1, 2))
dB = lambda p: 10 * np.log10(np.maximum(p, 1e-9))
like = lambda a, b: float(np.corrcoef(a, b)[0, 1])
def band(x, a, b): return sosfiltfilt(butter(6, b, fs=R, output="sos") if not a else butter(6, (a, b), "band", fs=R, output="sos"), x)
def level(x, n): k = len(x) // n; return dB((x[:k * n].reshape(k, n) ** 2).mean(1))
def lattice(d, N, n=2000):
    """largest excess of one remainder over random orders, for each N, and the highest over all N for each random order"""
    def z(q): return np.array([max(q[r::m].sum() * m / q.sum() for r in range(m)) for m in N])
    v = z(d); c = np.array([z(rng.permutation(d)) for _ in range(n)]); m, s = c.mean(0), c.std(0); return v, (v - m) / s, ((c - m) / s).max(1)
def features(x, n, first):
    f = [level(x, STEP), level(band(x, 0, 150), STEP), level(band(x, 2000, 3800), STEP)]
    f += [np.r_[0, np.diff(a)] for a in f]; return [a[first + 1:first + 1 + n] for a in f]
def insync(d, F, delays=(0,), shifts=range(15, 421)):
    """largest likeness, and the share of shifts that reach it"""
    n = len(d); q = np.sqrt(d); q = (q - q.mean()) / q.std() / n; G = np.array([(a - a.mean()) / a.std() for a in F]); C = np.array([G @ np.roll(q, s) for s in range(n)])
    best = lambda s: max(np.abs(C[(s + e) % n]).max() for e in delays); v = best(0); return v, C[0], np.mean([best(s) >= v for s in shifts])
def folds(b, lengths):
    t = np.arange(len(b)) * .01; o = []
    for P in lengths: c = np.mean((b - b.mean()) * np.exp(-2j * np.pi * t / P)); o.append((2 * abs(c), (np.angle(c) * -P / 2 / np.pi) % P))
    return np.array(o)
def pauses(x):
    l = level(band(x, 2000, 3800), 220); on = l < np.median(l) - 12; e = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0])); return [(a * 220 / R, b * 220 / R) for a, b in e.reshape(-1, 2) if (b - a) * 220 / R >= .04], l
strength = lambda t, P: abs(np.exp(2j * np.pi * np.asarray(t) / P).mean())
if __name__ == "__main__":
    p = frames(FILE); x = sound(FILE); D = change(p); d = D[FIRST:]; m = p.mean((1, 2, 3))
    print("D. THE COPIES")
    for f in (FILE, sys.argv[1]):
        q, y = frames(f), sound(f); print(f"  {'this copy' if f == FILE else 'archive of 2023'}: {q.shape[0]} frames, sound {len(y)} samples = {len(y) / R:.3f} s,", run("ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=codec_name,channels", "-of", "csv=p=0", f).decode().strip(), "| largest difference of any pixel from this copy", np.abs(q.astype(int) - p).max(), "mean", round(np.abs(q.astype(int) - p).mean(), 3), "| likeness of the sound %.5f" % like(y[:len(x)], x[:len(y)]))
    print("\nTHE FRAMES\n  mean of the first 16 frames:", m[:16].round(1), "| brightest pixel of frames 0 to 13:", p[:14].max(), "| lit frames", len(p) - FIRST)
    print("  largest difference of red, green and blue in any pixel:", np.ptp(p.astype(int), axis=3).max())
    print("  steps", len(d), "| large (4 or more)", (d >= 4).sum(), "| no change at all", (d == 0).sum(), "| under 1", (d < 1).sum(), "| deciles of the change", np.percentile(d, range(0, 101, 10)).round(2))
    ty = run("ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "frame=pict_type", "-of", "csv=p=0", FILE).decode().replace(",", "").split(); print("  picture types", Counter(ty), "| whole pictures (I) at", [i for i, t in enumerate(ty) if t == "I"])
    a = np.array(ty[FIRST + 1:]); print("  change on arriving at a picture of each type, average:", {t: round(float(d[a == t].mean()), 2) for t in "IPB" if (a == t).any()}); print("  order of types from frame 14:", "".join(ty[14:134]))
    print("\nA1. FIXED DISTANCE"); N = list(range(2, 31))
    h = [f for f in glob.glob(O + "*") if f.split("/")[-1].lstrip("♐").startswith("HULL-")][0]
    for n, q in (("HULL, control", change(frames(h))), ("LANYARD", d)):
        v, z, c = lattice(q, N); o = np.argsort(-z)[:4]; print(f"  {n}: best {[(N[i], round(float(v[i]), 2), round(float(z[i]), 1)) for i in o]} (distance, multiple of the even share, spreads) | random orders reach at most {np.percentile(c, 99):.1f} in 99% | as high or higher in {100 * (c >= z.max()).mean():.2f}%")
    print("\nA2. GROUPS"); g = d >= 4; runs = lambda g: int((np.diff(g.astype(int)) == 1).sum() + g[0]); r = runs(g); c = np.array([runs(rng.permutation(g)) for _ in range(10000)])
    print(f"  runs of large steps {r}; random orders {c.mean():.1f}, 1% to 99%: {np.percentile(c, 1):.0f} to {np.percentile(c, 99):.0f} | as few or fewer {100 * (c <= r).mean():.2f}%, as many or more {100 * (c >= r).mean():.2f}%")
    e = np.flatnonzero(np.diff(np.r_[0, g.astype(int), 0])).reshape(-1, 2); print("  lengths of the runs", sorted(Counter((e[:, 1] - e[:, 0]).tolist()).items()), "| from one large step to the next", sorted(Counter(np.diff(np.flatnonzero(g)).tolist()).items())); print("  large steps in each second from frame 15:", [int(g[i:i + 15].sum()) for i in range(0, len(g), 15)])
    print("\nA3. SOUND"); F = features(x, len(d), FIRST); names = ("all", "bass", "2,000 to 3,800", "rise of all", "rise of bass", "rise of 2,000 to 3,800")
    for t, dl in (("no delay", (0,)), ("delay of -5 to 5 frames", range(-5, 6))): v, c, s = insync(d, F, dl); print(f"  {t}: largest likeness {v:.3f}, reached by {100 * s:.1f}% of the shifts |", dict(zip(names, c.round(3).tolist())))
    big = np.flatnonzero(g); loud = np.argsort(-F[4])
    for w in (.1, .2, .3, .4, .5):
        k = 0
        for _ in range(20):
            q = d.copy(); n = int(w * len(big)); out = rng.choice(big, n, replace=False); to = [i for i in loud if not g[i] or i in out][:n]; val = q[out].copy(); q[out] = rng.choice(d[~g], n); q[to] = val; k += insync(q, F)[2] < .01
        print(f"  control: {100 * w:.0f}% of the large steps moved to the rises of the bass: found in {k} of 20")
    print("\nB. THE PULSE, in pieces of 9.8 s: depth in dB, moment of the peak within 0.6666 s, share of the 200 other lengths that are as deep"); b = np.maximum(level(band(x, 0, 150), 441), -60); L = np.linspace(.4, 1.1, 230); L = L[abs(L - .6666) > .02][:200]
    for i in range(9): s = i * 980; q = b[s:s + 980]; v = folds(q, [.6666])[0]; o = folds(q, L)[:, 0]; print(f"  from {s / 100:.1f} s: {v[0]:.1f} dB, {(v[1] + s / 100) % .6666:.3f} s, {100 * (o >= v[0]).mean():.1f}%")
    print("\nC. THE PAUSES"); P, l = pauses(x); t = np.array([a for a, _ in P]); n = np.array([z - a for a, z in P]); print(f"  {len(P)}, together {n.sum():.2f} s, shortest {n.min():.2f}, middle {np.median(n):.2f}, longest {n.max():.2f}"); print("  start and length:", " ".join(f"{a:.2f}({z - a:.2f})" for a, z in P))
    print("  in each ten seconds:", np.histogram(t, np.arange(0, 91, 10))[0]); s = strength(t, .6666); o = np.array([strength(t, q) for q in np.linspace(.4, 1.1, 500)]); print(f"  starts on the pulse of 0.6666 s: strength {s:.2f}; other lengths as strong {100 * (o >= s).mean():.1f}%")
    q = np.arange(.3, 4, .0005)
    for n_, u in (("all", t), ("first half", t[t < 44.45]), ("second half", t[t >= 44.45])): o = np.array([strength(u, v) for v in q]); print(f"  own beat, {n_}: {len(u)} pauses, best {q[o.argmax()]:.3f} s, strength {o.max():.2f}")
