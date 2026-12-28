"""Three drawings and one clip for the page on HARVEST's soundtrack. From the project folder, about 2 minutes and 200 MB:
   python analysis/harvest-sound-page/walk/figures.py HARVEST.webm > analysis/harvest-sound-page/walk/figures.txt
1. separate.png   seconds 146 to 175 of the first tone recording: one play, under the long recording, and the average of all plays
2. points.png     3 samples of the slowest layer near 8:02 as points; and what the number 32,767 gives as VOX, as IMA and in the video
3. one-play.mp3   the sound of the play in drawing 1
4. timeline.png   what plays when. Plays: plays.tsv; the 200 Hz part at normal speed: analysis/harvest-middle/CHECKS.txt; voice, handshake: the table on the page"""
import sys, subprocess, numpy as np; sys.path[:0] = ["analysis/shorter-pages"]
from kit import *; from scipy.signal import spectrogram
V = sys.argv[1]; O = "analysis/harvest-sound-page/walk/"; F = 36
def sound(f, r, *cut): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *cut, "-i", f, "-vn", "-ac", "1", "-ar", str(r), "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, "<f4").astype(float)
def out(im, n): im.save(O + n, optimize=True); print(n, im.size)

# 1. One play and the average. Play: plays.tsv, first tone recording from 15115.3395 s, so 4:14:21.3 is its second 146
r = 4410; im, d = sheet(1080)
for y0, t, w in ((70, "One play, 4:14:21 to 4:14:50", sound(V, r, "-ss", "15261.3395", "-t", "29")), (580, "Average of the plays", sound("analysis/harvest-map/harvest-tone-recording-first-averaged.mp3", r, "-ss", "146", "-t", "29"))):
    q, s, P = spectrogram(w, r, nperseg=1024, noverlap=896, nfft=8192); k = (q >= 30) & (q <= 380); P = 10 * np.log10(P[k] + 1e-14); P -= np.median(P)
    put(im, P[::-1] / 24 * 255, 100, y0, 880, 390, True); words(d, 100, y0 - 18, t, INK, 40)
    for f in (100, 200, 300): d.text((88, y0 + 390 - (f - 30) / 350 * 390), str(f), font=font(F), fill=DIM, anchor="rm")
    d.text((88, y0 + 20), "Hz", font=font(F), fill=DIM, anchor="rm")
for t in (150, 155, 160, 165, 170): d.text((100 + (t - 146) / 29 * 880, 1002), str(t), font=font(F), fill=DIM, anchor="mm")
words(d, 100, 1060, "Seconds into the first tone recording", DIM, F); out(im, "separate.png")

# 2. The points
src = open("analysis/harvest-shapes/harvest_vox.py").read(); G = {"__name__": "x"}; exec(src[:src.index("if len(sys.argv) < 2")], G)
T = 28920; y = G["points"](V, T, 120); c = np.bincount((y.astype(int) + 32768) // 100, minlength=656)
lo, hi = (c[:328].argmax() + .5) * 100 - 32768, (c[328:].argmax() + 328.5) * 100 - 32768; h = (y - lo) / (hi - lo) * 100
Q = h[1:1 + (len(h) - 1) // 8 * 8].reshape(-1, 2, 4); lone = (abs(Q[..., [0, 1, 3]]) < 4).all(-1) & (Q[..., 2] > 40)       # left and right number of each sample
z = Q[lone][:, 2]; b = np.bincount(z.round().astype(int), minlength=101); top = b[40:].argmax() + 40; print("lone peaks over 40%, any height:", len(z), "most frequent height", top, "%; 65 to 75%:", round(100 * np.mean(abs(z - 70) < 5), 1), "%; over 80%:", round(100 * np.mean(z > 80), 2), "%")
lone &= abs(Q[..., 2] - top) < 6                                             # taken as 32,767: around the most frequent height, wherever it is
print("samples", len(Q), "numbers with the pattern floor, floor, peak, floor:", lone.sum(), "of", lone.size, "mean heights", Q[lone].mean(0).round(1), "middle", np.median(Q[lone], 0).round(1))
def ima(codes, S=[7]):                                                       # IMA ADPCM, 89 sizes of step; only its largest matters here
    S = [7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 19, 21, 23, 25, 28, 31, 34, 37, 41, 45, 50, 55, 60, 66, 73, 80, 88, 97, 107, 118, 130, 143, 157, 173, 190, 209, 230, 253, 279, 307, 337, 371, 408, 449, 494, 544, 598, 658, 724, 796, 876, 963, 1060, 1166, 1282, 1411, 1552, 1707, 1878, 2066, 2272, 2499, 2749, 3024, 3327, 3660, 4026, 4428, 4871, 5358, 5894, 6484, 7132, 7845, 8630, 9493, 10442, 11487, 12635, 13899, 15289, 16818, 18500, 20350, 22385, 24623, 27086, 29794, 32767]
    v, row, o = 0, 0, []
    for k in codes:
        s = S[row]; m = (s >> 3) + (s >> 2 if k & 1 else 0) + (s >> 1 if k & 2 else 0) + (s if k & 4 else 0); v = max(-32768, min(32767, v - m if k & 8 else v + m)); row = max(0, min(88, row + G["MOVES"][k & 7])); o.append((v + 32768) / 655.35)
    return o
code = [15, 15, 7, 15] * 12; vx = (G["vox"](code)[-4:] + 2048) / 40.96; im4 = ima(code)[-4:]; print("32,767 as VOX", vx.round(1), "as IMA", np.round(im4, 1))
n = lone.sum(1); good = [i for i in range(1000, len(Q) - 3) if n[i:i + 3].sum() == 4 and n[i] == 2 and all(Q[i + j, k][[0, 1, 3]].max() > 25 for j in range(3) for k in range(2) if not lone[i + j, k])]; print("stretches of 3 samples with 4 such numbers and 2 that are clearly different", len(good)); a = good[0]; print("drawn: second %.4f of the video" % (T + (a * 8 + 1) / 5000))
raw = sound(V, 44100, "-ss", str(T + (a * 8 - 1) / 5000 - 5), "-t", "5.02")  # only for the line between the points
im, d = sheet(1160); base, H = 400, 270; X = lambda i: 60 + i * 38; Y = lambda v: base - v / 100 * H; e = h[1 + a * 8:1 + a * 8 + 24]
words(d, 20, 50, "The wave at 8:02:25, 1/208 of a second", INK, 40)
for k in range(3): d.rectangle([X(k * 8) - 16, base + 24, X(k * 8 + 7) + 16, base + 30], fill=DIM); d.text((X(k * 8 + 3.5), base + 58), f"sample {k + 1}", font=font(F), fill=DIM, anchor="mm")
d.line([20, Y(71), 980, Y(71)], fill="#777777", width=2); d.text((20, Y(71) - 8), "71%", font=font(F), fill=DIM, anchor="ls"); d.line([20, Y(0), 980, Y(0)], fill="#444444", width=2)
d.line([(X(i), Y(v)) for i, v in enumerate(e)], fill="#777777", width=4)
for i, v in enumerate(e): c = ORANGE if lone[a + i // 8, i % 8 // 4] else BLUE; d.ellipse([X(i) - 10, Y(v) - 10, X(i) + 10, Y(v) + 10], fill=c)
words(d, 20, 540, "Orange: four points of one number, 32,767", ORANGE, F)
words(d, 20, 635, "The number 32,767, as codes 15, 15, 7, 15", INK, 40); base, H = 1050, 330
for k, (t, z, c) in enumerate((("VOX", vx, INK), ("Measured", np.median(Q[lone], 0), ORANGE), ("IMA", im4, INK))):
    x0 = 60 + k * 320; q = [(x0 + j * 75, Y(v)) for j, v in enumerate(z)]; d.line([x0 - 30, Y(0), x0 + 255, Y(0)], fill="#444444", width=2); d.line(q, fill="#777777", width=4)
    for p in q: d.ellipse([p[0] - 11, p[1] - 11, p[0] + 11, p[1] + 11], fill=c)
    d.text((q[2][0], q[2][1] - 22), f"{z[2]:.1f}%", font=font(F), fill=c, anchor="ms"); d.text((x0 + 112, base + 58), t, font=font(F), fill=c, anchor="mm")
out(im, "points.png")

# 3. The play of drawing 1 as a sound, made quieter only
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "15261.3395", "-t", "29", "-i", V, "-vn", "-ac", "1", "-af", "volume=-14dB", "-c:a", "libmp3lame", "-b:a", "96k", O + "one-play.mp3"], check=True)

# 4. The time line
X = lambda s: 20 + s / 35000 * 960; END, TR, GREY = 33854, "#242424", "#d8d8d5"; im, d = sheet(990)
Z = [l.split("\t") for l in open("analysis/harvest-elsewhere/plays.tsv") if l.split("\t")[0] in ("long", "early", "late")]
def lane(y, h, t):
    words(d, 20, y - 14, t, INK, F); d.rectangle([X(0), y, X(END), y + h], fill=TR); a, b = int(X(END)) + 1, int(X(35000)); k = Image.new("RGB", (b - a, h + 1), BG); e = ImageDraw.Draw(k)
    for x in range(-h - 2, b - a, 12): e.line([x, h, x + h, 0], fill="#777777", width=2)
    im.paste(k, (a, y))
lane(60, 64, "Long recording, with REDLOC's sound"); lane(200, 64, "Tone recording at normal speed, in excerpts"); lane(340, 84, "Slowest layer: tone recording, 70.56 times slower"); lane(540, 50, "Voice"[:0]); lane(690, 50, "Handshake"); words(d, 20, 482, "Voice", INK, F)
def bar(y, a, b, c, h=64): d.rectangle([X(a), y, max(X(b), X(a) + 3), y + h], fill=c)
for k, s, e, a, *_ in Z: bar(60 if k == "long" else 200, float(s) + float(a), float(e), {"long": BLUE, "early": ORANGE, "late": GREEN}[k])
for a, b in ((4517, 4597), (7959, 8091), (10544, 10554), (11360, 11472)): bar(200, a, b, GREY)
for a, b, c, t in ((0, 12216, ORANGE, "first tones"), (12216, 21654, GREY, "200 Hz tone"), (21654, END, GREEN, "second tones")):
    d.rectangle([X(a) + (a > 0) * 2, 340, X(b), 424], fill=c); d.text((X(((24496 if c == GREEN else a) + b) / 2), 382), t, font=font(F), fill=BG, anchor="mm")
d.rectangle([X(24273), 340, X(24496), 424], fill=TR)
for t in (1.15, 417, 738, 2108, 4129, 12076, 15606, 17073, 22414, 22832, 23138, 23585, 23932): d.rectangle([X(t) - 2, 540, X(t) + 2, 590], fill=INK)
d.rectangle([X(1025) - 2, 540, X(1025) + 2, 590], outline=DIM); d.rectangle([X(16930) - 2, 540, X(16997) + 2, 590], fill=INK)
for x, t in ((20, "G"), (62, "C"), (X(4129) - 12, "C"), (X(12076) - 12, "C"), (X(15606) - 12, "C"), (X(16930) - 4, "A–Z, 0–9"), (X(22414) + 6, "5 × C")): d.text((x, 528), t, font=font(F), fill=INK, anchor="ls")
for t in (0.5, 3424.6, 7957.6, 10543, 24272): d.rectangle([X(t) - 2, 690, X(t) + 2, 740], fill=INK)
for h in range(10): d.line([X(h * 3600), 770, X(h * 3600), 786], fill=DIM, width=3); d.text((X(h * 3600), 814), str(h), font=font(F), fill=DIM, anchor="mm")
words(d, 20, 890, "Hours into the video. Hatched at the right end:", DIM, F); words(d, 20, 940, "silence, 9:24:14 to 9:43:20", DIM, F); out(im, "timeline.png")
