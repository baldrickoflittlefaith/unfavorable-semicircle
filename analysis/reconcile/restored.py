#!/usr/bin/env python3
"""The 36 characters and half-second on-off bytes in HARVEST's decoded layer, and on-off bytes in NEO restored. Marks: CHECKS.txt.
From the project folder: python3 -B analysis/reconcile/restored.py HARVESTBYTES > analysis/reconcile/restored.txt      (add the word "bytes" for the second part alone; HARVESTBYTES: the WORK folder of analysis/harvest-bytes/run.sh, with num.npy and err.npy)"""
import json, subprocess, sys, time, numpy as np
sys.path[:0] = ["tools", "analysis/signals"]; import transcribe as T, onoff as O
t0 = time.time(); W = sys.argv[1]
num = np.load(W + "/num.npy", mmap_mode="r"); ok = np.repeat(np.load(W + "/err.npy")[:, 0] < 1.5, 625)
raw = [np.where(ok, num[:, c], 0).astype(np.float32) for c in (0, 1)]
print(f"decoded layer: {len(ok)/44100:.1f} s, {ok.mean():.3f} of it readable; from 173 to 307 s {ok[173*44100:307*44100].mean():.3f}")
def rate(a, r):   # by cutting the spectrum, in blocks of 10 s
    n, m = 441000, 10 * r; a = a[:len(a) // n * n].reshape(-1, n); return (np.fft.irfft(np.fft.rfft(a, axis=1)[:, :m // 2 + 1], m, axis=1) * m / n).ravel()
def mp3(f, r, c): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", str(c), "-ar", str(r), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, c).astype(float)

# 1. letters
if "bytes" not in sys.argv[2:]:
    src = T.sound(next((T.ROOT / "viewer/review/source").glob("♐100453-*")), 120); cut = {}
    for s in json.loads((T.ROOT / "viewer/review/segments.json").read_text()):
        a = int((s["start"] - .03) * T.RATE); cut[s["letter"]] = a, src[a:a + int((max(s["length"], .3) + .08) * T.RATE)]
    def all_scores(x):
        """character -> score at every place of x"""
        N = 1 << int(np.ceil(np.log2(len(x) + 8000))); f = np.fft.rfftfreq(N, 1 / T.RATE); b = np.fft.irfft(np.fft.rfft(x, N) * ((f > 90) & (f < 1700)), N)[:len(x)]; X = np.fft.rfft(b, N); P = np.r_[0, np.cumsum(b * b)]; floor = np.median(P[8000:] - P[:-8000]) / 8000 * .05
        for c, (_, t) in cut.items():
            t = T.band(t); n = len(t); r = np.fft.irfft(X * np.conj(np.fft.rfft(t, N)), N)[:len(x) - n]; yield c, np.abs(r) / np.sqrt((P[n:n + len(r)] - P[:len(r)] + floor * n + 1e-9) * (t @ t))
    low = [rate(a, T.RATE) for a in raw]; speed = lambda a, q: np.interp(np.arange(0, len(a) - 1, q), np.arange(len(a)), a)
    full = src[:int(max(a + len(t) for a, t in cut.values()))]; y = low[0].copy(); mask = rate(ok.astype(np.float32), T.RATE) > .5; at = [100 * T.RATE, 320 * T.RATE]
    for a in at: seg = slice(a, a + len(full)); y[seg] += full / full.std() * max(y[seg].std(), 1) * mask[seg]
    S = dict(all_scores(y)); got = {}
    for a in at:
        for c, (p, _) in cut.items(): v = {k: S[k][a + p - 200:a + p + 200].max() for k in S}; got.setdefault(c, []).append((v[c], max(v, key=v.get) == c))
    right = sum(any(g[1] for g in v) for v in got.values()); med = float(np.median([g[0] for v in got.values() for g in v])); print(f"control: {right} of 36 planted characters are the best at their own place; median score {med:.2f}")
    H = []
    for way, d in (("forwards", 1), ("backwards", -1)):
        for ch, a in zip("LR", low):
            for q in (.5, .71, 1, 1.41, 2):
                for c, s in all_scores(speed(a[::d], q)): k = int(s.argmax()); H.append((float(s[k]), way, ch, q, c, round(k * q / T.RATE if d > 0 else len(a) / T.RATE - k * q / T.RATE, 1)))
    H.sort(reverse=True)
    for way in ("forwards", "backwards"): print(way, len([h for h in H if h[1] == way]), "comparisons; best:", "; ".join("%.2f %s, side %s, speed %.2f, at %.1f s" % (h[0], h[4], h[2], h[3], h[5]) for h in [h for h in H if h[1] == way][:4]))
    F, B = (max(h[0] for h in H if h[1] == w) for w in ("forwards", "backwards")); print("LETTERS:", "MARK REACHED" if F >= min(.85, med) and F >= B + .1 else "none", f"(mark {min(.85, med):.2f} and {B + .1:.2f}); {time.time()-t0:.0f} s", flush=True)

# 2. on-off bytes, third form (see CHECKS.txt)
near, far = list(range(46, 57)), list(range(30, 44)) + list(range(59, 81))
def judge(x):
    best = (0, 0, 0, 0); out = 0
    for e in O.lev(x):
        for w, (t, r, p) in O.score(np.maximum(e, e.max() - 70), near + far, 2).items():
            i = np.arange(0, len(t) - 7 * 4 * w)            # places lie 0.02 s apart, a byte is 8 w steps of 0.01 s
            if not len(i): continue
            m = np.median([r[i + 4 * w * k] for k in range(8)], 0); k = int(m.argmax())
            if w in far: out = max(out, float(m[k]))
            elif m[k] > best[0]: best = float(m[k]), w / 100, t[k] / 100, len({tuple(p[k + 4 * w * j]) for j in range(8)})
    return best, out, best[0] >= .86 and best[0] >= out + .05 and best[3] >= 5
rng = np.random.default_rng(1); gate = np.repeat(rng.integers(0, 2, 128), int(.513 * O.R)); plant = rng.normal(size=len(gate)) * (gate + .003)
hv = [rate(a, O.R) for a in raw]; neo = mp3("analysis/unstretched/neo-restored-whole.mp3", O.R, 2).T
for name, (l, r) in (("HARVEST decoded", hv), ("NEO restored", neo)):
    for ch, x in (("L", l), ("R", r), ("L-R", l - r)):
        n = min(len(plant), len(x)); a = min(20 * O.R, len(x) - n); z = x / x.std(); b, o, y = judge(z); z = z.copy(); z[a:a + n] += plant[:n] / plant[:n].std() * 4 * max(z[a:a + n].std(), .05); cb, co, cy = judge(z)
        print(f"{name} {ch}: near half a second {b[0]:.2f} (width {b[1]}, at {b[2]:.1f} s, {b[3]} patterns of 8), other widths {o:.2f}: {'MARK REACHED' if y else 'no'} | control {cb[0]:.2f} at {cb[1]}, other widths {co:.2f}: {'found' if cy else 'MISSED'}", flush=True)
print(f"{time.time()-t0:.0f} s")
