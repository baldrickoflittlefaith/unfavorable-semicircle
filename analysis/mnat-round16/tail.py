"""Test 2 of CHECKS.txt: the last 8.7 seconds of the long BRILL 49999, a loop or a table of the library?   usage: PY -B tail.py WORK > tail.txt   (WORK as for texts.py)"""
import os, sys; os.environ["OMP_NUM_THREADS"] = "1"; import numpy as np; from scipy import signal
R = 44100; RATE = 5000; P0, BL, C0 = .71512, .78331644, 16362787; W = sys.argv[1]; A = np.memmap(W + "/brill.f32", "<f4", "r").reshape(-1, 2); F = np.fromfile(W + "/lib.dll", "u1").astype(float); rg = np.random.default_rng(2)
sos = signal.butter(6, .45 * RATE, "low", fs=R, output="sos"); C = C0 + RATE * (2 * P0 + (614 + 1651 + 1) * BL); T0, T1 = 1315.8, len(A) / R - .05; print(f"the sound ends at {len(A) / R:.2f} s; byte = {C:.0f} - 5,000 x seconds: bytes {C - RATE * T1:,.0f} to {C - RATE * T0:,.0f}")
def read(ch, t, n, ph):
    i0 = int((t - .3) * R); x = signal.sosfiltfilt(sos, np.array(A[i0:int((t + n / RATE + .3) * R), ch], float)); p = np.minimum((t + (np.arange(n + 1) + ph) / RATE) * R - i0, len(x) - 1); return np.diff(np.interp(p, np.arange(len(x)), x))
def like(x, p): d = np.diff(F[p:p + len(x) + 1]); return float(d @ x / np.sqrt((x @ x) * max(d @ d, len(x) * 100.)) + 0)
for lab, n in (("0.4 s", 2000), ("0.2 s", 1000)):
    T = np.arange(T0, T1 - n / RATE, n / RATE); g = lambda t, o, ph: (-read(1, t, n, ph)[::-1], int(round(C - RATE * t)) - n + o)
    _, o, ph = max((np.mean([like(*g(t, o, ph)) for t in T[1::2]]), o, ph) for o in range(-3, 4) for ph in (0, .25, .5, .75)); ok = 0; rows = []
    for t in T[::2]: x, p = g(t, o, ph); v = like(x, p); r = max(like(x, int(q)) for q in rg.integers(16362787, 22600000, 3000)); near = max(like(x, p + e) for e in range(-6000, 6001) if abs(e) > 3); ok += v > r; rows.append((round(t, 1), round(v, 3), round(r, 3), round(near, 3)))
    print(f"pieces of {lab}, shift {o}, phase {ph}: {ok} of {len(rows)} fit better at the calculated byte than at 3,000 random places of the library | second, there, best random, best within 6,000 bytes:", *rows)
def rep(y, lo=.3, hi=1.5, fs=RATE):
    y = y - y.mean(); n = len(y); c = np.array([y[:n - k] @ y[k:] / np.sqrt((y[:n - k] @ y[:n - k]) * (y[k:] @ y[k:])) for k in range(int(lo * fs), int(hi * fs))]); o = []; q = c.copy()
    for _ in range(4): i = int(q.argmax()); o.append((round((i + int(lo * fs)) / fs, 4), round(float(c[i]), 3))); q[max(0, i - 40):i + 41] = -9
    return o
n = int((T1 - T0) * RATE); b = F[int(C - RATE * T0) - n:int(C - RATE * T0)][::-1]; print("strongest repeats, seconds and likeness | sound, right", rep(read(1, T0, n, 0)), "| sound, left", rep(read(0, T0, n, 0)), "| calculated bytes alone", rep(-np.diff(b)))
for w, y in (("sound, right", read(1, T0, n, 0)), ("calculated bytes", -np.diff(b))): f, p = signal.welch(y, RATE, nperseg=5000); i = np.argsort(p)[::-1][:5]; print("strongest tones,", w, [(int(f[j]), round(10 * np.log10(p[j] / np.median(p)), 1)) for j in i])
for w, y in (("right", read(1, T0, n, 0)), ("left", read(0, T0, n, 0))):
    y = y - y.mean(); q = [(round(k / RATE, 4), float(y[:-k] @ y[k:] / np.sqrt((y[:-k] @ y[:-k]) * (y[k:] @ y[k:])))) for k in range(3600, 3651)]; print("added: likeness of the sound,", w, "with itself 0.720 to 0.730 s later, highest", max(q, key=lambda z: z[1]))
