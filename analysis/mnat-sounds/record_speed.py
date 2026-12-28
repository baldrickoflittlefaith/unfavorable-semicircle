"""Claim A, second part: the record's speed in DELOCK, the rivals with their tuning fitted, the two main tones, the place and the stretch. Usage: python -B rivals.py WORK > rivals.txt (about 40 minutes)"""
import sys, glob, numpy as np
from scipy.signal import fftconvolve, stft
import search as s
W = sys.argv[1]; SR = s.SR; C = s.C; nm = s.nm; P = lambda *a: print(*a, flush=True)
def cut(x, sec=200): return x[:int(sec * SR)]
def bands(x, ed): q, t, Z = stft(x, SR, nperseg=4096, noverlap=3072); A = np.abs(Z) ** 2; L = np.log(np.array([A[(q >= a) & (q < b)].mean(0) for a, b in zip(ed[:-1], ed[1:])]) + 1e-9); return (L - L.mean(1, keepdims=True)) / L.std(1, keepdims=True)
ed = np.geomspace(150, 2500, 31); D = s.rd(W + "/delock.wav"); dl = bands(D[int(40 * SR):int(65 * SR)], ed)
def fit(x, cs):
    best = (0, 0, 0); al = []
    for c in cs:
        b = bands(s.speed(x, c), ed); r = sum(fftconvolve(b[i], dl[i][::-1], "valid") for i in range(30)) / 30 / dl.shape[1]; k = int(r.argmax()); al.append(r[k]); best = max(best, (float(r[k]), c, k * 1024 / SR))
    return best, float(np.median(al))
h = {k: s.rd(f"{W}/other/{k}.wav") for k in ("h1", "h2", "h3", "h4")}
P("RECORD: DELOCK 40 to 65 s laid on each record of 'Homesick', speeds -2,000 to +600 cents in steps of 10: likeness, cents, second in the slowed record | middle of all speeds")
B = {k: fit(cut(x, 185), range(-2000, 601, 10)) for k, x in h.items()}
for k, v in B.items(): P("  ", k, "%.3f, %d cents, %.1f s | %.3f" % (*v[0], v[1]))
base = B["h1"][0][1]; r = 2 ** (base / 1200); P(f"   h1 plays at {r:.4f} of its speed in DELOCK, if its likeness stands out")
P("\nh1 SLOWED LIKE DELOCK (same recording, other copy): best places"); T, at = s.table(s.speed(h["h1"], base)); mid = np.array([a[0] for a in at])
for n, c in zip(nm, C): sc = s.score(T, c); o = int(sc.argmax()); far = sc[np.abs(mid - mid[o]) > 1].max(); P(f"   {n}: {mid[o]:.2f} s, {at[o][1]} s, {sc[o]:.3f} | elsewhere {far:.3f}")
off = B["h1"][0][2] - 40; P(f"   DELOCK's zero lies at {off:.2f} s of the slowed record, so 10.75 s in DELOCK is {off + 10.75:.2f} s")
P("\nA2. RIVALS: best score of all places, three windows, 11 tunings: at own speed | slowed like DELOCK")
src = {"redloc": s.rd(W + "/redloc.wav"), "retio": s.rd(W + "/retio.wav"), "loyal": s.rd(W + "/loyal.wav")}
names = list(src) + ["h2", "h3", "h4"] + [f"r{i}" for i in range(1, 17)]; allb = []
s.HOP = .1
for k in names:
    x = src.get(k); x = s.rd(f"{W}/other/{k}.wav") if x is None else x; row = []
    for b in (0, base):
        m = np.max([s.score(s.table(s.speed(cut(x, 120), b + c))[0], cl).max() if 0 else 0 for c in [0] for cl in C[:1]]); m = np.zeros(3)
        for c in range(-100, 101, 20): t = s.table(s.speed(cut(x, 120), b + c))[0]; m = np.maximum(m, [s.score(t, cl).max() for cl in C])
        row.append(m)
    allb.append(np.max(row, 0)); P(f"   {k:7s}", " ".join("%.3f" % v for v in row[0]), "|", " ".join("%.3f" % v for v in row[1]))
P("   highest rival for", " ".join(nm), ":", " ".join("%.3f" % v for v in np.max(allb, 0)))
x = s.speed(src["redloc"], 1200 * np.log2(1.52)); T, at = s.table(x); mid = np.array([a[0] for a in at]); P("   REDLOC at 1.52 times its speed (same recording):", ", ".join(f"{sc.max():.3f} at {mid[sc.argmax()]:.2f} s" for sc in (s.score(T, c) for c in C)))
