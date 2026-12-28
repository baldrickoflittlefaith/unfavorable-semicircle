"""The 61 interruptions a second in RELOCK's sound: how long, where, and whether the beat is kept across the whole video.
Run from the project folder: python -B analysis/relock-page/gate.py"""
import subprocess, glob, numpy as np
f = glob.glob("one-offs/second-channel/RELOCK*.webm")[0]; sr = 44100; W = 10
raw = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-f", "f32le", "-"], stdout=subprocess.PIPE); n = W * sr; NB = 48; rate = 61.0
H = []; t = 0
while len(c := raw.stdout.read(n * 8)) == n * 8:
    x = np.frombuffer(c, "<f4").reshape(-1, 2); ph = (np.arange(t, t + n) * rate / sr % 1 * NB).astype(int); e = abs(x); H.append([[np.median(e[ph == b, s]) for b in range(NB)] for s in (0, 1)]); t += n
H = np.array(H); print("windows of 10 s:", len(H), "; one period is 1/61 s = 16.39 ms, cut into 48 parts of 0.34 ms")
Z = H / np.median(H, axis=2, keepdims=True); A = Z.mean(1); low = A.argmin(1)
print("quietest part of the period, one number each 10 s:", low.tolist())
C = np.exp(2j * np.pi * np.arange(NB) / NB); p = np.unwrap(np.angle((np.maximum(0, .5 - A) * C).sum(1))) / 2 / np.pi; ok = np.isfinite(p)
q = np.polyfit(np.arange(len(p)), p, 1); print("centre of the quiet part drifts by", round(q[0], 5), "periods in 10 s, so the rate is", round(61 + q[0] / W, 4), "; farthest from a straight line", round(abs(p - np.polyval(q, np.arange(len(p)))).max() * 1000 / 61, 2), "ms")
D = np.array([np.roll(A[i], NB // 2 - int(round((np.polyval(q, i) % 1) * NB))) for i in range(len(A))]); m = np.median(D, 0); print("typical loudness by part of the period, quiet part in the middle (1 = middle value):", [round(float(v), 2) for v in m])
print("share of the period under 0.1:", (m < .1).mean().round(3), " under half:", (m < .5).mean().round(3), "; windows whose quietest part is under 0.1:", (D[:, NB // 2 - 6:NB // 2 + 7].min(1) < .1).sum(), "of", len(D), "; under 0.2:", (D[:, NB // 2 - 6:NB // 2 + 7].min(1) < .2).sum())
off = (np.polyval(q, 0) % 1)          # where the quiet part is centred, in periods
# second reading: every period on or off.  A period runs from one quiet part to the next
raw = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-ac", "2", "-f", "s16le", "-"], stdout=subprocess.PIPE).stdout
x = np.frombuffer(raw, "<i2").reshape(-1, 2); K = int(len(x) * 61 / sr) - 1; a = ((np.arange(K) + off + .15) * sr / 61).astype(int); w = int(sr / 61 * .7)
lev = np.array([np.sqrt((x[i:i + w].astype(float) ** 2).mean(0)).max() for i in a]) / 32768; dead = lev < .01
e = np.flatnonzero(np.diff(np.r_[0, dead.astype(int), 0])); s, z = e[::2], e[1::2]
print("\nperiods:", K, "; silent (louder side under 0.01):", int(dead.sum()), "; levels between 0.005 and 0.02:", int(((lev > .005) & (lev < .02)).sum()))
print("silent runs, by length in periods:", dict(zip(*[v.tolist() for v in np.unique(z - s, return_counts=True)])))
# a break: silent runs with one sounding period between them
B = []; i = 0
while i < len(s):
    if i + 1 < len(s) and s[i + 1] - z[i] <= 1: B.append((s[i], z[i] - s[i], z[i + 1] - s[i + 1])); i += 2
    else: B.append((s[i], z[i] - s[i], 0)); i += 1
D = [b for b in B if b[2]]; c = np.array([b[0] + b[1] for b in D]); print("silent runs in pairs around one sounding period:", len(D), "; other runs:", len(B) - len(D), "of which one period long:", sum(b[1] == 1 for b in B if not b[2]))
print("pairs, as time in s: silent periods before + after; distance of the sounding period from the last one, in periods")
print(" ".join(f"{(k + off) / 61:.1f}:{b[1]}+{b[2]};{d}" for b, k, d in zip(D, c, np.r_[0, np.diff(c)])))
g = np.diff([b[0] for b in B if not b[2] and b[1] == 1]); v, m = np.unique(g, return_counts=True); print("distance between neighbouring single silent periods, most frequent (periods, times):", sorted(zip(v.tolist(), m.tolist()), key=lambda u: -u[1])[:12])
y = dead.astype(float) - dead.mean(); ac = np.fft.irfft(abs(np.fft.rfft(y, 1 << 18)) ** 2)[:700]; ac /= ac[0]; top = [k for k in range(5, 690) if ac[k] == ac[max(0, k - 5):k + 6].max()]; print("the pattern of silent periods repeats best after (periods, likeness):", [(k, round(float(ac[k]), 2)) for k in sorted(top, key=lambda k: -ac[k])[:12]])
np.save(__import__("sys").argv[1], lev) if len(__import__("sys").argv) > 1 else None
