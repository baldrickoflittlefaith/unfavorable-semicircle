"""python figures.py : the three drawings on HARVEST's page. Run in the project folder."""
import glob, subprocess, numpy as np; from PIL import Image, ImageDraw, ImageFont
O = "analysis/harvest-page/"; F = lambda n, b=True: ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans%s.ttf" % ("-Bold" if b else ""), n)
raw = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3); keep = [c for c in range(750) if c % 15 != 8]; P = raw[:, keep]
# 0 the picture alone, at its true size
Image.fromarray(P).save(O + "picture.png", optimize=True)
# 1 the picture at its true size, every pixel doubled, its parts numbered
k = 2; M = 70; im = Image.new("RGB", (700 * k + 2 * M, 700 * k), "#0c0c0c"); im.paste(Image.fromarray(P).resize((1400, 1400), 0), (M, 0)); d = ImageDraw.Draw(im)
def num(n, x, y, box=None, line=None):
    X, Y = M + x * k, y * k
    if box: d.rectangle([M + box[0] * k, box[1] * k, M + box[2] * k, box[3] * k], outline="#38e1ff", width=3)
    if line: d.line([X, Y, M + line[0] * k, line[1] * k], fill="#0b7fa0" if not 0 <= x <= 700 else "#38e1ff", width=3)
    d.ellipse([X - 24, Y - 24, X + 24, Y + 24], fill="#0b0b0b", outline="#ffffff", width=3); d.text((X, Y), str(n), font=F(26), fill="#ffffff", anchor="mm")
num(1, 717, 13, line=(699, 1)); num(2, 55, 56, box=(33, 37, 152, 138)); num(3, 300, 95); num(4, 510, 90); num(5, 560, 268, box=(376, 287, 699, 297)); num(6, -17, 325, line=(4, 325)); num(6, -17, 627, line=(4, 627)); num(7, 300, 470); num(8, 505, 440, line=(560, 432)); num(9, 666, 575, box=(632, 326, 699, 626)); num(10, 350, 662); num(11, 717, 686, line=(699, 699))
im.save(O + "numbered.png")
# 2 six frames in a row, with a repeated one, and the row they belong to
row, c0 = 150, 366; n0 = row * 750 + c0; f = glob.glob("one-offs/second-channel/*HARVEST-*.webm")[0]
a = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "%.4f" % ((n0 - 6) / 15), "-i", f, "-map", "0:v:0", "-frames:v", "16", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 50, 50, 3)
j = min(range(len(a) - 5), key=lambda j: np.abs(np.median(a[j:j + 6].reshape(6, -1, 3), 1) - raw[row, c0:c0 + 6]).max()); a = a[j:j + 6]   # the seek is only good to a frame or two
med = np.median(a.reshape(6, -1, 3), 1); print("frames", n0, "to", n0 + 5, "| largest difference from the saved colours", np.abs(med - raw[row, c0:c0 + 6]).max()); rep = [i for i in range(6) if (c0 + i) % 15 == 8]; print("repeat:", rep, "| pixels that differ between it and the frame before:", (a[rep[0]] != a[rep[0] - 1]).any(2).sum())
im = Image.new("RGB", (1300, 640), "#0c0c0c"); d = ImageDraw.Draw(im); pale = "#f2f2f2"
d.text((20, 14), f"Six frames in a row, from {n0 // 15 // 3600}:{n0 // 15 % 3600 // 60:02d}:{n0 // 15 % 60:02d}", font=F(46), fill=pale)
for i in range(6):
    x = 20 + i * 212; im.paste(Image.fromarray(a[i]).resize((200, 200), 0), (x, 142)); d.text((x + 100, 108), f"{n0 + i + 1:,}", font=F(44, False), fill=pale, anchor="mm")
    if i == rep[0]: d.rectangle([x - 5, 137, x + 204, 346], outline="#eb6834", width=5); d.text((x + 100, 378), "repeat", font=F(46), fill=pale, anchor="mm")
d.text((20, 420), f"60 frames of row {row + 1}, one pixel each", font=F(46), fill=pale); w = 21; c1 = c0 - 27
im.paste(Image.fromarray(raw[row:row + 1, c1:c1 + 60]).resize((60 * w, 60), 0), (20, 492)); x = 20 + (c0 - c1) * w; d.line([x, 564, x + 6 * w, 564], fill="#eb6834", width=8); d.text((x + 3 * w, 602), "these six", font=F(44, False), fill=pale, anchor="mm"); im.save(O + "frames.png")
ink = "#0b0b0b"
# 3 the soundtrack, layer by layer
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; plt.rcParams.update({"font.size": 17, "font.family": "DejaVu Sans", "hatch.linewidth": 1.5})
Z = [l.rstrip().split("\t") for l in open("analysis/harvest-elsewhere/plays.tsv") if l.split("\t")[0] in ("long", "early", "late")]; H = 3600; col = dict(long="#2a78d6", early="#eb6834", late="#1baf7a"); y = dict(long=0, early=1.5, late=3); EP = 33853.9
fig, ax = plt.subplots(figsize=(13, 9.2), facecolor="#fcfcfb"); ax.set_facecolor("#fcfcfb")
def lane(Y, t): ax.add_patch(plt.Rectangle((0, Y), EP / H, .62, color="#ecebe7", lw=0)); ax.text(0, Y - .12, t, va="bottom", color=ink)
lane(0, "REDLOC's sound, slowed 2.05 times: 31 plays"); lane(1.5, "First tone recording, at normal speed: 11 stretches"); lane(3, "Second tone recording, at normal speed: 29 stretches"); lane(4.5, "Slowest layer, 70.56 times slower")
for n, s, e, a0, b0, *_ in Z: s, e, a0 = float(s), float(e), float(a0); ax.add_patch(plt.Rectangle(((s + a0) / H, y[n]), max((e - s - a0) / H, .015), .62, color=col[n], lw=0))
A, B, C = 12216 / H, 21654 / H, EP / H
ax.add_patch(plt.Rectangle((0, 4.5), A, .62, color=col["early"], lw=0)); ax.add_patch(plt.Rectangle((A, 4.5), B - A, .62, fc="#fcfcfb", ec="#8a8983", hatch="//", lw=1)); ax.add_patch(plt.Rectangle((B, 4.5), C - B, .62, color=col["late"], lw=0))
for a0, b0, t in ((0, A, "first tone recording"), (B, C, "second tone recording")): ax.text((a0 + b0) / 2, 4.81, t, ha="center", va="center", color=ink)
ax.text((A + B) / 2, 4.81, "unidentified", ha="center", va="center", color=ink, bbox=dict(fc="#fcfcfb", ec="none", pad=3))
ax.plot([12374 / H, 21989 / H], [5.42, 5.42], color="#52514e", lw=3, solid_capstyle="butt"); ax.text((12374 + 21989) / 2 / H, 5.52, "four-pointed shapes", ha="center", va="top", color=ink)
def marks(Y, t, T): ax.text(0, Y - .12, t, va="bottom", color=ink); ax.plot([0, C], [Y + .2] * 2, color="#d4d3cd", lw=1.5, zorder=0); ax.plot(np.array(T) / H, [Y + .2] * len(T), "o", ms=10, color="#4a3aa7", mec="#fcfcfb", mew=2)
marks(6.7, "Voice, at normal speed", [1.15, 417, 738, 1025, 2108, 4129, 12076, 15606, 16930, 17073, 22414, 22832, 23138, 23585, 23932]); marks(7.9, "Handshake, at normal speed", [0, 3424.6, 7957.6, 10543, 24272])
ax.text((EP / H + 9.722) / 2 + .03, 2.4, "silent", rotation=90, ha="center", va="center", color="#52514e"); ax.axvline(EP / H, color="#8a8983", lw=1); ax.set_xlim(-.05, 9.8); ax.set_ylim(8.5, -.75); ax.set_yticks([]); ax.set_xticks(range(10)); ax.set_xlabel("Hours into the video"); ax.tick_params(length=0)
for s in ax.spines: ax.spines[s].set_visible(False)
ax.grid(axis="x", color="#dddcd6", lw=1); ax.set_axisbelow(True); fig.tight_layout(); fig.savefig(O + "layers.png", dpi=100)
