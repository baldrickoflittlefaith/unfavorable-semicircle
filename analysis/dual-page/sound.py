"""The sound of DUAL for the page: the readings in order of time, and three drawings. Written on 25 December 2026.
From the project folder: nice PYTHON -B analysis/dual-page/sound.py viewer/mp4/series/dual-5.mp4 > analysis/dual-page/sound.txt     (numpy, Pillow, matplotlib for the font)
1. Every held letter as in analysis/mnat-repo/dual_levels.py (same smoothing, limits and unit), grouped wherever more than 3 seconds separate two of them. 2. Lengths of the bursts of noise.
3. One turn of the noise against the sentence, with the blur learned only from the steps between held letters (the method of analysis/mnat-repo/words/dual_fast.py)."""
import subprocess, sys, numpy as np; sys.path.insert(0, "analysis/shorter-pages"); from kit import sheet, font, BG, INK, DIM, ORANGE, BLUE, GREEN
def words(d, x, y, t, c=INK, n=36, a="ls"): d.text((x, y), t, font=font(n), fill=c, anchor=a, stroke_width=6 if a != "ls" else 0, stroke_fill=BG)
OUT, S, un = "analysis/dual-page/", "THERE IS ALWAYS MORE ", .0026521; W = S.replace(" ", "")
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", sys.argv[1], "-vn", "-af", "pan=mono|c0=c0", "-ar", "1000", "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, "<f4").astype(float)
z = np.convolve(x, np.ones(50) / 50, "same")[::5]; sd = np.array([z[i:i + 40].std() for i in range(0, len(z) - 40, 20)]); fl = sd < .0012; L = []; i = 0
while i < len(fl):
    j = i
    while j < len(fl) and fl[j] and abs(z[j * 20:j * 20 + 40].mean() - z[i * 20:i * 20 + 40].mean()) < .0018: j += 1
    if j - i >= 6 and abs(z[i * 20 + 20:j * 20 + 10].mean()) > .09: L.append((i * .1, (j - i) * .1, 128 + z[i * 20 + 20:j * 20 + 10].mean() / un))
    i = max(j, i + 1)
G = [[L[0]]]
for a, b in zip(L, L[1:]): G.append([b]) if b[0] - a[0] - a[1] > 3 else G[-1].append(b)
T = ["".join(chr(round(v)) for _, _, v in g) for g in G]; mmss = lambda s: "%d:%02d" % (s // 60, s % 60)
print("length %.1f s | held letters %d | mean miss from a whole number %.3f, largest %.3f" % (len(x) / 1000, len(L), np.mean([abs(v - round(v)) for *_, v in L]), max(abs(v - round(v)) for *_, v in L)))
for g, t in zip(G, T): print("  %7.1f s  %6s  %s" % (g[0][0], mmss(g[0][0]), t))
whole = sum(t.count(W) for t in T); print("whole sentences without a break:", whole, "| broken in two by noise:", sum(a + b == W for a, b in zip(T, T[1:])), "| other pieces:", [t for a, t, b in zip([""] + T, T, T[1:] + [""]) if W not in t and a + t != W and t + b != W])
st = [g[0][0] for g in G]; en = [g[-1][0] + g[-1][1] for g in G]; print("from one reading to the next, s:", np.diff(st).round(1)); print("noise between readings, s:", (np.array(st[1:]) - np.array(en[:-1])).round(1), "| first noise ends at %.1f s" % st[0])
# drawing 1: the whole soundtrack in two rows
im, d = sheet(560); words(d, 40, 52, "Machine noise", ORANGE); words(d, 330, 52, "Held letters", BLUE)
for r in range(2):
    y, X = 130 + 215 * r, lambda s: 40 + (s - 2000 * r) * 920 / 2000; a, b = 2000 * r, min(2000 * (r + 1), 3960.6); d.rectangle([X(a), y, X(b), y + 90], fill=ORANGE)
    for s, e in zip(st, en):
        s, e = max(s, a), min(e, b)
        if e > s: d.rectangle([X(s), y, X(e), y + 90], fill=BLUE)
    for m in range(0, 67, 5):
        if a <= m * 60 <= a + 2000: d.line([X(m * 60), y + 94, X(m * 60), y + 106], fill=DIM, width=3); words(d, min(X(m * 60), 925), y + 142, "%d:00" % m, DIM, 34, "ms") if m % 10 == 0 else 0
words(d, 40, 540, "First cut into a sentence: %s" % mmss(en[T.index("THEREISA")]), INK, 34); im.save(OUT + "sound-track.png", optimize=True)
# drawing 2: one reading, letters large enough for a phone
g = G[1]; t0 = g[0][0]; im, d = sheet(560); X = lambda s: 95 + (s - t0) * 870 / 33; Y = lambda v: 500 - (v - 62) * 14.5
for v in (65, 70, 75, 80, 85, 90): d.line([95, Y(v), 970, Y(v)], fill="#2c2c2b", width=2); words(d, 78, Y(v) + 12, str(v), DIM, 34, "rs")
q = np.arange(int((t0 - .1) * 200), int((g[-1][0] + g[-1][1]) * 200)); d.line([(X(k / 200), Y(128 + z[k] / un)) for k in q if 128 + z[k] / un > 60], fill=BLUE, width=6, joint="curve")
for s, e, v in g: words(d, X(s + e / 2 + .1), Y(v) - 16, chr(round(v)), INK, 42, "ms")
words(d, 95, 546, "33 seconds, from %s" % mmss(t0), DIM, 34); im.save(OUT + "sound-letters.png", optimize=True)
# drawing 3: one turn of the noise and the sentence
c = 56.6926; per = 2919 * c; N = [31, 35, 33, 34, 35, 35, 38, 38, 29, 40, 27, 35, 39, 35, 40]; w = np.hanning(52)[1:-1]; w /= w.sum(); y0 = np.convolve(x, w, "same") / un
u = y0[131000:136500]; TH = 131000 + [i for i in range(1000, len(u) - 1500) if u[i] > -50 >= u[i + 1] and abs(u[i - 900:i - 300] + 44).max() < .6 and abs(u[i + 300:i + 900] + 56).max() < .6][0]
A = np.mean([y0[int(TH + k * per) - int(1500 * c):int(TH + k * per) + int(560 * c)] for k in range(8, 13)], 0); y = A[(np.arange(int(len(A) / (c / 8))) * c / 8).astype(int)]; k0 = 12000
s = np.repeat(np.array([ord(a) for a in "".join(a * k for a, k in zip(W[:16], [29] + N))], float) - 128, 8); a0 = k0 - 232; tp = np.arange(-40, 41, 2); sel = np.arange(a0 + 60, a0 + len(s) - 60)
M = np.stack([s[sel - a0 - k] for k in tp], 1); B = M.T @ M; h = np.linalg.solve(B + 1e-4 * np.trace(B) / len(tp) * np.eye(len(tp)), M.T @ y[sel]); K = np.zeros(168)
for k, v in zip(tp, h): K[k % 168] += v
e = k0 - 31 * 8 - 504; f = y[e - 168 * 60:e].reshape(60, 168).mean(0); raw = np.repeat([float(ord(t) - 128) for t in S], 8); m = np.real(np.fft.ifft(np.fft.fft(raw) * np.fft.fft(K)))
miss, j = min((np.sqrt(np.mean((np.roll(f, -8 * j) - m) ** 2)), j) for j in range(21)); f = np.roll(f, -8 * j); print("one turn of the noise: spread %.2f; the blurred sentence misses by %.2f" % (f.std(), miss))
im, d = sheet(760); X = lambda k: 95 + k * 870 / 168; Y = lambda v: 640 - (v + 128 - 30) * 8.6
for v in (32, 50, 70, 90): d.line([95, Y(v - 128), 970, Y(v - 128)], fill="#2c2c2b", width=2); words(d, 78, Y(v - 128) + 12, str(v), DIM, 34, "rs")
for k, t in enumerate(S): d.line([X(8 * k), Y(raw[8 * k]), X(8 * k + 8), Y(raw[8 * k])], fill="#8a8a87", width=5); words(d, X(8 * k + 4), 690, t if t != " " else "–", INK, 38, "ms")
d.line([(X(k + .5), Y(v)) for k, v in enumerate(m)], fill=BLUE, width=13, joint="curve"); d.line([(X(k + .5), Y(v)) for k, v in enumerate(f)], fill=ORANGE, width=5, joint="curve")
words(d, 95, 50, "Measured noise", ORANGE, 34); words(d, 390, 50, "Blurred sentence", BLUE, 34); words(d, 705, 50, "Letters as stored", "#b5b5b2", 34); words(d, 95, 744, "One turn: 1.19 seconds. – is a space", DIM, 34); im.save(OUT + "sound-loop.png", optimize=True)
