"""Measures the 19 frames in CRIMP and RECOVER, and the sound beside them.   python3 describe.py CRIMP RECOVER HANDSHAKE(a video with it, ZUFCHO)"""
import subprocess, sys
import numpy as np
from scipy.signal import butter, sosfiltfilt, fftconvolve
np.set_printoptions(linewidth=220, suppress=True)
ORDER = "ABCADCACCDCCACBECDD"


def video(p, w):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(b, "u1").reshape(-1, w * w * 3 // 2)
    return a[:, :w * w].reshape(-1, w, w).astype(float), a[:, w * w:]


def sound(p):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-ac", "2", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, "f4").reshape(-1, 2).T.astype(float)


c, cu = video(sys.argv[1], 50); r, ru = video(sys.argv[2], 52); full = r; r = r[:, 1:51, 1:51]
like = lambda a, b: np.corrcoef(a.ravel(), b.ravel())[0, 1]
for name, f, u, k in (("CRIMP", c, cu, 0), ("RECOVER", r, ru, 120)):
    q = f[k:k + 19]; d = np.array([[np.abs(a - b).mean() for b in q] for a in q]); same = np.array([[x == y for y in ORDER] for x in ORDER]); off = ~np.eye(19, dtype=bool)
    print(f"{name}: frames {k} to {k + 18}, {k / 30:.3f} to {(k + 19) / 30:.3f} s; of {len(f)} frames at 30 a second")
    print("  mean difference of two frames, levels of 255: same letter, at most %.3f; other letter, at least %.3f" % (d[same & off].max(), d[~same].min()))
    print("  color: largest distance from gray", int(np.abs(u[k:k + 19].astype(int) - 128).max()))
    lit = (q.max(0) > 60); y, x = np.nonzero(lit); print(f"  points ever brighter than 60: {lit.sum()} of 2500, rows {y.min()}-{y.max()}, columns {x.min()}-{x.max()}")
    for l in "ABCDE": m = q[[i for i in range(19) if ORDER[i] == l]]; print(f"    {l}: frames {[i + k for i in range(19) if ORDER[i] == l]}, points brighter than 60: {(m.mean(0) > 60).sum()}, brightest {m.max():.0f}")
    print("  frame before:", "none" if k == 0 else "%.1f" % f[k - 1].mean(), "| frame after: mean %.2f, brightest %.0f" % (f[k + 19].mean(), f[k + 19].max()))
print("likeness of the 19 frames in both: %.3f; per frame" % like(c[:19], r[120:139]), [round(like(c[i], r[120 + i]), 2) for i in range(19)])
print("frame 139 of RECOVER is picture C: mean difference from frame 138 %.3f, from frame 136 %.3f" % (np.abs(r[139] - r[138]).mean(), np.abs(r[139] - r[136]).mean()))
for name, p, k in (("CRIMP", sys.argv[1], 0), ("RECOVER", sys.argv[2], 120)):
    s = sound(p); print(f"{name}: loudness (root mean square, 1 is full) in steps of two frames from frame {k - 4 if k else 0}, left and right")
    a = max(0, k - 4) * 1470
    for ch in s: print("  ", np.array([np.sqrt(np.mean(ch[i:i + 2940] ** 2)) for i in range(a, (k + 24) * 1470, 2940)]).round(3))
band = butter(4, [60, 3500], "band", fs=44100, output="sos"); h = sosfiltfilt(band, sound(sys.argv[3])[1])[int(2.81 * 44100):int(3.79 * 44100)]
for name, p in (("CRIMP", sys.argv[1]), ("RECOVER", sys.argv[2])):
    for n, ch in zip(("left", "right"), sound(p)):
        x = sosfiltfilt(band, ch); best = []
        for part, t in (("whole", h), ("first part", h[:18081]), ("second part", h[18081:])):
            t = t - t.mean(); e = np.sqrt(np.maximum(np.convolve(np.cumsum(x ** 2), [1], "same")[len(t) - 1:] - np.concatenate([[0], np.cumsum(x ** 2)[:-len(t)]]), 1e-9))
            z = np.abs(fftconvolve(x, t[::-1], "valid")) / e / np.linalg.norm(t); z[e < e.max() / 100] = 0; best.append(f"{part} {z.max():.2f} at {z.argmax() / 44100:.2f} s")
        print(f"sound handshake in {name}, {n}:", "; ".join(best))
