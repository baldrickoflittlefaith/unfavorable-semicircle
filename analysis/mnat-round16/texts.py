"""Test 1 of CHECKS.txt: which readable texts of jfxwebkit.dll are heard in the long BRILL 49999, and where.
usage: PY -B texts.py WORK > texts.txt     WORK holds brill.f32 (ffmpeg -i VIDEO.webm -map 0:a:0 -f f32le) and lib.dll (jfxwebkit.dll 8u66, 64-bit); the order comes from ../brill-blocks/placed.tsv"""
import os, re, sys; os.environ["OMP_NUM_THREADS"] = "1"; import numpy as np; from scipy import signal
H = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]; R = 44100; RATE = 5000; P0, BL, C0 = .71512, .78331644, 16362787; N = 2000
A = np.memmap(W + "/brill.f32", "<f4", "r").reshape(-1, 2); raw = open(W + "/lib.dll", "rb").read(); F = np.frombuffer(raw, "u1").astype(float); rg = np.random.default_rng(16); sos = signal.butter(6, .45 * RATE, "low", fs=R, output="sos")
runs = [(m.start(), m.end()) for m in re.finditer(rb"[\t\r\n -~]{300,}", raw) if 16355000 < m.start() < 22700000]
S = [l.split() for l in list(open(H + "/../brill-blocks/placed.tsv"))[1:]]; S = [(int(a), int(b), float(u), int(d), s) for a, b, u, v, d, s in S if s != "OPEN"]
def read(t, n, ph):                                                         # n steps from byte to byte, from t seconds on
    i0 = max(int((t - .3) * R), 0); x = signal.sosfiltfilt(sos, np.array(A[i0:int((t + n / RATE + .3) * R), 1], float)); p = (t + (np.arange(n + 1) + ph) / RATE) * R - i0; return np.diff(np.interp(p, np.arange(len(x)), x))
def like(x, p):
    d = np.diff(F[p:p + len(x) + 1]); return float(d @ x / np.sqrt((x @ x) * max(d @ d, len(x) * 100.)) + 0)
TP = np.concatenate([np.arange(a, b - N - 1, 7) for a, b in runs if b - a > N + 10]); TP0 = rg.choice(TP, 3000); D0 = np.stack([np.diff(F[p:p + N + 1]) for p in TP0]); D0 /= np.sqrt(np.maximum((D0 ** 2).sum(1), N * 100.))[:, None]
def words(p, x):                                                            # the same words in another order
    w = re.split(rb"(?<=[ \n])", raw[p:p + N + 1]); r = []
    for _ in range(200): z = np.diff(np.frombuffer(b"".join(w[i] for i in rg.permutation(len(w))), "u1").astype(float)); r.append(z @ x / np.sqrt((x @ x) * max(z @ z, N * 100.)))
    return max(r)
def name(a):                                                                # what a text says of itself, without quoting it whole
    s = raw[a:a + 90].decode("latin1"); return re.sub(r"\s+", " ", s)[:60]
print(len(runs), "texts of 300 characters or more between the first and the last byte heard;", sum(b - a for a, b in runs), "characters"); tot = {}
for a, b in runs:
    print(f"\nTEXT at byte {a:,}, {b - a:,} characters: {name(a)!r}")
    for k0, k1, u, d, st in S:
        t0, t1 = P0 + k0 * BL, P0 + (k1 + 1) * BL                             # byte = C + s x 5000 x t
        C = C0 - RATE * (k0 - u) * BL if d == 0 else C0 + RATE * (2 * P0 + (u + k0 + 1) * BL); s = 1 if d == 0 else -1
        ta, tb = sorted(((a - C) / RATE * s, (b - C) / RATE * s)); ta, tb = max(ta, t0) + .01, min(tb, t1) - .01
        if tb - ta < .5: continue
        T = np.arange(ta, tb - N / RATE, N / RATE)
        if len(T) < 2: print(f"   {ta:7.1f} to {tb:7.1f} s {'forwards ' if s > 0 else 'backwards'}: too short to judge"); continue
        def score(t, off, ph):
            x = read(t, N, ph)[::s] * s; p = int(round(C + s * RATE * t)) - (0 if s > 0 else N) + off; return x, p
        best = max((np.mean([like(*score(t, o, ph)) for t in T[1::2]]), o, ph) for o in range(-3, 4) for ph in (0, .25, .5, .75)); _, o, ph = best; good = sh = n = shn = 0; L = []; w1 = []; r1 = []
        for t in T[::2]:
            x, p = score(t, o, ph); v = max(like(x, p + e) for e in (-2, -1, 0, 1, 2)); q = np.abs(TP0 - p) > 50; r = (D0[q] @ x / np.sqrt(x @ x)).max(); w = words(p, x); good += v > r and v > w; n += 1; L.append(v); r1.append(r); w1.append(w)
            for e in (500, -500, 1700, -1700, 5000, -5000): sh += max(like(x, p + e + g) for g in (-2, -1, 0, 1, 2)) > max(r, w); shn += 1
        z = tot.setdefault("all", [0, 0, 0, 0]); z[0] += good; z[1] += n; z[2] += sh; z[3] += shn
        print(f"   {ta:7.1f} to {tb:7.1f} s = {int(ta) // 60}:{ta % 60:04.1f} {'forwards ' if s > 0 else 'backwards'} ({st}): {good} of {n} pieces pass; likeness {np.median(L):.2f} (best of 3,000 other texts {np.median(r1):.2f}, own words in another order {np.median(w1):.2f}); shift {o}, phase {ph}; {'HEARD' if n >= 3 and good >= .7 * n else 'not judged' if n < 3 else 'NOT SHOWN'}", flush=True)
print("\nall pieces: %d of %d pass; shifted by 500 to 5,000 bytes: %d of %d" % tuple(tot["all"]))
