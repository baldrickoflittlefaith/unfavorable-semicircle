"""Do the BELT soundtracks 4, 14, 15 and 9 follow one another (mnat's order)?
The music repeats itself every few seconds, so likeness alone proves nothing.  Settled in advance: if B goes on where A stops, B's first seconds, found again in A's last 40 s, lie a whole number of loops before A's end,
less one small overlap that is the SAME at every true join (the files' own padding).  Music that only shares loops gives any remainder between 0 and the loop.
  python3 -I belt_joins.py PROJECT"""
import sys, subprocess, glob, numpy as np
P = sys.argv[1]; R = 22050; ids = [0, 1, 2, 4, 5, 6, 9, 14, 15, 16, 19]; A = {}
for i in ids: A[i] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", glob.glob(f"{P}/stabilitory-newing-BELT/*BELT {i}.mp4")[0], "-ac", "2", "-ar", str(R), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2)[:, 0].astype(float)
def slide(q, x):                                  # likeness of q with every place of x
    n = len(x) + len(q); c = np.fft.irfft(np.fft.rfft(x, n) * np.conj(np.fft.rfft(q - q.mean(), n)), n)[:len(x) - len(q) + 1]; s = np.cumsum(np.r_[0, x]); s2 = np.cumsum(np.r_[0, x * x]); m = len(q); v = s2[m:] - s2[:-m] - (s[m:] - s[:-m]) ** 2 / m
    return c / np.sqrt(np.maximum(v, 1e-9) * ((q - q.mean()) ** 2).sum())
def loop(x):                                      # the loop of the last 40 s
    y = x[-40 * R:]; f = np.fft.irfft(np.abs(np.fft.rfft(y - y.mean(), 2 * len(y))) ** 2)[:len(y)]; f /= f[0]; f = f * len(y) / (len(y) - np.arange(len(y)) + 1.); k = int(np.argmax(f[2 * R:12 * R])) + 2 * R; return k, f[k]
k, sc = loop(A[14]); k = k / 2 if k > 8 * R else k; print(f"the loop, measured at the end of 14: {k / R:.4f} s (likeness {sc:.2f}); it is used for all pairs"); T = []
for a in ids:
    for b in ids:
        if a == b: continue
        c = np.nan_to_num(slide(A[b][R // 2:3 * R], A[a][-40 * R:])); j = int(np.argmax(c)); d = (40 * R - j + R // 2) % k; T.append((round(float(c[j]), 2), a, b, round(d / R * 1000, 1)))
T.sort(reverse=True); print("the 16 pairs whose start is found best near the other's end: (likeness, first, second, overlap in ms after whole loops; anything from 0 to %.0f is possible)" % (k / R * 1000))
for t in T[:16]: print("  ", t)
print("the four in mnat's order:", [t for q in ((4, 14), (14, 15), (15, 9)) for t in T if t[1:3] == q])
