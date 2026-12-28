"""The bright patches of LONE, where some hear a voice. Tests C2, F, H of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lone-page/patches.py > analysis/lone-page/patches.txt"""
import sys, json, glob, numpy as np
from scipy.signal import hilbert, butter, sosfiltfilt
sys.path.insert(0, "analysis/lone-page"); from measure import dec, bp, down, level, db, O, R, TONE
rng = np.random.default_rng(24); LP = butter(3, 450, fs=R, output="sos"); D = 9
def env(x): e = sosfiltfilt(LP, np.abs(hilbert(bp(x, 1800, 3500))))[::D]; return e
def comb(e, t):   # best likeness of the envelope with itself, 70 to 400 times a second, 0.2 s from t
    q = R / D; p = e[int(t * q):int((t + .2) * q)]; p = p - p.mean(); f = np.fft.rfft(p, 4096); a = np.fft.irfft(np.abs(f) ** 2)[:len(p)]; n = len(p) - np.arange(len(p)); a = a / a[0] * len(p) / n; k = np.arange(int(q / 400), int(q / 70) + 1); i = k[a[k].argmax()]; return float(a[i]), q / i
x = dec(O + "LONE*")[:, 0]; e = env(x)
P = [round(t, 2) for a, b in ((9.12, 9.46), (10.30, 10.94), (11.02, 11.2)) for t in np.arange(a, max(b - .2, a) + .001, .05)]
free = lambda: float(rng.choice([rng.uniform(17, 25), rng.uniform(27.5, 33), rng.uniform(52, 71)])); N = [comb(e, free()) for _ in range(200)]; top = max(n[0] for n in N)
print("C2. BUZZ IN THE PATCHES (0.2 s, 70 to 400 times a second)"); print(f"   200 stretches of noise: median {np.median([n[0] for n in N]):.2f}, highest {top:.2f}"); C = [(t, *comb(e, t)) for t in P]; print("   patches:", "; ".join(f"{t:.2f} s {s:.2f} at {h:.0f} Hz" for t, s, h in C)); print("   above all 200:", sum(s > top for _, s, _ in C), "of", len(C))
# made syllables, bursts of noise and tones, all of the same lengths; then the sound before the overload, imitated
import subprocess, io, warnings, scipy.io.wavfile as wf
from scipy.signal import resample
warnings.simplefilter("ignore")   # espeak-ng writes no length into the header
WORDS = "bad five road seen look mine town great love name".split()
def say(w, v, p): r, y = wf.read(io.BytesIO(subprocess.run(["espeak-ng", "-v", v, "-p", str(p), "--stdout", w], capture_output=True, check=True).stdout)); y = y.astype(float); y = resample(y, int(len(y) * R / r)); k = np.flatnonzero(abs(y) > .03 * abs(y).max()); return y[k[0]:k[-1]]
SPEECH = [say(w, v, p) for w in WORDS for v, p in (("en-us", 30), ("en-gb", 50), ("en-us+f2", 60), ("de", 40))]; SPEECH = [c / c.std() for c in SPEECH]
def burst(c): h = np.abs(hilbert(c)); h = sosfiltfilt(butter(2, 12, fs=R, output="sos"), h).clip(0); y = bp(rng.normal(size=len(c) + R), 300, 3500)[:len(c)] * h; return y / y.std()
def tone(c): return np.sin(2 * np.pi * rng.uniform(300, 3500) * np.arange(len(c)) / R) * 2 ** .5
SETS = {"made syllables": SPEECH, "bursts of noise": [burst(c) for c in SPEECH], "plain tones": [tone(c) for c in SPEECH]}
A = 2.27; pause = np.abs(down(np.clip(A * np.sin(2 * np.pi * TONE * np.arange(2 * R) / R), -1, 1), TONE, 8))[R]
def bed(n, s): z = bp(rng.normal(size=n + R), 200, 1600)[:n]; return s * z / z.std() + A * np.sin(2 * np.pi * (TONE * np.arange(n) / R + rng.random()))
def toneleft(s): return np.median(np.abs(down(np.clip(bed(6 * R, s), -1, 1), TONE, 8))[R:5 * R]) / pause
want = np.median(np.abs(down(x[17 * R:25 * R], TONE, 8))[R:7 * R]) / np.median(np.abs(down(x[int(14.6 * R):int(16.3 * R)], TONE, 8))[R // 4:-R // 4]); lo, hi = .5, 20
for _ in range(12): m = np.sqrt(lo * hi); lo, hi = (m, hi) if toneleft(m) > want else (lo, m)
print(f"\nIMITATION. In LONE the noise pulls the tone down to {want:.2f} of its height in the pause; in the imitation noise {m:.1f} times the overload's limit does (tone {A})")
def lay(c, g, rev=False): n = len(c) + R; b = bed(n, m); b[R // 2:R // 2 + len(c)] += g * (c[::-1] if rev else c); return np.clip(b, -1, 1)
def rise(y, n): h = level(bp(y, 1800, 3500), .02); return db(h[25:25 + n // 882].max() / np.median(np.r_[h[3:22], h[-22:-3]]))
K = (1, 1.5, 2, 3, 4, 6, 8, 12, 16, 24)
def fitted(c): r = [(abs(rise(lay(c, k * m), len(c)) - 6.4), k) for k in K]; return min(r)
LEV = {n: [fitted(c) for c in q] for n, q in SETS.items()}; print("   loudness against the noise that gives a rise nearest 6.4 dB, median, and how far off:", "; ".join(f"{n} x{np.median([k for _, k in v]):g}, {np.median([d for d, _ in v]):.1f} dB" for n, v in LEV.items()))
Z = env(np.clip(bed(60 * R, m), -1, 1)); lim = max(comb(Z, float(rng.uniform(1, 58)))[0] for _ in range(200)); print(f"   highest of 200 stretches of the imitated noise: {lim:.2f}")
for n, q in SETS.items():
    ok = 0
    for c, (_, k) in zip(q, LEV[n]): E = env(lay(c, k * m)); v = sorted(comb(E, .5 + t)[0] for t in np.arange(0, max(len(c) / R - .2, .06), .05)); ok += v[-2] > lim
    print(f"   {n}: {ok} of {len(q)} have two stretches above it")
print("   LONE's own short tones:", "; ".join(f"{t:.2f} s {comb(e, t)[0]:.2f}" for t in (25.6, 25.9, 26.2, 26.5, 35.7, 35.9, 36.1, 49.7, 49.9, 50.1, 50.32, 50.66)))
print("\nF. DIRECTION (skewness of the change of loudness; above 0 = rises faster than it falls)")
def skew(y): h = db(np.convolve(level(bp(y, 1800, 3500), .01), np.ones(3) / 3, "valid")); d = np.diff(h); d -= d.mean(); return float((d ** 3).mean() / d.std() ** 3)
def draw(rev):
    i = rng.choice(len(SPEECH), 5, replace=False); c = np.concatenate([SPEECH[j] for j in i])[:int(1.2 * R)]; k = np.median([LEV["made syllables"][j][1] for j in i]); return skew(lay(c, k * m, rev)[int(.45 * R):int(1.75 * R)])
f = [draw(False) for _ in range(100)]; b = [draw(True) for _ in range(100)]; print(f"   planted forwards: above 0 in {sum(v > 0 for v in f)} of 100; planted backwards: below 0 in {sum(v < 0 for v in b)} of 100"); print(f"   LONE's patches: {skew(x[int(9.05 * R):int(9.5 * R)]):+.2f} and {skew(x[int(10.25 * R):int(11.25 * R)]):+.2f}")
print("\nH. HOW FAR THE PATCHES STAND OUT (their median over the median of 8.3 to 9.0, 9.6 to 10.2 and 11.4 to 12.3 s, steps of 20 ms)")
t = np.arange(len(x)) / R; z = down(x, TONE, 8); y = x - np.real(z * np.exp(2j * np.pi * TONE * t))
def stand(v): h = level(v, .02); i = lambda *q: np.concatenate([h[int(a * 50):int(b * 50)] for a, b in q]); return db(np.median(i((9.12, 9.36), (10.3, 10.66), (11.04, 11.18))) / np.median(i((8.3, 9), (9.6, 10.2), (11.4, 12.3))))
for n, v in (("as posted", x), ("tone taken out", y), ("tone out, 200 to 1,700 Hz", bp(y, 200, 1700)), ("tone out, 1,700 to 4,000 Hz", bp(y, 1700, 4000)), ("tone out, 1,700 to 8,000 Hz", bp(y, 1700, 8000))): print(f"   {n:28s} {stand(v):+.1f} dB")
