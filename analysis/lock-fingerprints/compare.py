"""Are tukkek's marks special to LOCK? Checks B and C of CHECKS.txt.
  nice python3 -I -B compare.py PROJECT_FOLDER > compare.txt"""
import glob, itertools, os, re, subprocess, sys, numpy as np
root = sys.argv[1]; N = 790000; rng = np.random.default_rng(20261225)
MARKS = {"PE": (0x4d5a, 16), "GZIP": (0x1f8b, 16), "BZIP": (0x425a, 16), "JPG": (0xffd8ffe0, 32), "ICO": (0x00000100, 32), "TXT": (0xfffe0000, 32)}
def info(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate:format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.split()
    return int(r[0].split(",")[0]), float(r[1].split(",")[0]) if len(r) > 1 else 0.
def sound(f, step, seconds=1644.8):
    rate, _ = info(f); r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-t", str(min(seconds, N * step / rate)), "-af", f"pan=mono|c0=c0,aresample={rate // step}:resampler=soxr", "-f", "f32le", "-"], stdout=subprocess.PIPE)
    return np.frombuffer(r.stdout, "<f4").astype(float)
def words(bits, n):
    w = np.zeros(len(bits) - n + 1, np.uint32)
    for j in range(n): w = (w << np.uint32(1)) | bits[j:j + len(w)].astype(np.uint32)
    return w
def table(bits): return np.unique(words(bits, 32), return_counts=True)
def look(t, p): i = np.searchsorted(t[0], p); return int(t[1][i]) if i < len(t[0]) and t[0][i] == p else 0
def counts(bits): return {k: int((words(bits, n) == p).sum()) for k, (p, n) in MARKS.items()}
def show(c): return "  ".join(f"{k} {v:>4}" if isinstance(v, int) else f"{k} {v:6.1f}" for k, v in c.items())
def cut(y, share): return y <= np.quantile(y, share)
def runs(b): e = np.flatnonzero(np.diff(b.astype(int))) + 1; e = np.r_[0, e, len(b)]; return np.diff(e), bool(b[0])
lock = glob.glob(root + "/one-offs/first-channel/*LOCK-P5*")[0]
y = sound(lock, 100); bits = y <= .2; share = bits.mean(); base = counts(bits); n = len(bits)
print(f"LOCK, left channel, 480 values a second, cut at 0.4: {n:,} bits, share of ones {share:.4f}\n  {show(base)}")
print("\nB. ODDS")
print(f"(a) fair bits: expected number of one 16-bit mark {n / 2**16:.2f}; of one 32-bit mark {n / 2**32:.6f}, chance of at least one {1 - np.exp(-n / 2**32):.6%}; of any of the three {1 - np.exp(-3 * n / 2**32):.6%}; at one single place {1 / 2**32:.3e}; if only every eighth place counted {n / 8 / 2**32:.6%}")
print(f"    places needed for a chance of 1%: {-np.log(.99) * 2**32:,.0f} bits = {-np.log(.99) * 2**32 / 8e6:.1f} MB; bits after which one is expected: 2**32 bits = {2**32 / 8 / 2**20:.0f} MiB, for 16 bits {2**16 / 8 / 1024:.0f} KiB (LOCK.log says 4 GB and 65 KB)")
print("(b) independent bits, true share of ones, expected:", "  ".join(f"{k} {n * share**bin(p).count('1') * (1 - share)**(l - bin(p).count('1')):.3g}" for k, (p, l) in MARKS.items()))
r, first = runs(bits); one, zero = (r[0::2], r[1::2]) if first else (r[1::2], r[0::2])
print(f"(c) runs: {len(one):,} of ones, {len(zero):,} of zeros; chance that two neighbouring bits are equal {(bits[1:] == bits[:-1]).mean():.4f} (independent bits with this share: {share**2 + (1 - share)**2:.4f}); runs of ones of 15 or more {np.mean(one >= 15):.4f}, of zeros of 17 or more {np.mean(zero >= 17):.4f}; product x number of falls = {len(zero) * np.mean(one >= 15) * np.mean(zero >= 17):.1f} UTF-32 marks expected")
S = []
for _ in range(200):
    a, b = rng.permutation(one), rng.permutation(zero); q = np.zeros(len(r), int); q[0 if first else 1::2] = a; q[1 if first else 0::2] = b
    S.append(counts(np.repeat((np.arange(len(q)) % 2 == 0) == first, q)))
print("    200 shufflings of the runs, mean (lowest to highest):", "  ".join(f"{k} {np.mean([s[k] for s in S]):.2f} ({min(s[k] for s in S)} to {max(s[k] for s in S)})" for k in MARKS))
print("\nC1. OTHER CUT-OFFS (brightness) AND C2. BACKWARDS")
for c in (.1, .2, .3, .4, .5, .6): b = .5 - y / 2 >= c; print(f"  {c:.1f} ones {b.mean():.3f} forwards  {show(counts(b))}   backwards  {show(counts(b[::-1]))}")
for s in (.3, .5, .7): b = cut(y, s); print(f"  share {s} forwards  {show(counts(b))}   backwards  {show(counts(b[::-1]))}")
b = .5 + y / 2 >= .4; print(f"  not inverted, 0.4: ones {b.mean():.3f}  {show(counts(b))}")
print("\nC4. TWENTY NOISES WITH LOCK'S SPECTRUM, cut at LOCK's share of ones")
F = abs(np.fft.rfft(y - y.mean())); Z = []
for _ in range(20): Z.append(counts(cut(np.fft.irfft(F * np.exp(2j * np.pi * rng.random(len(F))), n), share)))
for k in MARKS: print(f"  {k}: mean {np.mean([z[k] for z in Z]):.2f}, {sorted(z[k] for z in Z)}")
white = [counts(cut(rng.normal(size=n), share)) for _ in range(20)]; print("  white noise, no likeness of neighbours, mean:", show({k: float(np.mean([z[k] for z in white])) for k in MARKS}))
print("\nC5. PATTERNS WITHOUT MEANING, in LOCK, 32 bits")
t = table(bits); names = {15: " <- UTF-32"}
print("  a ones then 32-a zeros:", [(a, look(t, ((1 << a) - 1) << (32 - a))) for a in range(1, 32)])
print("  a zeros then 32-a ones:", [(a, look(t, (1 << (32 - a)) - 1)) for a in range(1, 32)])
print("  a zeros, a single one, then zeros (23 is ICO):", [(a, look(t, 1 << (31 - a))) for a in range(32)])
print("  a ones, a single zero, then ones:", [(a, look(t, 0xffffffff ^ (1 << (31 - a)))) for a in range(32)])
def join(o, z): return int("".join("1" * a + "0" * b for a, b in zip(o, z)), 2)
J = {join(o, z): (o, z) for o in itertools.permutations((10, 2, 11)) for z in itertools.permutations((1, 3, 5))}
print("  36 orders of JPG's runs (JPG itself is", look(t, 0xffd8ffe0), "):", sorted((look(t, p) for p in J), reverse=True), "together", sum(look(t, p) for p in J))
print(f"  different 32-bit patterns present: {len(t[0]):,}; found 65 times or more: {(t[1] >= 65).sum():,}; found once or more by {t[1].sum():,} places")
print("\nC3. OTHER SOUNDTRACKS, 100 samples to a bit, cut at LOCK's share of ones; counts per 790,000 bits; [found]")
title = lambda f: re.sub(r"[\s_]*\d+$", "", re.sub(r"-[\w-]{11}$", "", os.path.splitext(os.path.basename(f))[0]).replace("\u2650", "").strip()) or "original series"
seen, tracks = set(), []
A = root + "/archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"
for d in (root + "/archive-org/unfavorablesemicircle_201912/youtube2/*", root + "/one-offs/*/*", A + "Third YouTube/*", A + "Third YouTube/*/*"):
    for f in sorted(glob.glob(d)):
        if not f.endswith((".mkv", ".webm", ".mp4")) or title(f) in seen or "LOCK-P5" in f: continue
        try: rate, dur = info(f)
        except Exception: continue
        if dur >= 150: seen.add(title(f)); tracks.append((title(f), f))
R = []
for name, f in tracks:
    z = sound(f, 100)
    if len(z) < 60000 or z.std() < 1e-5: print(f"  {name}: left out, {len(z)} values, spread {z.std():.1e}"); continue
    b = cut(z, share); c = counts(b); u = table(b); m = [look(u, ((1 << a) - 1) << (32 - a)) for a in range(8, 25)]; fix = counts(z <= .2); k = N / len(z)
    R.append((name, c, k)); print(f"  {name:24.24s} {len(z):>7,} bits, ones {b.mean():.3f}  {show({q: v * k for q, v in c.items()})}  [{sum(c[q] for q in ('JPG', 'ICO', 'TXT'))} of 32 bits; UTF-32 {c['TXT']}, its neighbours a=8..24 {min(m)} to {max(m)}]  cut at 0.4: ones {(z <= .2).mean():.3f} UTF-32 {fix['TXT']} JPG {fix['JPG']} ICO {fix['ICO']}  backwards UTF-32 {counts(b[::-1])['TXT']}", flush=True)
print(f"  soundtracks {len(R)}; with one or more UTF-32 marks {sum(c['TXT'] > 0 for _, c, _ in R)}, ICO {sum(c['ICO'] > 0 for _, c, _ in R)}, JPG {sum(c['JPG'] > 0 for _, c, _ in R)}, any of the three {sum(c['TXT'] + c['ICO'] + c['JPG'] > 0 for _, c, _ in R)}; with more UTF-32 marks per bit than LOCK {sum(c['TXT'] * k > base['TXT'] * N / n for _, c, k in R)}")
for step in (10, 1):
    print(f"\nC3. THE SAME AT {step} SAMPLES TO A BIT, first 790,000 bits, [found]"); q = []
    for name, f in [("LOCK", lock)] + tracks:
        z = sound(f, step)
        if len(z) < 60000 or z.std() < 1e-5: continue
        c = counts(cut(z, share)); q.append((name, c)); print(f"  {name:24.24s} {len(z):>7,}  {show(c)}", flush=True)
    print("  with a 32-bit mark:", sum(c["TXT"] + c["ICO"] + c["JPG"] > 0 for _, c in q), "of", len(q))
