# Written separately from engine.py: own decoding, scipy resampling, one plain band-pass that leaves out the steady tone, ordinary correlation, no equaliser.
# Each line: the first sound slowed by many factors, and its best place in ten seconds or so of the second soundtrack. Run from the project folder: PYTHON -B analysis/sn-samples/lead_check.py
import numpy as np, subprocess, glob
from fractions import Fraction
from scipy.signal import fftconvolve, butter, sosfiltfilt, resample
SR = 8820
def rd(p, ch): f = glob.glob(p)[0]; return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c%d" % ch, "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
bp = lambda x, a, b: sosfiltfilt(butter(4, (a, b), "band", fs=SR, output="sos"), x)
B2, R32, R16, B14 = "stabilitory-newing-BELT/⊕BELT 2.mp4", "stabilitory-newing-BROTHER/⊕ BROTHER 32-*.webm", "stabilitory-newing-BROTHER/⊕ BROTHER 16-*.webm", "stabilitory-newing-BELT/⊕BELT 14.mp4"
def test(name, a, ca, t0, t1, b, cb, s0, s1, r0, lo, hi):
    x = rd(a, ca); y = rd(b, cb); y = bp(y, lo, hi)[int(s0 * SR):int(s1 * SR)]; print(name)
    pad = int(.05 * SR); w = x[int(t0 * SR) - pad:int(t1 * SR) + pad]
    def best(r, rev=False):
        z = resample(w, int(round(len(w) * r))); z = bp(z, lo, hi); k = int(pad * r); z = z[k:-k]; z = z[::-1] if rev else z; z = z - z.mean(); n = len(z); c = fftconvolve(y, z[::-1], "valid"); q = np.cumsum(np.r_[0, y * y]); s = np.cumsum(np.r_[0, y]); e = q[n:] - q[:-n] - (s[n:] - s[:-n]) ** 2 / n; v = np.where(e > 1e-3 * e.max(), c / np.sqrt(np.maximum(e, 1e-12) * (z @ z)), 0); return v.max(), s0 + v.argmax() / SR
    for r in (1.2, r0 * .97, r0 * .99, r0, r0 * 1.01, r0 * 1.03, r0 * 1.25, r0 * 1.6): print("  %.4f times slower: %.3f at %.3f s" % ((r,) + best(r)))
    g = [(best(r)[0], r) for r in np.exp(np.arange(np.log(1.02), np.log(9), .003)) if abs(np.log(r / r0)) > .01]; print("  any other speed from 1.02 to 9: best %.3f at %.4f;  backwards %.3f" % (*max(g), best(r0, True)[0]), flush=True)
test("BELT 2 left at 328.17 s, in BELT 2 left, 360-370 s", B2, 0, 328.17, 328.32, B2, 0, 360, 370.4, 2 ** (14 / 12), 80, 900)
test("BROTHER 32 left at 1.15 s, in BELT 2 left, 300-310 s", R32, 0, 1.15, 1.33, B2, 0, 300, 310, 1.4373, 80, 900)
test("the same, in BELT 14 left, 63-73 s", R32, 0, 1.15, 1.33, B14, 0, 63, 73, 1.4373, 80, 900)
test("the same, in BROTHER 32 left, 40-50 s", R32, 0, 1.15, 1.40, R32, 0, 40, 50, 2 ** (5 / 12), 80, 900)
test("the same, in BROTHER 16 left, 0-10 s", R32, 0, 1.15, 1.40, R16, 0, 0, 10, 2 ** (5 / 12), 80, 900)
