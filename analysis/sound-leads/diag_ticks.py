"""Question 2, step 1: does every short pulse of DIAGONAL hold a tick?   PY -B diag_ticks.py WORK > diag_ticks.txt   (WORK gets temporary files)"""
import subprocess, sys, numpy as np
from pathlib import Path
from scipy.signal import resample_poly, butter, sosfiltfilt
P = Path(__file__).resolve().parents[2]; W = Path(sys.argv[1]); S = 44100
def dec(f, *a): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *a, "-i", str(f), "-map", "0:a:0", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout, "<f4").astype("f8")
def cross(x): q = x > 0; c = np.flatnonzero(q[1:] != q[:-1]); return c + x[c] / (x[c] - x[c + 1]), q[c + 1]
def rate(t, R):   # sharpest rate for the crossing times
    s = [abs(np.exp(2j * np.pi * t * r / S).mean()) for r in R]; i = int(np.argmax(s)); return R[i], s[i]
def report(name, x, R=np.arange(801.9, 802.3, .0002)):
    t, up = cross(x); r, s = rate(t, R); T = S / r; a, b = t[:-1] / T, t[1:] / T; u = up[:-1]; d = b - a; e = 2 / T
    print("%s: %d crossings, high %.1f%% of the time; sharpest rate %.4f (%.3f, where 1 = all at one phase)" % (name, len(t), 100 * (x > 0).mean(), r, s)); G = np.arange(0, 1, .01)
    def hold(m): return np.array([(np.floor(b[m] - g + e) >= np.ceil(a[m] - g - e)).mean() for g in G]) if m.any() else np.zeros(100)
    h = len(a) // 2; first = np.arange(len(a)) < h
    for k, m in (("pulses", u & (d < .9)), ("gaps", ~u & (d < .9)), ("both, 1st half", first & (d < .9)), ("both, 2nd half", ~first & (d < .9))): v = hold(m); print("   %-15s shorter than 0.9 tick: %5d; phase held by most %.2f: %.4f; phase half a tick off: %.4f; expected from their widths alone %.3f" % (k, m.sum(), G[v.argmax()], v.max(), v[(v.argmax() + 50) % 100], np.minimum(1, d[m] + 2 * e).mean() if m.any() else 0))
    c = ((a + b) / 2)[u & (d < .4)] % 1; print("   middle of pulses shorter than 0.4 tick (%d): share by tenths of a tick" % len(c), (np.histogram(c, 10, (0, 1))[0] / max(1, len(c))).round(3).tolist()); return r, t
if __name__ == "__main__":
    x = dec(next((P / "one-offs/second-channel").glob("*DIAGONAL*")), "-t", "212"); x = x[int(.01 * S):int(210.02 * S)]; report("DIAGONAL", x)
    lib = {"SQEN": dec(P / "one-offs/second-channel/SQEN.mp4", "-ss", "5", "-t", "4")[:168000], "noise": np.random.default_rng(1).normal(size=168000)}; lib["low noise"] = sosfiltfilt(butter(2, .1, output="sos"), lib["noise"])
    for n, v in lib.items():
        v = v[:60000]; k = np.arange(int(len(v) * S / 802.1087) - 60) * 802.1087 / S; i = k.astype(int); f = k - i; v = v - np.quantile(v, .875); v = v / v.std()
        up = resample_poly(np.pad(v, 50, mode="edge"), 16, 1)[50 * 16:]; sm = np.interp(k * 16, np.arange(len(up)), up)
        for kind, y in (("held", v[i]), ("lines", v[i] * (1 - f) + v[np.minimum(i + 1, len(v) - 1)] * f), ("smooth", sm)):
            y = np.clip(y * 200, -1, 1).astype("<f4"); (W / "m.f32").write_bytes(y.tobytes()); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", str(W / "m.f32"), "-c:a", "libvorbis", "-q:a", "3", str(W / "m.ogg")], stdin=subprocess.DEVNULL); report("model %s, %s" % (n, kind), dec(W / "m.ogg"))
