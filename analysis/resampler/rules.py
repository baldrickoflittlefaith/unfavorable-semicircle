"""rules.py [LSR_FOLDER [OUT.npz]]: step 1. What each published resampler does to a sound of a low rate, calculated from the numbers in its source code (addresses: sources.txt).
Unit u = frequency / half the value rate: u = 1 is the highest pitch the values can hold, u above 1 is their mirror image. Every rule is one weighting curve h(t), t in values; its pitch curve is H(u).
LSR_FOLDER holds libsamplerate's three coefficient files as text; without it those three rules are read from lsr_curves.npz, written by the first run."""
import sys, os, re, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); dB2 = 20 * np.log10(2); I0 = np.i0
def kbeta(att, tr):                                                              # filter.c, lsx_kaiser_beta
    C = [(-6.784957e-10, 1.02856e-05, .1087556, -.8988365 + .001), (-6.897885e-10, 1.027433e-05, .10876, -.8994658 + .002), (-1.000683e-09, 1.030092e-05, .1087677, -.9007898 + .003), (-3.654474e-10, 1.040631e-05, .1087085, -.8977766 + .006), (8.106988e-09, 6.983091e-06, .1091387, -.9172048 + .015), (9.519571e-09, 7.272678e-06, .1090068, -.9140768 + .025), (-5.626821e-09, 1.342186e-05, .1083999, -.9065452 + .05), (-9.965946e-08, 5.073548e-05, .1040967, -.7672778 + .085), (1.604808e-07, -5.856462e-05, .1185998, -1.34824 + .1), (-1.511964e-07, 6.363034e-05, .1064627, -.9876665 + .18)]
    r = np.log2(tr / .0005); i = min(max(int(r), 0), 9); j = min(max(1 + int(r), 0), 9); p = lambda c: ((c[0] * att + c[1]) * att + c[2]) * att + c[3]; return p(C[i]) + (p(C[j]) - p(C[i])) * (r - int(r))
to3 = lambda a: (1.6e-6 * a - 7.5e-4) * a + .646
def soxr(bits, end=None):                                                        # first stage, twice the rate: rate.h dft_stage_init and filter.c lsx_design_lpf. bits 28 = "Best", 20 = "High", 16 = SoX -m; end = pass-band end
    rej = bits * dB2; Fp = end or 1 - .05 / to3(rej); att = (bits + 1) * dB2 + dB2 + 20 * np.log10(2); tr = .5 * (1 - Fp) / 2; Fc = .5 - tr
    b = kbeta(att, tr * .5 / Fc); a = ((.0007528358 - 1.577737e-05 * b) * b + .6248022) * b + .06186902; n = int(np.ceil(a / tr + 1)); n = (n + 4 - 2) // 4 * 4 + 1; m = n - 1; z = np.arange(n) - .5 * m
    return z / 2, 2 * np.where(z == 0, Fc, np.sin(Fc * np.pi * z) / np.where(z == 0, 1, np.pi * z)) * I0(b * np.sqrt(1 - (z / (.5 * m + .5)) ** 2)) / I0(b), .5
def fine(half, f, N=256): t = np.arange(-half * N, half * N + 1) / N; return t, f(t), 1 / N
def libresample(mult): w = (mult - 1) / 2; return fine(int(w), lambda t: .9 * np.sinc(.9 * t) * I0(6 * np.sqrt(np.maximum(1 - (t / w) ** 2, 0))) / I0(6))   # resample_open: Rolloff .9, Beta 6
def swr(t): x = np.floor(np.abs(t)); y = np.sinc(t) * I0(9 * np.sqrt(np.maximum(1 - (t / 16) ** 2, 0))); return y / I0(9)                                    # resample.c: 32 taps, no lowering of the edge when the rate goes up, Kaiser 9
def cubic(t): a = np.abs(t); f = lambda k, x: 0 * x; return np.where(a < 1, 1 - a / 2 - a ** 2 + a ** 3 / 2, np.where(a < 2, 1 - 11 / 6 * a + a ** 2 - a ** 3 / 6, 0))
RULES = {"libsoxr best (Audacity export; SoX -v)": lambda: soxr(28), "libsoxr high (SoX -h, its default)": lambda: soxr(20), "SoX -m (95%, 16 bits)": lambda: soxr(16), "libsoxr medium (Audacity playback; SoX -l)": lambda: soxr(16, 1385 / 2048), "libsoxr low (cubic)": lambda: fine(2, cubic),
 "libresample high (Audacity to 2.0.2)": lambda: libresample(35), "libresample fast": lambda: libresample(11), "libsamplerate best": "high", "libsamplerate medium": "mid", "libsamplerate fastest": "fastest", "swresample default (FFmpeg)": lambda: fine(16, swr), "straight lines": lambda: fine(1, lambda t: 1 - np.abs(t)), "each value held": lambda: fine(1, lambda t: np.where(np.abs(t) < .5, 1., np.where(np.abs(t) == .5, .5, 0.)))}
def lsr(q):
    if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]) and "rules" in sys.argv[0]:
        s = open(f"{sys.argv[1]}/lsr-{q}{'_qual' if q != 'fastest' else ''}_coeffs.h").read(); s = re.sub(r"/\*.*?\*/", "", s, flags=re.S); s = s[s.index("=") + 1:]; v = np.array(re.findall(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?", s), float); inc = int(v[0]); c = v[1:]; k = max(1, inc // 128); t = np.arange(0, len(c), k); return np.r_[-t[:0:-1], t] / inc, np.r_[c[t][:0:-1], c[t]], k / inc
    z = np.load(HERE + "/lsr_curves.npz"); return z[q + "_t"], z[q + "_h"], float(z[q + "_d"])
def curve(name): r = RULES[name]; return lsr(r) if isinstance(r, str) else r()
def H(name, u): t, h, d = curve(name); u = np.atleast_1d(u); g = np.concatenate([np.cos(np.pi * np.outer(x, t)) @ h for x in np.array_split(u, max(1, len(u) * len(t) // 4000000 + 1))]) * d; return g / (h.sum() * d)
def point(u, y, lev): i = np.flatnonzero(y < lev); return np.nan if not len(i) or not i[0] else float(np.interp(-lev, [-y[i[0] - 1], -y[i[0]]], [u[i[0] - 1], u[i[0]]]))
if __name__ == "__main__":
    if len(sys.argv) > 1: np.savez_compressed(HERE + "/lsr_curves.npz", **{q + k: v for q in ("high", "mid", "fastest") for k, v in zip(("_t", "_h", "_d"), lsr(q))})
    u = np.arange(0, 3.0001, .0005); K = {}; print("rule | where it falls by 0.5, 3, 6, 20, 40, 60 dB (share of half the value rate) | swing up to u = 0.6 (dB) | loudest beyond 1.02, 1.1 and 1.5 (dB)")
    for n in RULES:
        y = 20 * np.log10(np.abs(H(n, u)) + 1e-12); K[n] = y; a = y[u <= .6]; print(f"{n:44s}", *(f"{point(u, y, -v):7.4f}" for v in (.5, 3.0103, 6, 20, 40, 60)), f"| {a.max() - a.min():6.3f} |", *(f"{y[u >= v].max():7.1f}" for v in (1.02, 1.1, 1.5)))
    print("\nOUR installed ffmpeg against the calculated curves: one spike at 5,000 values a second taken to 44,100; largest difference (dB) where the curve is above -60 dB, up to u = 2")
    for n, o in (("libsoxr best (Audacity export; SoX -v)", "resampler=soxr:precision=28"), ("libsoxr high (SoX -h, its default)", "resampler=soxr:precision=20"), ("swresample default (FFmpeg)", "resampler=swr")):
        z = np.zeros(20000, "<f8"); z[10000] = 1; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", "5000", "-ac", "1", "-i", "-", "-af", "aresample=44100:" + o, "-f", "f64le", "-"], input=z.tobytes(), capture_output=True, check=True).stdout, "<f8"); X = np.abs(np.fft.rfft(x)) / 8.82; v = np.fft.rfftfreq(len(x), 1 / 44100) / 2500; k = v < 2; c = 20 * np.log10(np.abs(H(n, v[k])) + 1e-12); m = 20 * np.log10(X[k] + 1e-12); g = c > -60; print(f"{n:44s} {np.abs(c - m)[g].max():.3f}; -3 dB at {point(v[k], m, -3.0103):.4f}")
