"""Three drawings and one clip for the page on HARVEST's soundtrack, from the public videos and two saved files. From the project folder, about 3 minutes and 700 MB:
   python analysis/harvest-sound-page/drawings.py HARVEST.webm REDLOC.webm DELOCK.mp4 > analysis/harvest-sound-page/drawings.txt
1. timeline.png       every layer on one time line. Times: analysis/harvest-elsewhere/plays.tsv; voice and handshake: the table on the page
2. redloc-line.png    one single play (1:59:33) in pieces of 8 s, searched for in REDLOC and in DELOCK. Method of harvest_layers.py
3. heights.png        ten minutes without louder sounds, 8:00 to 8:10: how high the point after the number 32,767 stands. Method of analysis/harvest-bytes/levels.py
4. tones-29-seconds.mp3   seconds 146 to 175 of the averaged first tone recording"""
import sys, subprocess, numpy as np; sys.path[:0] = ["analysis/shorter-pages"]
from kit import *; HV, RL, DL = sys.argv[1:4]; O = "analysis/harvest-sound-page/"; TR = "#242424"
def out(im, n): im.save(O + n, optimize=True); print(n, im.size)

# 1. time line
Z = [l.rstrip().split("\t") for l in open("analysis/harvest-elsewhere/plays.tsv") if l.split("\t")[0] in ("long", "early", "late")]
X = lambda s: 20 + s / 35000 * 960; END = 33854; im, d = sheet(1130); F = 36
def silent(y, h):
    a, b = int(X(END)) + 1, int(X(35000)); t = Image.new("RGB", (b - a, h + 1), BG); e = ImageDraw.Draw(t); [e.line([x, h, x + h, 0], fill="#777777", width=2) for x in range(-h - 2, b - a, 12)]; im.paste(t, (a, y))
def lane(y, t, h=64):
    words(d, 20, y - 14, t, INK, F); d.rectangle([X(0), y, X(END), y + h], fill=TR)
    silent(y, h)
for k, y, c, t in (("long", 60, BLUE, "Long recording, with REDLOC's sound"), ("early", 200, ORANGE, "First tone recording"), ("late", 340, GREEN, "Second tone recording")):
    lane(y, t)
    for n, s, e, a, *_ in Z:
        if n == k: a = X(float(s) + float(a)); d.rectangle([a, y, max(X(float(e)), a + 3), y + 64], fill=c)
y = 480; lane(y, "Slowest layer: one recording, 70.56 times slower", 84); A, B = 12216, 21654
for a, b, c, t in ((0, A, ORANGE, "first tones"), (A, B, "#d8d8d5", "200 Hz tone"), (B, END, GREEN, "second tones")): d.rectangle([X(a) + (a > 0) * 2, y, X(b), y + 84], fill=c); d.text((X(((24496 if a == B else a) + b) / 2), y + 42), t, font=font(F), fill="#0c0c0c", anchor="mm")
d.rectangle([X(24273), y, X(24496), y + 84], fill=TR)   # no slowest layer from 6:44:33 to 6:48:16
y = 700; words(d, 20, y - 62, "Voice", INK, F); d.rectangle([X(0), y, X(END), y + 50], fill=TR)
V = [(1.15, "G")] + [(t, "C") for t in (417, 738, 2108, 4129, 12076, 15606, 17073, 22414, 22832, 23138, 23585, 23932)]
for t, _ in V: d.rectangle([X(t) - 2, y, X(t) + 2, y + 50], fill=INK)
d.rectangle([X(1025) - 2, y, X(1025) + 2, y + 50], outline=DIM); d.rectangle([X(16930) - 2, y, X(16997) + 2, y + 50], fill=INK)
for x, t in ((20, "G"), (62, "C"), (X(4129) - 12, "C"), (X(12076) - 12, "C"), (X(15606) - 12, "C"), (X(16930) - 4, "A–Z, 0–9"), (X(22414) + 6, "5 × C")): d.text((x, y - 12), t, font=font(F), fill=INK, anchor="ls")
silent(y, 50); y = 860; words(d, 20, y - 14, "Handshake", INK, F); d.rectangle([X(0), y, X(END), y + 50], fill=TR); [d.rectangle([X(t) - 2, y, X(t) + 2, y + 50], fill=INK) for t in (0.5, 3424.6, 7957.6, 10543, 24272)]; silent(y, 50)
for h in range(10): d.line([X(h * 3600), 940, X(h * 3600), 956], fill=DIM, width=3); d.text((X(h * 3600), 984), str(h), font=font(F), fill=DIM, anchor="mm")
words(d, 20, 1050, "Hours into the video. Hatched at the right end:", DIM, F); words(d, 20, 1100, "silence, 9:24:14 to 9:43:20", DIM, F); out(im, "timeline.png")

# 2. one play against REDLOC and DELOCK
src = open(O + "harvest_layers.py").read(); G = {"__name__": "x"}; exec(src[:src.index("if len(sys.argv) < 3")], G); read, even, best, R = G["read"], G["even"], G["best"], G["RATE"]
play = read(HV, start=7173.113, seconds=549); im, d = sheet(1240)
for y0, nm, f, q, c in ((90, "REDLOC", RL, 2.0503, BLUE), (650, "DELOCK", DL, 3.1236, ORANGE)):
    w = even(read(f, 1 / q)); P = []
    for a in range(3, 541, 8): P.append((a, best(w, even(play[a * R:(a + 8) * R]))[0]))
    P = np.array(P); off = P[:, 1] - P[:, 0]; k = max((abs(off - o) < .15).sum() for o in off); print(nm, "%d of %d pieces of 8 s within 0.15 s of one line (time in the slowed video); %d within 1 s" % (k, len(P), max((abs(off - o) < 1).sum() for o in off)))
    H = 400; x = lambda t: 150 + t / 560 * 810; yy = lambda s: y0 + H - s / 280 * H; words(d, 20, y0 - 28, f"{nm}: {k} of {len(P)} pieces on one line", INK, 40)
    for s in (0, 100, 200): d.line([150, yy(s), 960, yy(s)], fill="#333333", width=2); d.text((135, yy(s)), str(s), font=font(F), fill=DIM, anchor="rm")
    for a, b in P: d.ellipse([x(a) - 8, yy(b / q) - 8, x(a) + 8, yy(b / q) + 8], fill=c)
    for t in (0, 200, 400): d.text((x(t), y0 + H + 36), str(t), font=font(F), fill=DIM, anchor="mm")
words(d, 20, 1160, "Across: seconds into HARVEST's recording", DIM, F); words(d, 20, 1210, "Up: best place, seconds into the other video", DIM, F); out(im, "redloc-line.png")

# 3. heights after the number 32,767
SP, PH, T0, N = 8.82, 2.47, 28800, 600; raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", HV, "-map", "0:a:0", "-ac", "1", "-af", f"atrim=start_sample={T0 * 44100}:end_sample={(T0 + N) * 44100 + 100}", "-f", "s16le", "-"], stdout=subprocess.PIPE, check=True).stdout
z = np.frombuffer(raw, "<i2").astype(float); s = np.arange(N * 5000) * SP + PH; i = s.astype(int); w = s - i; y = z[i] * (1 - w) + z[i + 1] * w
h = np.bincount((y.astype(int) + 32768) // 100, minlength=656); fl, ce = (h[:328].argmax() + .5) * 100 - 32768, (h[328:].argmax() + 328.5) * 100 - 32768; y = (y - fl) / (ce - fl) * 100; H = []; PK = []
for o in range(8):                                     # the true start of each 8 is the one at which the pattern floor, floor, peak, floor is common
    q = y[o:len(y) - 8 + o][:(len(y) - 8) // 8 * 8].reshape(-1, 8); m = (q[:, 0] < 4) & (q[:, 1] < 4) & (q[:, 3] < 4) & (abs(q[:, 2] - 71) < 4); print("start", o, "%d lone peaks" % m.sum()); H.append(q[m, 4]); PK.append(q[m, 2])
n = [len(a) for a in H]; b = np.argsort(n)[-2:]; print("starts used", sorted(b.tolist())); H, PK = np.concatenate([H[k] for k in b]), np.concatenate([PK[k] for k in b])
c, e = np.histogram(H, np.arange(-3, 101, .1)); c = np.convolve(c, np.hanning(17), "same"); mid = (e[1:] + e[:-1]) / 2; tops = [mid[k] for k in range(30, len(c) - 30) if c[k] == c[k - 30:k + 31].max() and 7 < mid[k] < 76]
print(f"{len(H)} points after a lone peak; tops at", np.round(tops, 1).tolist(), "spacing %.2f%% (VOX 9.47, IMA 12.50)" % np.polyfit(range(len(tops)), tops, 1)[0])
im, d = sheet(760); n, e = np.histogram(H, np.arange(7, 100.5, .5)); x = lambda v: 20 + (v - 5) / 95 * 960; top = n[4:].max(); base = 620
for a, v in zip(e, n): d.rectangle([x(a), base - min(v / top, 1.05) * 300, x(a + .5), base], fill=BLUE)
words(d, 20, 50, "Heights allowed by IMA", INK, F); words(d, 20, 170, "Heights allowed by VOX", INK, F)
for k in range(1, 8): v = 1552 * (2 * k + 1) / 8 / 40.96; d.rectangle([x(v) - 4, 188, x(v) + 4, 240], fill=ORANGE); v = 32767 * (2 * k + 1) / 8 / 655.36; d.rectangle([x(v) - 4, 68, x(v) + 4, 120], fill="#d8d8d5")
d.text((980, 300), "Measured", font=font(F), fill=INK, anchor="rs"); d.line([20, base, 980, base], fill="#666666", width=2)
for v in (20, 40, 60, 80): d.text((x(v), base + 34), f"{v}%", font=font(F), fill=DIM, anchor="mm")
words(d, 20, 725, "Height of the point, share of the full range", DIM, F); out(im, "heights.png")

# 4. excerpt
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "146", "-i", "analysis/harvest-map/harvest-tone-recording-first-averaged.mp3", "-c:a", "libmp3lame", "-b:a", "128k", O + "tones-29-seconds.mp3"], check=True)
