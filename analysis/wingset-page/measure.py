"""WINGSET measured again with separate code. Marks in CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/wingset-page/measure.py > analysis/wingset-page/measure.txt      (numpy, scipy; ffmpeg)"""
import glob, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt
R = 44100; O = "one-offs/second-channel/"
def ff(f, *a): return subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", glob.glob(O + f)[0], *a, "-"], capture_output=True, check=True).stdout
def snd(f, ch=1): return np.frombuffer(ff(f, "-map", "0:a:0", "-ac", str(ch), "-f", "f32le"), np.float32).reshape(-1, ch).astype(float)
def bp(x, a, b): return sosfiltfilt(butter(4, [a, b], "band", fs=R, output="sos"), x)
db = lambda v: 20 * np.log10(np.maximum(v, 1e-9))
def lev(x, s=.01): n = int(round(s * R)); k = len(x) // n; return np.sqrt((x[:k * n].reshape(k, n) ** 2).mean(1))
def runs(on, gap):
    o = []
    for i in np.flatnonzero(on):
        if o and i - o[-1][1] <= gap + 1: o[-1][1] = i
        else: o.append([i, i])
    return o
PIT = (2000, 3170, 5070)
def score(x, f):
    n, h = 2205, 441; w = np.hanning(n); k = (len(x) - n) // h; q = np.arange(n) / R; c = [f] + [f + s * d for s in (-1, 1) for d in (150, 250, 350, 450)]
    E = np.array([w * np.exp(-2j * np.pi * (g + e) * q) for g in c for e in (-20, 0, 20)]).T; P = np.empty((k, len(c)))
    for i in range(0, k, 500): j = np.arange(i, min(k, i + 500)); P[j] = (np.abs(x[j[:, None] * h + np.arange(n)] @ E) ** 2).reshape(len(j), len(c), 3).sum(2)
    return 10 * np.log10(P[:, 0] + 1e-9) - 10 * np.log10(np.median(P[:, 1:], 1) + 1e-9)
def tones(x, f, t0=0): return [(t0 + a * .01 + .025, t0 + b * .01 + .025) for a, b in runs(score(x, f) >= 10, 2) if b - a + 1 >= 8]
show = lambda L: "; ".join(f"{a:.2f}-{b:.2f} s" for a, b in L) or "none"
if __name__ == "__main__":
    x = snd("WINGSET-*")[:, 0]; T = np.arange(len(x)) / R
    p = np.frombuffer(ff("WINGSET-*", "-map", "0:v", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "gray"), np.uint8).reshape(-1, 16, 16).astype(int)
    print("PICTURE\n  frames", len(p), "| seconds at 30 a second", round(len(p) / 30, 2)); s = p[:, 9:12, 3:6].mean((1, 2)); on = s > (s.min() + s.max()) / 2; e = np.flatnonzero(np.diff(on)) + 1; L = np.diff(np.r_[0, e, len(p)])
    print("  the square, rows 10 to 12, columns 4 to 6: dim", round(s[~on].min(), 1), "to", round(s[~on].max(), 1), "| bright", round(s[on].min(), 1), "to", round(s[on].max(), 1)); print("  stretches", len(L), L.tolist(), "| odd", int((L % 2).sum()), "| even", int((L % 2 == 0).sum()), "| divisor", np.gcd.reduce(L), "| starts", "bright" if on[0] else "dim", "ends", "bright" if on[-1] else "dim", "| bright frames", int(on.sum()), f"{100 * on.mean():.1f}%")
    d = p[on].mean(0) - p[~on].mean(0); print("  bright minus dim, average, rows 8 to 14 and columns 1 to 10:"); print("\n".join("    row %2d " % (r + 1) + " ".join(f"{v:5.0f}" for v in d[r, :10]) for r in range(7, 14)))
    out = np.ones((16, 16), bool); out[8:13, 2:7] = False; print("  largest average difference outside rows 9 to 13, columns 3 to 7:", round(np.abs(d[out]).max(), 1)); st = np.abs(np.diff(p, axis=0)).max((1, 2)); print("  steps in which any pixel changes:", int((st > 0).sum()), "| of them with the 42 changes:", int((st[e - 1] > 0).sum())); m = p[:, 2:5, 14:16]; print("  upper right, rows 3 to 5, columns 15 and 16: values", m.min(), "to", m.max())
    print("\nSOUND\n  seconds", round(len(x) / R, 2), "| at 0.99 of the limit or over", round(100 * (np.abs(x) >= .99).mean(), 2), "%"); v = lev(x); u = np.flatnonzero(v > 1e-3); print("  louder than -60 dB from", round(u[0] * .01, 2), "to", round((u[-1] + 1) * .01, 2), "s")
    l = db(lev(bp(x, 300, 3000))); med = np.median(l[:14100]); l3 = db(lev(bp(x, 1000, 3000))); m3 = np.median(l3[:14100]); pa = [(a, b) for a, b in runs(l3[:u[-1] + 1] < m3 - 20, 0) if b - a >= 5]; print(f"  1,000 to 3,000 Hz: usual {m3:.1f} dB; pauses 20 dB or more below it for 0.06 s or more: {len(pa)}, before 75 s {sum(a < 7500 for a, b in pa)}, 75 to 122 s {sum(7500 <= a < 12200 for a, b in pa)}, after {sum(a >= 12200 for a, b in pa)}"); print("   ", "; ".join(f"{a / 100:.2f}-{(b + 1) / 100:.2f}" for a, b in pa))
    lo = db(lev(bp(x, 5, 100))); hi = [i for a, b in pa for i in range(a, b + 1)]; print("  in these pauses the part below 100 Hz falls by", round(np.median(lo[:14100]) - np.median(lo[hi]), 1), "dB, the part from 1,000 to 3,000 Hz by", round(m3 - np.median(l3[hi]), 1), "dB")
    print("\nB. THE BEAT"); sm = np.convolve(l, np.ones(3) / 3, "same")
    def comb(P, t0, a, b): k = np.arange(np.ceil((a - t0) / P), np.floor((b - t0) / P) + 1); return sm[np.round((t0 + k * P) * 100).astype(int)]
    b = min((comb(P, t0, .3, 75).mean(), P, t0) for P in np.arange(1.85, 1.97, .0005) for t0 in np.arange(0, P, .01)); print(f"  fitted on 0.3 to 75 s: every {b[1]:.4f} s from {b[2]:.2f} s, mean level {b[0] - med:.1f} dB against the usual")
    for a, z in ((.3, 75), (75, 122), (122, 141.3)):
        q = comb(b[1], b[2], a, z); r = np.array([comb(b[1], b[2] + s, a, z).mean() for s in np.arange(.01, b[1], .01)]); print(f"  {a} to {z} s: {len(q)} places, mean {q.mean() - med:+.1f} dB, other phases {r.mean() - med:+.1f}; {100 * (r <= q.mean()).mean():.1f}% of them as low or lower; places 10 dB or more below usual {(q < med - 10).sum()}; lowest phase {np.r_[0, np.arange(.01, b[1], .01)][np.r_[q.mean(), r].argmin()]:.2f} s")
    for lab, a, z in (("last part alone", 122, 141.3), ("middle part alone", 75, 122), ("whole sound", .3, 141.3)): c = min((comb(P, t0, a, z).mean(), P, t0) for P in np.arange(1.85, 1.97, .0005) for t0 in np.arange(0, P, .01)); q = comb(c[1], c[2], a, z); k = round((a - c[2]) / c[1]); print(f"  later: {lab}: every {c[1]:.4f} s, mean {c[0] - med:.1f} dB, {(q < med - 10).sum()} of {len(q)} places 10 dB or more below usual; first place {c[2] + np.ceil((a - c[2]) / c[1]) * c[1]:.2f} s, the comb of the first part has one at {b[2] + round((c[2] + np.ceil((a - c[2]) / c[1]) * c[1] - b[2]) / b[1]) * b[1]:.2f} s")
    print("\nTHE TONE OF 0:46"); z = x * np.exp(-2j * np.pi * 215 * T); s = butter(3, 6, fs=R, output="sos"); g = 2 * np.abs(sosfiltfilt(s, z.real) + 1j * sosfiltfilt(s, z.imag))[::441]; c = np.median(g[4700:6050]); r = [q for q in runs(g > c / 2, 20) if q[1] - q[0] > 100]; print("  above half its usual height", round(c, 3), ":", [(round(i / 100, 2), round(j / 100, 2)) for i, j in r])
    def peak(a, b, f, w): y = x[int(a * R):int(b * R)]; G = np.abs(np.fft.rfft(y * np.hanning(len(y)), 1 << 20)); F = np.fft.rfftfreq(1 << 20, 1 / R); m = abs(F - f) < w; return F[m][G[m].argmax()]
    q = [peak(a, a + 1, 215, 15) for a in np.arange(46.5, 60.5, 1)]; print("  strongest pitch, whole", round(peak(46.3, 60.9, 215, 15), 2), "Hz; second by second", " ".join(f"{v:.1f}" for v in q), "| middle", round(np.median(q), 1))
    print("  other lines, in the pauses between 47 and 55 s: near 2,195 Hz", [round(peak(a, b, 2195, 40)) for a, b in ((49.75, 49.86), (50.3, 50.48), (51.6, 51.75), (52.17, 52.37), (54.1, 54.28))])
    print("\nA. LONE'S SHORT TONES"); y = snd("LONE*")[:, 0]
    for f in PIT: print(f"  {f} Hz | in LONE: {show([q for q in tones(y, f) if 20 < q[0] < 60])}"); print(f"          | in WINGSET 46 to 61.5 s: {show(tones(x[46 * R:int(61.5 * R)], f, 46))} | highest score there {score(x[46 * R:int(61.5 * R)], f).max():.1f} dB | elsewhere in WINGSET: {show([q for q in tones(x[:int(141.4 * R)], f) if not 46 <= q[0] < 61.5])}")
    PS = [(47.87, 47.98), (49.76, 49.9), (50.34, 50.49), (51.63, 51.78), (52.18, 52.35), (53.57, 53.68), (54.12, 54.27)]; F = np.arange((1 << 17) + 1) * R / (1 << 18)
    def pw(a, b): v = x[int(a * R):int(b * R)]; w = np.blackman(len(v)); return (np.abs(np.fft.rfft(v * w, 1 << 18)) * 2 / w.sum()) ** 2
    G = sum(pw(a, b) for a, b in PS) / len(PS); top = lambda f, w: (lambda m: (F[m][G[m].argmax()], 10 * np.log10(G[m].max())))(abs(F - f) < w)
    print("  later: average of 7 pauses, 47.9 to 54.3 s, strongest within 60 Hz of each pitch:", "; ".join(f"{f}: {top(f, 60)[0]:.0f} Hz, {top(f, 60)[1]:.0f} dB of the limit" for f in PIT), "| within 20 Hz:", "; ".join(f"{f}: {top(f, 20)[1]:.0f} dB" for f in PIT))
    pr = [(k, top(2405 * k - 215, 45), top(2405 * k + 215, 45)) for k in (1, 2, 3, 4)]; print("  later: pairs of lines:", "; ".join(f"{a[0]:.0f} and {b[0]:.0f} Hz ({a[1]:.0f}, {b[1]:.0f} dB): middle {(a[0] + b[0]) / 2:.0f} = {k} x {(a[0] + b[0]) / 2 / k:.0f}, half the distance {(b[0] - a[0]) / 2:.0f}" for k, a, b in pr), "| the tone itself", " %.1f Hz %.0f dB" % top(215, 20))
    H = {}
    for f, a, b_ in ((2000, 35.3, 35.5), (3170, 35.75, 36.2), (5070, 50.54, 50.64)): q = y[int(a * R):int(b_ * R)] * np.exp(-2j * np.pi * f * np.arange(int(b_ * R) - int(a * R)) / R); n = 1102; H[f] = 2 * np.median([abs(q[i:i + n].mean()) for i in range(0, len(q) - n + 1, n)])
    print("  height in LONE, 1 = the limit:", {f: round(float(v), 3) for f, v in H.items()}); rng = np.random.default_rng(1); n = int(.12 * R); q = np.arange(n) / R; w = np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / (.005 * R))
    for f in PIT:
        o = []
        for g in (0, 6, 12, 18, 24):
            k = 0
            for t in np.linspace(46.5, 60.5, 40): i = int(t * R); c = x[i - R // 2:i + n + R // 2].copy(); c[R // 2:R // 2 + n] += w * H[f] * 10 ** (-g / 20) * np.sin(2 * np.pi * f * q + rng.uniform(0, 6.28)); k += any(a < .56 and b_ > .56 for a, b_ in tones(c, f))
            o.append(f"-{g} dB {k}")
        print(f"  {f} Hz added at 40 places, found: {', '.join(o)}")
    print("\nHANDSHAKE (60 to 3,500 Hz)"); h = bp(snd("ZUFCHO*", 2)[:, 1], 60, 3500)[int(2.81 * R):int(3.79 * R)]; X = bp(x, 60, 3500); N = 1 << 23; Q = np.fft.rfft(X, N); c = np.r_[0, np.cumsum(X * X)]; en = np.sqrt((c[len(h):] - c[:-len(h)] + 1e-3) * (h @ h))
    for lab, k in (("forwards", h), ("backwards", h[::-1])): r = np.abs(np.fft.irfft(Q * np.conj(np.fft.rfft(k, N)), N)[:len(en)]) / en; print("  ", lab, "best likeness", round(r.max(), 3), "at", round(r.argmax() / R, 2), "s")
