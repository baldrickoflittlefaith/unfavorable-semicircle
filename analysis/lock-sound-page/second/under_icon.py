"""Is Doom 3's program under Hearthstone's icon at 2:10 in LOCK? Question and mark: CHECKS.txt. From the project's top folder:
  ffmpeg -nostdin -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le LOCK.f32
  nice python3 -B analysis/lock-sound-page/second/under_icon.py LOCK.f32 Hearthstone.exe DOOM3.exe
The programs are build 9166 and version 1.3.1. They are read as numbers, never run."""
import sys, numpy as np
from scipy.fft import rfft, irfft
R = 48000; S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); H = np.fromfile(sys.argv[2], "u1").astype(float); D = np.fromfile(sys.argv[3], "u1").astype(np.float32)
P = 32.697826; K = 8; L = 40; less = lambda v: v - np.convolve(v, np.ones(9) / 9, "same")
B = less(D).astype(np.float32); n = len(B); Z = 2 ** int(np.ceil(np.log2(n + 8000))); F = rfft(B, Z); c1 = np.r_[0, np.cumsum(B, dtype=float)]; c2 = np.r_[0, np.cumsum(B.astype(float) ** 2)]
def left(t):                       # 4 s of the left side, averages of 8 samples
    a = t * R; return np.asarray(S[a:a + 4 * R, 0], float).reshape(-1, K).mean(1)
def wave(t, off):                  # Hearthstone's bytes at the same moments, and at 40 delays to either side
    s = t * R // K + np.arange(-L, 4 * R // K + L); b = 11236451 - 1 - (s * K // 32) + off; return H[np.clip(b, 0, len(H) - 1)] - 128
def rest(t, off):
    y = left(t); h = wave(t, off); X = np.stack([h[k:k + len(y)] for k in range(2 * L + 1)] + [np.ones(len(y))], 1); w = np.linalg.lstsq(X, y, rcond=None)[0]; r = y - X @ w; return r, 1 - r.var() / y.var()
def seek(v, t):                    # the remainder at Doom 3's clock, against every byte of its program
    m = int(4 * R / P); c = np.r_[0, np.cumsum(v)]; q = less(np.diff(np.interp(np.arange(m + 1) * P / K, np.arange(len(c)), c))); q -= q.mean(); q /= np.sqrt((q ** 2).sum()); va = c2[m:] - c2[:-m] - (c1[m:] - c1[:-m]) ** 2 / m; out = []
    for p in (q[::-1], q):
        r = irfft(F * np.conj(rfft(p.astype(np.float32), Z)), Z)[:n - m + 1]; r = np.where(va > m * .5, r / np.sqrt(np.maximum(va, 1)), 0); k = int(r.argmax()); s = r.copy(); s[max(0, k - 2000):k + 2000] = 0; out.append((k, r[k], s.max()))
    return out, round(5836800 - (t - 2.64) * R / P - m)
def line(t, name, v, more=""):
    (a, b), want = seek(v, t); ok = abs(a[0] - want) <= 3; print(f"{t:5} s {name:22} byte {a[0]:8} likeness {a[1]:.2f}, elsewhere {a[2]:.2f} | calculated {want}, off by {a[0] - want:+} | not reversed {b[1]:.2f} {more}", "FOUND" if ok else ""); return ok
r, e = rest(130, 0); line(130, "as heard", left(130)); line(130, "Hearthstone removed", r, f"| Hearthstone explains {e:.2f}")
r, e = rest(130, 100003); line(130, "control: wrong bytes", r, f"| explains {e:.2f}")
print("ALL FORTY"); g = [0, 0]
for t in range(50, 1650, 40): r, e = rest(t, 0); g[0] += line(t, "as heard", left(t)); g[1] += line(t, "Hearthstone removed", r, f"| Hearthstone explains {e:.2f}")
print("found as heard", g[0], "| with Hearthstone removed", g[1])
