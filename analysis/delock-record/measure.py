"""Figures after the verdict (no marks): python measure.py SOUNDS VIDEO KIND(D|R) > measure-KIND.txt"""
import sys, numpy as np, lib
SND, V, K = sys.argv[1:4]; x = lib.load(V); y = lib.load(f"{SND}/h1.wav"); rec = lib.Record(y); F = lib.fit(x, rec, K); s, p, c = F["s"], F["p"], F["c"]; hop = .01
print(f"line from the first 100 s: record second = video second / {s:.5f} + {c:.3f}; pitch {p:.2f} semitones; video {len(x)/lib.SR:.2f} s, record {rec.len:.2f} s")
C, df = lib.spec(x, hop, s); L = int(lib.PIECE / hop); T = []
for j in range(0, len(C) - L + 1, 500):                       # where every piece of the whole video lies, and its own pitch
    b = (-9,)
    for q in np.arange(p - .4, p + .41, .05):
        N = lib.notes(C[max(j - 250, 0):j + L + 250], df, hop, q)[min(j, 250):][:L]; m = rec.match(N, hop); z = int(round(j + c / hop)); lo = max(z - 60, 0); u = m[lo:z + 61]
        if len(u) and u.max() > b[0]: b = (float(u.max()), float(q), (lo + int(u.argmax()) - z) * hop, j * hop + 5)
    if b[0] > -9: T.append(b)
T = np.array(T); t, d, w = T[:, 3], T[:, 2], T[:, 0]; ok = np.abs(d - np.median(d)) < .3
print("pieces of 10 s, middle in the video's time over its length | off the line | own best pitch | likeness")
for a in T: print(f"   {a[3]*s:7.1f} s  {a[2]:+.2f} s  {a[1]:+.2f}  {a[0]:.3f}")
g = np.polyfit(t[ok], d[ok], 1); e = d[ok] - np.polyval(g, t[ok]); s2 = s / (1 + g[0]); c2 = c + g[1]; q3 = np.polyfit(t[ok], d[ok], 3); e3 = d[ok] - np.polyval(q3, t[ok])
print(f"line through the whole length ({ok.sum()} of {len(T)} pieces): record second = video second / {s2:.5f} + {c2:.3f}; so the video starts at {c2:.2f} s and ends at {len(x)/lib.SR/s2+c2:.2f} s of {rec.len:.2f}")
print(f"   distance from it: middle {np.median(np.abs(e)):.3f} s, largest {np.abs(e).max():.3f} s; from a slow curve: middle {np.median(np.abs(e3)):.3f}, largest {np.abs(e3).max():.3f} s")
print(f"   pitch of the pieces: middle {np.median(T[ok,1]):.2f}, first third {np.median(T[:len(T)//3,1]):.2f}, last third {np.median(T[-len(T)//3:,1]):.2f}; tempo alone would give {-12*np.log2(s2):.2f}")
N = lib.notes(C, df, hop, p); B = lib.notes(*lib.spec(y, hop, 1.), hop, 0.); N = N - N.mean(1, keepdims=True); B = B - B.mean(1, keepdims=True); n = 300; print("stretches of 3 s: video second | likeness at the fitted place | highest of 60 places 1 to 30 s away at each side | level of video, record (dB)")
lv = lambda v, a, b: 10 * np.log10((v[max(int(a * lib.SR), 0):max(int(b * lib.SR), 1)] ** 2).mean() + 1e-12); low = []
def like(j, z): A, D = N[j:j + n], B[z:z + n]; return float((A * D).sum() / np.sqrt((A ** 2).sum() * (D ** 2).sum()))
for j in range(0, len(N) - n + 1, n):
    z = int(round(j + (c + np.polyval(q3, np.clip(j * hop + 1.5, t[ok].min(), t[ok].max()))) / hop)); at = [z + k for k in range(-5, 6) if 0 <= z + k <= len(B) - n]; far = [z + k for k in list(range(-3000, -99, 50)) + list(range(100, 3001, 50)) if 0 <= z + k <= len(B) - n]
    u = max([like(j, a) for a in at], default=np.nan); f = max(like(j, a) for a in far) if far else np.nan; flag = "" if u > f else "  <- not above"; low.append(flag != "")
    print(f"   {j*hop*s:6.1f}  {u:+.3f}  {f:+.3f}  {lv(x, j*hop*s, (j+n)*hop*s):6.1f} {lv(y, z*hop, (z+n)*hop):6.1f}{flag}")
print(f"{sum(low)} of {len(low)} stretches are not above their surroundings")
print("level of the record at its beginning and end, dB, every second:", *[f"{lv(y, a, a+1):.0f}" for a in range(8)], "...", *[f"{lv(y, a, a+1):.0f}" for a in range(int(rec.len) - 12, int(rec.len))])
