"""Second round for NODE's sounds and marks (see the end of CHECKS.txt): a finer speed search with a planted control, single long notes, made tones, LIMIT, NKC1982's numbers, the scores.
   nice PYTHON -B analysis/node-page/extra.py > analysis/node-page/extra.txt      (project folder; numpy, scipy, ffmpeg; under 1 GB)"""
import glob, subprocess, numpy as np
from scipy.signal import fftconvolve, find_peaks, butter, sosfiltfilt
F = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐NODE.mp4"
def snd(f, s, t, r): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(s), "-i", f, "-t", str(t), "-map", "0:a:0", "-ac", "1", "-ar", str(r), "-f", "s16le", "-"], capture_output=True, check=True).stdout, np.int16).astype(float) / 32768
def ncc(s, l, low=.2):
    s = s - s.mean(); s = s / np.sqrt((s ** 2).sum()); r = np.abs(fftconvolve(l, s[::-1], "full")); n = np.r_[0, np.cumsum(l ** 2)]; i = np.arange(len(r)); e = n[np.minimum(i + 1, len(l))] - n[np.maximum(i + 1 - len(s), 0)]; r = np.where(e > low * e.max(), r / np.sqrt(np.maximum(e, 1e-12)), 0); return float(r.max()), (int(r.argmax()) - len(s) + 1)
R = 11025; sq = [snd(F, 483.8, 3.0, R), snd(F, 1240.4, 3.0, R)]; hi = snd(F, 1407.77, .92, R)
print("1. IS 23:28 ONE OF THE SQUEALS PLAYED FASTER? Speeds 1 to 4 in steps of 0.03%, at 11,025 values a second")
U = np.exp(np.arange(0, np.log(4), .0003)); fast = lambda x, u: np.interp(np.arange(0, len(x) - 1, u), np.arange(len(x)), x)
def search(q, src):
    b = (0,); w = 0
    for u in U:
        y = fast(src, u); A, B = (q, y) if len(q) < len(y) else (y, q); g = ncc(A, B)[0]
        if g > b[0]: b = (round(g, 3), round(float(u), 4))
    for u in U[::7]: y = fast(src, u); A, B = (q, y) if len(q) < len(y) else (y, q); w = max(w, ncc(A[::-1], B)[0])
    return b, round(w, 3)
for n, s in zip(("8:04", "20:40"), sq): print(f"   {n}: best likeness and speed {search(hi, s)[0]}, backwards {search(hi, s)[1]}")
rg = np.random.default_rng(1); pl = fast(sq[0], 1.777)[2000:2000 + len(hi)]; pl = pl + rg.normal(0, pl.std() * .5, len(pl)); print("   planted by us, 8:04 played 1.777 times as fast, with noise at half its level, looked for in 20:40:", search(pl, sq[1])[0])
print("\n2. THE SQUEAL IN LIMIT (same speed)"); L = [f for f in glob.glob("one-offs/second-channel/LIMIT*.webm")][0]; b = (0, 0); bw = 0; ref = None
for s in range(0, 3584, 300):
    x = snd(L, s, 304, R)
    if len(x) < 40000 or np.abs(x).max() < .001: continue
    g = ncc(sq[0], x, .001); bw = max(bw, ncc(sq[0][::-1], x, .001)[0]); b = max(b, (round(g[0], 3), round(s + g[1] / R, 1)))
    if ref is None or x.std() > ref.std(): ref = x
o = int(np.argmax(np.diff(np.r_[0, np.cumsum(ref ** 2)][::R]))) * R; mix = ref.copy(); seg = mix[o:o + len(sq[1])]; mix[o:o + len(sq[1])] += sq[1] * seg.std() / sq[1].std(); print("   best likeness and second:", b, "| backwards %.3f" % bw, "| planted by us at the level of LIMIT's own sound: %.3f" % ncc(sq[0], mix, .001)[0])
print("\n3. TUNING. Single notes, 0.74 s windows, strongest tone and its distance from A = 440 tuning"); r = 44100; m = snd(F, 8219.37, 11.26, r); W = 32768
def tone(x, lo, hi_): f = np.abs(np.fft.rfft(x * np.hanning(len(x)), 8 * len(x))); q = np.fft.rfftfreq(8 * len(x), 1 / r); f[(q < lo) | (q > hi_)] = 0; return q[f.argmax()]
def cents(f): s = 12 * np.log2(f / 440); return 100 * (s - round(s))
for t in (0, .37, .75, 1.1, 9., 9.5, 10.0, 10.4): f = tone(m[int(t * r):int(t * r) + W], 150, 1000); print(f"   at {t:.2f} s: {f:.2f} Hz, {cents(f):+.1f} cents")
def gather(w, W=16384):
    c = []
    for k in range(0, len(w) - W, r * 30 // 1000):
        d = 20 * np.log10(np.abs(np.fft.rfft(w[k:k + W] * np.hanning(W), 4 * W)) + 1e-9); q = np.fft.rfftfreq(4 * W, 1 / r); a, z = np.searchsorted(q, [200, 1000]); p, _ = find_peaks(d[a:z], height=np.median(d[a:z]) + 20, distance=20)
        for o in p + a: l, n, h = d[o - 1:o + 2]; c.append(cents((o + .5 * (l - h) / (l - 2 * n + h)) * r / (4 * W)))
    u = np.exp(2j * np.pi * np.array(c) / 100).mean(); return round(float(np.angle(u) * 100 / 2 / np.pi), 1), round(float(abs(u)), 2)
S = [60, 53, 57, 62, 60, 59, 57, 55, 52, 60, 64, 65, 64, 62, 64, 65]; t = np.arange(int(1.5 * r)) / r
print("   the melody:", gather(m))
for A in (430.3, 432, 440):
    w = np.zeros(12 * r)
    for i, n in enumerate(S): x = sum(np.sin(2 * np.pi * h * A * 2 ** ((n - 69) / 12) * t) / h for h in range(1, 7)) * np.exp(-2 * t); k = int(i * .375 * r); w[k:k + len(x)] += x
    print(f"   made by us, the 16 notes of alexander's first four bars, six overtones, A = {A}: {gather(np.clip(w, -1, 1))}, should be {cents(A):.1f}")
print("\n4. NKC1982'S NUMBERS (2018, repeats left in) against the marks in the video"); c = np.fromfile("viewer/composites/one-offs/node.rgb", np.uint8).reshape(-1, 3).astype(int); bit = lambda v: "1" if v.min() > 200 else "0" if v.max() < 55 else "g"
true = [f for f in range(len(c)) if f % 6 != 4]; his = "11001000 11000101 11011100 11110000 11110011 11101111 11001110 11000111".split()
for i, ch in enumerate("helpsong"):
    p = (0 if i < 4 else 3 * 699) + 9 * (i % 4); a = true[p]; z = true[p + 8]; s = "".join(bit(v) for v in c[a:z]); print(f"   {ch}: true {format(ord(ch), '08b')} | with repeats {s} | first black left out {s[1:]} | his {his[i]} {'the same' if s[1:] == his[i] else 'differs'} -> {chr(int(his[i][1:], 2))}")
print("\n5. THE SCORES. Strongest tone, 150 to 1,000 Hz, in each quarter note (160 a minute) from the start, note names only"); nm = "C C# D D# E F F# G G# A A# B".split(); got = [nm[round(12 * np.log2(tone(m[int(i * .375 * r):int(i * .375 * r) + 16384], 150, 1000) / 430.3) + 69) % 12] for i in range(16)]
al = "C F A D C B A G E C E F E D E F".split(); hw = "C F A D C B A G E C E C E F E D".split(); print("   measured ", *got); print("   alexander", *al, "|", sum(a == b for a, b in zip(got, al)), "of 16"); print("   A Hidden Waffle", *hw, "|", sum(a == b for a, b in zip(got, hw)), "of 16")
