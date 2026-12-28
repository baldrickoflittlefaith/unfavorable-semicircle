"""BROTHER: tests a, c and e.   PY brother.py PCM AVERAGES > brother.txt   AVERAGES: folder with first.f32 and second.f32, the averages of HARVEST's tone recording"""
from common import *; from scipy.signal import resample_poly, butter, sosfiltfilt, fftconvolve; from fractions import Fraction
D = 5.578579; A = {"3": 2.4671, "9": 232.9629}
def wave(x, a, n): return x[int(round(a * R)):][:int(n * R)]
def near(a, b, m=60): return max(np.corrcoef(a[m:-m], b[m + s:len(b) - m + s])[0, 1] for s in range(-m, m + 1, 3))
for n, side, K in (("3", 1, 38), ("3", 0, 38), ("9", 1, 24)):
    x = sound("b" + n, 2, side)
    for lab, o, w in (("pulse, 0.1 s before to 0.6 s after", -.1, .7), ("between, 1.2 to 3.2 s after", 1.2, 2.), ("between, 3.2 to 5.2 s after", 3.2, 2.)):
        c = lambda d: np.median([near(wave(x, A[n] + k * D + o, w), wave(x, A[n] + (k + 1) * D + o + d, w)) for k in range(0, K - 2)])
        q = [c(d) for d in np.linspace(-2, 2, 9) if d]; print(f"BROTHER {n} {'LR'[side]}, {lab}: likeness to the next {c(0):.3f}; at 8 other distances {min(q):.3f} to {max(q):.3f}", flush=True)
b3 = sound("b3", 2, 1); b9 = sound("b9", 2, 1); T = np.mean([wave(b3, A["3"] + k * D - .1, .7) for k in range(38)], 0); print(f"average pulse of 3 against that of 9 (places 14 to 23): {near(T, np.mean([wave(b9, A['9'] + k * D - .1, .7) for k in range(14, 23)], 0)):.3f}")
# e: the others, folded at D; and with the pulse of BROTHER 3 laid in
def seen(x, L):
    n = int(len(x) / R / L); m = int(L * R); f = np.median([x[int(k * L * R):][:m][::10] for k in range(n)], 0); f = np.r_[f, f[:len(T) // 10]]; t = T[::10] - T.mean(); N = fftconvolve(f, t[::-1], "valid"); c = np.r_[0, np.cumsum(f)]; c2 = np.r_[0, np.cumsum(f * f)]; k = len(t); v = np.sqrt(np.maximum(c2[k:] - c2[:-k] - (c[k:] - c[:-k]) ** 2 / k, 1e-9) * (t * t).sum()); return (N / v).max()
o = [L for L in np.linspace(4.5, 6.7, 41) if abs(L - D) > .02]
for n in ("0", "1", "2", "3", "5", "6", "9", "10", "13", "17"):
    for side in (1, 0):
        x = sound("b" + n, 2, side); r = f"BROTHER {n} {'LR'[side]}: pulse in the fold {seen(x, D):.2f}, highest at 40 other lengths {max(seen(x, L) for L in o):.2f}"
        if n not in ("3", "9") and side == 1:
            for g in (1, .5, .25, .1):
                y = x.copy()
                for k in range(65):
                    i = int((1.234 + k * D) * R); q = y[i:i + len(T)]; q += g * T[:len(q)]
                y = np.clip(y, -abs(x).max(), abs(x).max()); r += f"; laid in x{g}: {seen(y, D):.2f}"
        print(r, flush=True)
# c: HARVEST's tone recording as a wave
q = 4410; dn = lambda x: sosfiltfilt(butter(4, (60, 1500), "band", fs=q, output="sos"), resample_poly(x.astype(float), 1, 10))
V = {(n, s): dn(sound("b" + n, 2, s)) for n in ("3", "9") for s in (0, 1)}
for w in ("first", "second"):
    a = np.fromfile(sys.argv[2] + "/" + w + ".f32", "<f4"); a = dn(a); res = {}
    for sp in np.r_[1.00198, np.linspace(.97, 1.03, 200)]:
        z = np.interp(np.arange(0, len(a) - 1, 1 / sp), np.arange(len(a)), a); hi = 0
        for (n, s), y in V.items():
            F = 1 << 21; Y = np.fft.rfft(y, F); c = np.r_[0, np.cumsum(y * y)]
            for i in range(0, len(z) - 20 * q, 40 * q):
                p = z[i:i + 20 * q]; C = np.fft.irfft(Y * np.conj(np.fft.rfft(p, F)), F)[:len(y) - len(p)]; hi = max(hi, np.abs(C / np.sqrt(np.maximum(c[len(p):] - c[:-len(p)], 1e-6)[:len(C)] * (p * p).sum())).max())
        res[sp] = hi
    v = np.array(list(res.values())); print(f"HARVEST's {w} tones in BROTHER 3 and 9: highest likeness at 1.00198 times {v[0]:.3f}; at 200 other speeds highest {v[1:].max():.3f}, middle {np.median(v[1:]):.3f}", flush=True)
