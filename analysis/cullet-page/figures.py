"""Three pictures and one sound for the page on CULLET. From the project folder:
nice python -B analysis/cullet-page/figures.py TEXT CAGES.json REPLAYED.json
TEXT: cullet_C.txt of analysis/sound-files/cullet_read.py. The two .json files: work folder of analysis/cullet-blender/run.sh."""
import sys, re, json, subprocess; sys.path[:0] = ["analysis/shorter-pages", "analysis/cullet-blender"]
from kit import *; O2 = "analysis/cullet-page/"; VIDEO = "one-offs/ot-channel/♐♐CULLET.mp4"
C = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(int); b = open(sys.argv[1], "rb").read(); L = b.split(b"\r\n"); starts = np.cumsum([0] + [len(l) + 2 for l in L])
# a face whose six lines agree with the video, large and wide enough to be seen: the first after 0:40:00 that meets the limits
def fit(g):
    try: t = np.array([[int(x) for x in L[6 * g + k].split(b",")] for k in range(6)])
    except ValueError: return None
    if t.shape != (6, 3) or np.abs(t - C[6 * g:6 * g + 6]).max() > 2 or (t[2] != t[3]).any() or (t[0] != t[5]).any(): return None
    q = t[[0, 1, 2, 4]].astype(float); side = np.linalg.norm(q - np.roll(q, -1, 0), axis=1); u, s, w = np.linalg.svd(q - q.mean(0)); xy = (q - q.mean(0)) @ w[:2].T; d = np.roll(xy, -1, 0) - xy; e = np.roll(d, -1, 0); c = d[:, 0] * e[:, 1] - d[:, 1] * e[:, 0]
    return (t, xy) if side.min() > 3 and s[1] > 4 and abs(np.sign(c).sum()) == 4 else None
g = next(g for g in range(12000, 79000) if fit(g)); t, xy = fit(g); f0 = 6 * g; print("face", g, "frames", f0, "to", f0 + 5, "| time %.1f s | video" % (f0 / 30), C[f0:f0 + 6].tolist(), "| text", t.tolist())

im, d = sheet(980); X = (20, 130, 445, 760)
for x, h in zip(X, ("", "video", "sound", "corner")): words(d, x, 48, h, DIM, 36)
for k in range(6):
    y = 70 + k * 68; c = C[f0 + k]; d.rectangle([20, y, 105, y + 58], fill=tuple(int(v) for v in c)); words(d, 130, y + 43, ", ".join(map(str, c)), INK, 38); words(d, 445, y + 43, L[f0 + k].decode(), GREEN, 38); n = (1, 2, 3, 3, 4, 1)[k]; words(d, 800, y + 43, str(n), ORANGE if k in (3, 5) else INK, 42)
    if k in (3, 5): words(d, 840, y + 43, "again", ORANGE, 36)
r = 300 / np.ptp(xy, 0).max(); p = (xy - (xy.max(0) + xy.min(0)) / 2) * r + (500, 740); P = [tuple(v) for v in p]; d.polygon([P[0], P[1], P[2]], fill="#1d3f63"); d.polygon([P[2], P[3], P[0]], fill="#5a3216"); d.line(P + [P[0]], fill=INK, width=5); d.line([P[0], P[2]], fill=DIM, width=4)
m = p.mean(0)
for k, v in enumerate(p): z = v + (v - m) / np.linalg.norm(v - m) * 46; ring(d, *v, 9, INK, 9); d.text(tuple(z), str(k + 1), font=font(46), fill=INK, anchor="mm")
words(d, 20, 600, "frames 1 to 3", BLUE, 36); words(d, 20, 646, "frames 4 to 6", ORANGE, 36); im.save(O2 + "six-frames.png", optimize=True)

# the sound of the first of these lines
a, z = starts[f0], starts[f0 + 1] + 1; t0 = .049 + a / 300; SR = 44100
snd = lambda s, l: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.4f" % s, "-i", VIDEO, "-t", str(l), "-map", "a:0", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4") * 128 + 128
w = snd(t0 - 2, 4); s = b[a - 450:a + 450]; want = np.frombuffer(s, np.uint8).astype(float); mid = 147 * np.arange(900); best = max((np.corrcoef(w[o + mid], want)[0, 1], o) for o in range(0, len(w) - 147 * 900 - 1)); print("sound: %d characters laid on the wave, correlation %.3f, middle of the first at %.3f s" % (900, best[0], t0 - 2 + best[1] / SR))
o = best[1] + 147 * 450; n = z - a - 1; s = b[a:a + n]; im, d = sheet(560); U = lambda v: 480 - (v - 0) * 6.4; dx = 880 / n
for v in (10, 48, 57): d.line([100, U(v), 990, U(v)], fill="#3a3a38", width=2); words(d, 88, U(v) + 12, str(v), DIM, 34, "rs")
for k in range(n):
    x = 100 + (k + .5) * dx; ch = chr(s[k]); c = GREEN if ch.isdigit() else DIM; words(d, x, 60, {"\r": "CR", "\n": "LF"}.get(ch, ch), c, 44 if ch not in "\r\n" else 34, "ms")
    d.line([100 + k * dx, 90, 100 + k * dx, 500], fill="#242422", width=2)
pts = [(100 + (j / 147 + .5) * dx, U(w[o + j])) for j in range(-73, 147 * n - 73)]; d.line(pts, fill=ORANGE, width=5, joint="curve"); words(d, 100, 545, "%d characters, %.3f seconds" % (n, n / 300), DIM, 34); im.save(O2 + "one-line.png", optimize=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%d" % t0, "-i", VIDEO, "-t", "15", "-map", "a:0", "-map_metadata", "-1", "-b:a", "128k", O2 + "cullet-from-%d-s.mp3" % t0], check=True)

# the 280 faces of the 20 blocks, sent and made
from hash import groups
A = groups([c for p, c, w in json.load(open(sys.argv[2])) if 6 <= p <= 25]); B = groups(json.load(open(sys.argv[3]))); print("280 faces, block and kind the same in both lists:", sum(tuple(x[:2]) == tuple(y[:2]) for x, y in zip(A, B)))
col = {"0": "#b5b5b2", "0-1": BLUE, "1-2": ORANGE, "2-3": GREEN, "3": "#f3e06a"}; nm = (("0", "squares"), ("0-1", "lower sides"), ("1-2", "middle sides"), ("2-3", "upper sides"), ("3", "lids")); im, d = sheet(1130); x = 20
for i, (k, h) in enumerate(nm): x, y = (20 + i * 330, 1060) if i < 3 else (20 + (i - 3) * 330, 1110); ring(d, x + 10, y - 12, 8, col[k], 8); words(d, x + 32, y, h, INK, 34)
for y0, G, h in ((60, A, "CULLET, as sent"), (560, B, "Blender 4.2.23, made by this project")):
    words(d, 20, y0 - 15, h, INK, 38); d.rectangle([80, y0, 990, y0 + 400], outline="#3a3a38", width=2)
    for v in (1, 10, 20): words(d, 68, y0 + 400 - v * 19 + 12, str(v), DIM, 34, "rs")
    for i, q in enumerate(G): ring(d, 95 + i * 3.17, y0 + 400 - (q[1] + 1) * 19, 6, col[str(q[0])], 6)
words(d, 80, 1008, "face 1", DIM, 34); words(d, 990, 1008, "face 280", DIM, 34, "rs"); im.save(O2 + "block-order.png", optimize=True)
