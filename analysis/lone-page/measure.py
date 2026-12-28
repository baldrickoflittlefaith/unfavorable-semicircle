"""How is LONE's sound built? Tests A, C1, D, E, G of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lone-page/measure.py > analysis/lone-page/measure.txt      (numpy, scipy; ffmpeg)"""
import glob, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt
R = 44100; O = "one-offs/second-channel/"; TONE = 1294.0
def dec(f, ch=1, t=0, d=None):
    q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(t)] + (["-t", str(d)] if d else []) + ["-i", sorted(glob.glob(f))[0], "-map", "0:a:0", "-ar", str(R), "-ac", str(ch), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(q, np.float32).reshape(-1, ch).astype(float)
def bp(x, a, b, o=4): return sosfiltfilt(butter(o, [a, b], "band", fs=R, output="sos"), x)
def level(x, step): n = int(step * R); k = len(x) // n; return np.sqrt((x[:k * n].reshape(k, n) ** 2).mean(1)) + 1e-9
def down(x, f, w):   # the tone at f as a slow turning pointer, everything further than w Hz removed
    z = x * np.exp(-2j * np.pi * f * np.arange(len(x)) / R); s = butter(3, w, fs=R, output="sos"); return 2 * (sosfiltfilt(s, z.real) + 1j * sosfiltfilt(s, z.imag))
def runs(on, gap):
    o = []
    for i in np.flatnonzero(on):
        if o and i - o[-1][1] <= gap: o[-1][1] = i
        else: o.append([i, i])
    return o
def ncc(x, p):
    N = 1 << int(np.ceil(np.log2(len(x) + len(p)))); q = np.fft.irfft(np.fft.rfft(x, N) * np.conj(np.fft.rfft(p, N)), N)[:len(x) - len(p) + 1]; c = np.r_[0, np.cumsum(x * x)]; return q / np.sqrt(((c[len(p):] - c[:-len(p)])[:len(q)] + 1e-9) * (p @ p))
STEP = 220 / R   # level() with .005 s takes 220 samples
db = lambda v: 20 * np.log10(v)
def pitch(x, a, b, f):
    """pitch of a tone from a to b seconds near f: strongest line, then a straight line through its phase; the error from the scatter of the phase"""
    y = x[int(a * R):int(b * R)]; n = 1 << 19; g = np.abs(np.fft.rfft(y * np.hanning(len(y)), n)); q = np.fft.rfftfreq(n, 1 / R); m = abs(q - f) < 60; f0 = q[m][g[m].argmax()]
    k = 12; L = len(y) // k; t = (np.arange(k) + .5) * L / R; w = np.hanning(L); z = np.array([(y[i * L:i * L + L] * w * np.exp(-2j * np.pi * f0 * np.arange(i * L, i * L + L) / R)).sum() for i in range(k)])
    ph = np.unwrap(np.angle(z)); c = np.polyfit(t, ph, 1); r = ph - np.polyval(c, t); return f0 + c[0] / 2 / np.pi, r.std() * np.sqrt(k / (k - 2)) / (np.sqrt(k) * t.std()) / 2 / np.pi, r.std() / 2 / np.pi
if __name__ == "__main__":
    x = dec(O + "LONE*")[:, 0]; T = np.arange(len(x)) / R; print("LONE:", len(x), "samples,", round(len(x) / R, 3), "s; one channel")
    print("\nA. MAP"); e = level(x, .005); on = np.flatnonzero(e > .01 * e.max()); print(f"   sound from {on[0] * STEP:.3f} to {(on[-1] + 1) * STEP:.3f} s; loudness from 1 to 74 s in steps of 0.1 s: {db(level(x[R:74 * R], .1)).min():.1f} to {db(level(x[R:74 * R], .1)).max():.1f} dB of full")
    low = bp(x, 300, 1100); el = np.convolve(level(low, .005), np.ones(3) / 3, "same"); mid = np.median(el[4000:6000])
    print("   noise 300 to 1,100 Hz under half its usual loudness:", "; ".join(f"{a * STEP:.3f}-{(b + 1) * STEP:.3f} s ({db(np.sqrt((low[int((a + 4) * 220):int((b - 3) * 220)] ** 2).mean()) / mid):.0f} dB)" for a, b in runs(el < .5 * mid, 4) if b - a > 12))
    for f in (2000, 3180, 5070):
        z = np.abs(down(x, f, 40)); s = z[::220]; top = np.percentile(s, 99.5) if f < 5000 else s.max(); print(f"   tone near {f} Hz above half its height:", "; ".join(f"{a * 220 / R:.3f}-{b * 220 / R:.3f} s" for a, b in runs(s > .5 * top, 6) if b - a > 8))
    print("\nC1. PATCHES, 1,800 to 3,500 Hz, steps of 20 ms"); hi = level(bp(x, 1800, 3500), .02); base = np.r_[hi[850:1250], hi[1375:1650], hi[2600:3550]]; lim = np.percentile(base, 99.9)
    ok = np.ones(len(hi), bool)
    for a, b in ((0, 1.1), (14.4, 16.45), (25.4, 27.1), (33.7, 36.5), (43.25, 44.05), (49.45, 51), (74, 81)): ok[int(a * 50):int(b * 50)] = False
    print(f"   usual {db(np.median(base)):.1f} dB, 99.9% point {db(lim / np.median(base)):+.1f} dB above it"); h = (hi > lim) & ok; near = np.array([h[max(0, i - 2):i + 3].sum() >= 3 for i in range(len(h))])
    print("   patches:", "; ".join(f"{a * .02:.2f}-{(b + 1) * .02:.2f} s (up to {db(hi[a:b + 1].max() / np.median(base)):+.1f} dB)" for a, b in runs(near, 3))); print("   single steps above the limit elsewhere:", " ".join(f"{i * .02:.2f}" for i in np.flatnonzero(h & ~near)))
    print("\nD. LEFT AND RIGHT, other YouTube WebM files with two channels: largest difference")
    for n in ("LIMIT*webm", "RELOCK*", "CREM*", "*RECOVER*", "*CRIMP*", "*HULL*", "*STEM*", "*UPRIGHT*", "ZUFCHO*"): y = dec(O + n, 2, 0, 60); print(f"   {n.strip('*').replace('*webm', ''):8s} {abs(y[:, 0] - y[:, 1]).max():.4f} (loudest {abs(y).max():.3f})")
    print("\nE1. SPEED OF THE HANDSHAKE, against ZUFCHO"); H = bp(dec(O + "ZUFCHO*", 2)[:, 1], 60, 3500); H = H[int(2.81 * R):int(3.79 * R)]; X = bp(x, 60, 3500); n = int(.3 * R)
    def place(y, p): c = ncc(y, p); i = int(c.argmax()); a, b, d = c[i - 1:i + 2]; return i + (a - d) / (2 * (a - 2 * b + d)), c[i]
    for lab, t in (("start", 0), ("end", 74)): y = X[int(t * R):int((t + 1.3) * R)]; i, s = place(y, H); a, sa = place(y, H[:n]); b, sb = place(y, H[-n:]); print(f"   {lab}: likeness {s:.3f}, backwards {ncc(y, H[::-1]).max():.3f}; starts at {t + i / R:.4f} s; first 0.3 s {sa:.2f}, last 0.3 s {sb:.2f}; speed {(len(H) - n) / (b - a):.5f}")
    print("\nE2. PITCH OF THE TONES")
    for a, b in ((14.6, 16.3), (43.4, 43.88), (1.2, 71.8), (72.5, 74)): p, q, r = pitch(x, a, b, 1294); print(f"   {a:5.2f}-{b:5.2f} s  {p:.4f} Hz +- {q:.4f}, scatter of the phase {r:.3f} turns")
    def line(a, b, f):
        y = x[int(a * R):int(b * R)]; g = np.abs(np.fft.rfft(y * np.hanning(len(y)), 1 << 19)); q = np.fft.rfftfreq(1 << 19, 1 / R); m = abs(q - f) < 60; return q[m][g[m].argmax()]
    for a, b, f in ((25.52, 26.9, 2000), (34.97, 35.6, 2000), (49.6, 50.28, 2000), (35.66, 36.33, 3180), (50.32, 50.51, 3180), (50.7, 50.86, 3180), (50.54, 50.66, 5070), (71.95, 72.33, 1100)): print(f"   {a:5.2f}-{b:5.2f} s  {line(a, b, f):.1f} Hz (halves {line(a, (a + b) / 2, f):.1f} and {line((a + b) / 2, b, f):.1f})")
    print("\nE3. PHASE OF THE TONE OF 1,294 Hz (turns, against 1,294.000 Hz counted from the first sample)"); z = down(x, TONE, 8)
    for t in (.5, 2, 5, 10, 13, 15, 16, 20, 30, 33.95, 40, 43.6, 48, 55, 60, 65, 70, 73, 74.5, 75.1): v = z[int(t * R)]; print(f"   {t:5.2f} s {np.angle(v) / 2 / np.pi:+.3f} (height {abs(v):.3f})", end="")
    w = np.abs(down(x, TONE, 25))[::441]; q = np.convolve(w, np.ones(9) / 9, "same"); print("\n   tone under half its usual height for 0.1 s or more:", "; ".join(f"{a / 100:.2f}-{(b + 1) / 100:.2f} s" for a, b in runs(q < .5 * np.median(w[200:7000]), 2) if b - a > 9))
    print("\nG. ZUFCHO'S HANDSHAKE MADE INTO LONE'S (60 to 3,500 Hz)"); HR = dec(O + "ZUFCHO*", 2)[int(2.81 * R):int(3.79 * R), 1]; tt = np.arange(len(HR)) / R
    def like(u, v): return float(u @ v / np.sqrt((u @ u) * (v @ v)))
    def target(t): y = X[int(t * R):int((t + 1.3) * R)]; i = int(ncc(y, H).argmax()); return y[i:i + len(H)]
    S, E = target(0), target(74)
    def make(l, ph, g, f=TONE): return bp(np.clip((HR + l * np.sin(2 * np.pi * (f * tt + ph))) * g, -1, 1), 60, 3500)
    def fit(tg, f, L, G, P=np.arange(0, 1, .1)):
        b = max((like(make(l, p, g, f), tg), l, p, g) for l in L for g in G for p in (P if l else [0]))
        if b[1]: b = max((like(make(l, p, g, f), tg), l, p, g) for l in b[1] * np.array([.8, .9, 1, 1.1, 1.25]) for g in (b[3] * np.array([.8, 1, 1.25]) if len(G) > 1 else G) for p in b[2] + np.arange(-.06, .07, .02))
        return b
    LV = (.05, .1, .2, .3, .45, .6, .8, 1.1); GN = (1, 1.5, 2, 3, 5, 8); show = lambda b: f"{b[0]:.3f} (tone {b[1]:.2f}, phase {b[2]:.2f}, gain {b[3]:.1f})"
    print(f"   unchanged {like(H, S):.3f}; overload alone {show(fit(S, TONE, (0,), GN))}; tone alone {show(max((like(H + bp(l * np.sin(2 * np.pi * (TONE * tt + p)), 60, 3500), S), l, p, 1) for l in LV for p in np.arange(0, 1, .02)))}")
    B = fit(S, TONE, LV, GN); print(f"   both, start: {show(B)}; control with 1,194 Hz {show(fit(S, 1194, LV, GN))}")
    print(f"   the same settings on the end, phase searched: {max(like(make(B[1], p, B[3]), E) for p in np.arange(0, 1, .02)):.3f}; unchanged {like(H, E):.3f}")
    print("G2. PARTS OF THE TONE IN THE PAUSE, 14.6 to 16.3 s, against the tone itself"); y = x[int(14.6 * R):int(16.3 * R)]; t = np.arange(len(y)) / R; m = np.clip(B[1] * B[3] * np.sin(2 * np.pi * TONE * t), -1, 1); w = np.hanning(len(y))
    part = lambda v, k: abs((v * w * np.exp(-2j * np.pi * k * TONE * t)).sum()); print("   measured", " ".join(f"{k * TONE:.0f} Hz {db(part(y, k) / part(y, 1)):.1f} dB" for k in (2, 3, 5, 7)), "; predicted", " ".join(f"{k * TONE:.0f} Hz {db(part(m, k) / part(m, 1)):.1f} dB" for k in (3, 5, 7)))
    hh, _ = np.histogram(x[20 * R:33 * R], 60, (-1.2, 1.2)); print("   heights of the wave, 20 to 33 s, share in 60 steps from -1.2 to 1.2, per mille:", " ".join(f"{v:.0f}" for v in hh / hh.sum() * 1000))
