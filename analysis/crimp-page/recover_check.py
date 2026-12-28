"""RECOVER measured again, and its spot of light beside CRIMP's.   python3 recover_check.py RECOVER.webm CRIMP.webm   (ffmpeg, numpy)"""
import subprocess, sys, numpy as np
def run(p, *a): return subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, *a, "-"], capture_output=True, check=True).stdout
def vid(p, n): return np.frombuffer(run(p, "-f", "rawvideo", "-pix_fmt", "rgb24"), "u1").reshape(-1, n, n, 3).astype(float)
r, c = vid(sys.argv[1], 52), vid(sys.argv[2], 50); print("frames", r.shape, c.shape)
s = np.frombuffer(run(sys.argv[1], "-f", "f32le"), "<f4").reshape(-1, 2).astype(float); L, R = s.T; FS = 44100
print("left-right likeness %.3f" % np.corrcoef(L, R)[0, 1], "| left repeats:", [(k, round(float(np.corrcoef(L[:k], L[m * k: m * k + k][:k])[0, 1]) if len(L) >= (m + 1) * k else float(np.corrcoef(L[: len(L) - m * k], L[m * k:])[0, 1]), 3)) for k in [76268] for m in (1, 2, 3)])
on = np.flatnonzero(np.convolve(np.abs(R) > .1, np.ones(200), "same") > 5); g = np.flatnonzero(np.diff(on) > 2000); a = np.r_[on[0], on[g + 1]]; b = np.r_[on[g], on[-1]]
for i, j in zip(a, b):
    y = R[i + 800: j - 800]; S = np.abs(np.fft.rfft((y - y.mean()) * np.hanning(len(y)), 2 ** 19)); print("right tone %.2f to %.2f s, mean %.3f, pitch %.1f Hz" % (i / FS, j / FS, y.mean(), S.argmax() * FS / 2 ** 19))
sat = (r.max(3) - r.min(3)).mean((1, 2)); print("first frame of the blue picture:", int(np.flatnonzero(sat > 60)[0]), "= %.2f s" % (np.flatnonzero(sat > 60)[0] / 30)); d = np.abs(np.diff(r, axis=0)).mean((1, 2, 3)); print("first change of over 20 in the picture: frame", int(np.flatnonzero(d > 20)[0]) + 1, "= %.2f s" % ((np.flatnonzero(d > 20)[0] + 1) / 30))
def spots(v, frames): return [(int(k), [(int(y), int(x)) for y, x in np.argwhere(v[k].mean(2) > 90)]) for k in frames if 0 < (v[k].mean(2) > 90).sum() < 9 and (v[k].mean(2) > 25).sum() < 25]
A, B = spots(r, range(208)), spots(c, list(range(22)) + list(range(2600, 2700)))
print("RECOVER, frames with one small spot (row, column from 0):", A); print("CRIMP, the same:", B)
