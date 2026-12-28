"""Second check, from the video's sound straight to the file, with no code of the others. A stretch of 40 seconds is sampled 360 times a second, at eight moments within a value; every second value is one byte of the file, as A-law height with the top bit turned (7,200 bytes). It is sought in the WHOLE library by correlation. Then: is its place the one that the time in the video asks for (180 bytes a second)? Control: the stretch backwards.
   python lead_check.py libcef.dll VIDEO SECOND ..."""
import sys, subprocess, numpy as np
from scipy.signal import oaconvolve, resample_poly
def al(b):
    b ^= 0x55; e = (b >> 4) & 7; m = b & 15; v = (2 * m + 33) << (e - 1) if e else 2 * m + 1
    return (v if b & 128 else -v) / 4032
H = np.array([al(b ^ 128) for b in range(256)], "f4")[np.fromfile(sys.argv[1], np.uint8)]; print("library", len(H), "bytes"); n = 7200
cs = np.cumsum(np.r_[0, H.astype("f8")]); c2 = np.cumsum(np.r_[0, H.astype("f8") ** 2]); sd = np.sqrt(np.maximum((c2[n:] - c2[:-n]) - (cs[n:] - cs[:-n]) ** 2 / n, 1e-3)).astype("f4")
def seek(t):
    t = t - t.mean(); r = oaconvolve(H, (t[::-1] / np.sqrt((t * t).sum())).astype("f4"), "valid") / sd; i = int(np.argmax(r)); b = float(r[i]); r[max(0, i - 50):i + 50] = 0; return b, i, float(r.max())
L = []
for s in map(float, sys.argv[3:]):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(s), "-t", "41", "-i", sys.argv[2], "-map", "0:a:0", "-ac", "1", "-ar", "2880", "-f", "f32le", "-"], capture_output=True).stdout, "<f4"); best = max(((*seek(x[p::16][:n]), p) for p in range(16)), key=lambda q: q[0]); back = seek(x[best[3]::16][:n][::-1])
    L.append((s, best[1])); print(f"second {s:8.0f}: likeness {best[0]:.3f} at byte {best[1]:,}, next place {best[2]:.3f}; backwards {back[0]:.3f}", flush=True)
for (s, i), (u, j) in zip(L, L[1:]): print(f"from {s:.0f} to {u:.0f} s: {j - i:,} bytes, {(j - i) / (u - s):.4f} a second")
