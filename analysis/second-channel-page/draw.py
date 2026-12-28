"""The three pictures and the sound on the page about the second channel. Run from the project folder, after measure.py:
nice python3 -B analysis/second-channel-page/draw.py
Makes frames-to-picture.png (HARVEST), sound-to-letters.png (CLEAN), timeline.png and freebird3.mp3 (the start of MAX TEND, unchanged)."""
import datetime as D, re, subprocess, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#338ced", "#e76624"; O = "analysis/second-channel-page/"; ONE = "one-offs/second-channel/"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 20, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": DIM, "axes.edgecolor": BG})

# 1. HARVEST: eight frames, their eight pixels, and where those sit in the picture
saved = np.fromfile("viewer/composites/one-offs/harvest.rgb", "u1").reshape(700, 750, 3); pic = np.delete(saved, np.arange(8, 750, 15), 1)   # every 15th frame repeats the one before
R, C, N = 60, 262, 8; real = np.delete(np.arange(750), np.arange(8, 750, 15))
fig = plt.figure(figsize=(10, 13.1)); W, HH = 10, 13.1; u = .975 / N
for k in range(N):
    t = (R * 750 + real[C + k] - .5) / 15
    f = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", ONE + "♐HARVEST-Zi0Xvn2AeFc.webm", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    f = np.frombuffer(f, "u1").reshape(50, 50, 3); print("frame", k, "mean", f.reshape(-1, 3).mean(0).round(), "pixel", pic[R, C + k])
    a = fig.add_axes([.0125 + k * u, .877, u * .93, u * .93 * W / HH]); a.imshow(f, interpolation="nearest"); a.set_xticks([]); a.set_yticks([])
    for s in a.spines.values(): s.set_color("#55555a")
fig.text(.0125, .977, f"{N} frames in a row from HARVEST, about half a second", fontsize=21)
fig.text(.0125, .85, "Each frame becomes one pixel of its main color", fontsize=21)
a = fig.add_axes([.0125, .79, .975, .048]); a.imshow(pic[R:R+1, C:C+N], interpolation="nearest", aspect="auto"); a.set_xticks([]); a.set_yticks([])
for s in a.spines.values(): s.set_color("#55555a")
for k in range(1, N): a.axvline(k - .5, color=BG, lw=5)
fig.text(.0125, .762, "All 490,000 frames, 700 to a row. The box marks where those 8 go", fontsize=21)
side = .975; a = fig.add_axes([.0125, .005, side, side * W / HH]); a.imshow(pic, interpolation="nearest"); a.axis("off")
a.add_patch(plt.Rectangle((C - 6, R - 6), N + 12, 12, fill=False, ec=BLUE, lw=4)); fig.savefig(O + "frames-to-picture.png", dpi=100); plt.close()

# 2. CLEAN: the wave's height at each step, and the letter with that number
line = [l for l in open("analysis/sound-files/clean_read.txt") if l.startswith("  values")][0]; v = np.array(eval(line.split("values")[1])); word = "...stabilitory...hold"
fig, a = plt.subplots(figsize=(10, 5.6)); fig.subplots_adjust(left=.1, right=.985, top=.86, bottom=.06)
a.step(np.arange(22) - .5, np.r_[v, v[-1]], where="post", color=BLUE, lw=4)
for i, ch in enumerate(word):
    off = round(v[i]) != ord(ch) and ch != "."; a.text(i, v[i] + 3, ch, ha="center", fontsize=25, color=ORANGE if off else INK)
a.set_ylim(38, 134); a.set_xlim(-.6, 20.6); a.set_xticks([]); a.set_yticks([46, 97, 122]); a.set_yticklabels(["46  .", "97  a", "122  z"], fontsize=18)
for y in (46, 97, 122): a.axhline(y, color="#333338", lw=1.5, zorder=0)
fig.text(.0125, .92, "CLEAN's right channel: the height of the wave at each step", fontsize=21); fig.savefig(O + "sound-to-letters.png", dpi=100); plt.close()
print("letters whose nearest number is another letter:", [(ch, x) for ch, x in zip(word, v) if round(x) != ord(ch)])

# 3. Everything the channel posted, by date
def head(n):
    m = re.match(r"---\n(.*?)\n---", open(f"wiki/pages/second-channel/{n}.md").read(), re.S); return {k: x.strip().strip('"') for k, x in re.findall(r"^(\w+): *(.*)$", m[1], re.M)}
day = D.date.fromisoformat
singles = [(n, day(head(p)["date"])) for n, p in [("RELOCK", "relock"), ("BRILL 49999, long", "brill-49999"), ("N* BRILL", "n-brill"), ("REDLOC", "redloc"), ("ZUFCHO", "zufcho"), ("LONE", "lone"), ("WINGSET", "wingset"), ("RETIO", "retio"), ("LIMIT", "limit"), ("SQEN", "sqen"), ("CREM", "crem"), ("LOVE", "love"), ("JALVINSACH", "jalvinsach"), ("MAX TEND", "max-tend"), ("RECOVER", "recover"), ("HARVEST", "harvest"), ("RAPID", "rapid"), ("CRIMP", "crimp"), ("FOLD", "fold"), ("STEM", "stem"), ("UPRIGHT", "upright"), ("DIAGONAL", "diagonal"), ("GOLDEN", "golden"), ("HULL", "hull"), ("LANYARD", "lanyard"), ("BRING", "bring"), ("HOLDOUT", "holdout"), ("RESET STRANGE YD", "reset-strange-yd")]] + [("RESQEN", day("2016-05-12"))]
runs = [("BRILL 49999 to 50099", 101, "2016-03-09", "2016-03-09"), ("BRINE", 16, "2016-05-16", "2016-05-23"), ("FEND", 20, "2016-05-26", "2016-06-04"), ("FOND", 8, "2016-06-11", "2016-06-14"), ("Ten numbered videos", 10, "2016-07-12", "2016-07-13"), ("BROTHER, first half", 16, "2016-09-23", "2016-10-05"), ("SLIM", 4, "2016-10-11", "2016-10-13"), ("BROTHER, second half", 16, "2016-11-14", "2016-11-19"), ("LOCUS", 16, "2016-11-16", "2016-11-24"), ("CLEAN", 8, "2016-11-26", "2016-11-30"), ("BREADTH", 2, "2016-12-05", "2016-12-06"), ("MOTH", 55, "2017-01-28", "2017-03-04"), ("DUAL", 10, "2017-03-19", "2017-03-24"), ("BROAD", 10, "2017-03-30", "2017-04-04")]
print(len(singles), "single videos,", sum(r[1] for r in runs), "in series")
def spread(y, gap, top=4):   # push labels apart, keeping them as near as possible to their dates
    p = np.array(y, float)
    for _ in range(4000):
        d = np.diff(p); bad = np.flatnonzero(d < gap)
        if not len(bad) and p[0] >= top - .01: break
        p[0] = max(p[0], top)
        for i in bad: s = (gap - (p[i+1] - p[i])) / 2; p[i] -= s; p[i+1] += s
    return p
t0 = day("2016-02-01"); x = lambda d: (d - t0).days
fig = plt.figure(figsize=(10, 15)); a = fig.add_axes([0, 0, 1, .955]); a.set_ylim(x(day("2017-09-28")), -4); a.set_xlim(0, 10); a.axis("off")
m = day("2016-02-01")
while m < day("2017-10-01"):
    a.axhline(x(m), color="#26262a", lw=1.3, zorder=0); a.text(.12, x(m) + 2, m.strftime("%b %Y") if m.month == 1 or m == t0 else m.strftime("%b"), va="top", fontsize=16, color=DIM); m = (m.replace(day=1) + D.timedelta(32)).replace(day=1)
singles.sort(key=lambda s: s[1]); ys = [x(d) for _, d in singles]
for (n, d), y, l in zip(singles, ys, spread(ys, 11.2)):
    a.plot(4.75, y, "o", color=BLUE, ms=10); a.plot([4.6, 4.3], [y, l], color=DIM, lw=1.2); a.text(4.22, l, n, ha="right", va="center", fontsize=17)
mid = [(x(day(s)) + x(day(e)) + 1) / 2 for _, _, s, e in runs]
for (n, c, s, e), y, l in zip(runs, mid, spread(mid, 11.8)):
    y0, y1 = x(day(s)), x(day(e)) + 1; a.add_patch(plt.Rectangle((5.2 if n != "LOCUS" else 5.36, y0), .28 if "second" not in n and n != "LOCUS" else .12, max(y1 - y0, 2), color=ORANGE)); a.plot([5.55, 5.85], [y, l], color=DIM, lw=1.2); a.text(5.93, l, f"{n}  ({c})", va="center", fontsize=17)
fig.text(.422, .967, "Single videos", ha="right", fontsize=21, color=BLUE); fig.text(.52, .967, "Series, and how many videos", fontsize=21, color=ORANGE); fig.savefig(O + "timeline.png", dpi=100); plt.close()

subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ONE + "♐MAX_TEND MALFORM-rc__oa08k4Q.webm", "-t", "21.5", "-vn", "-b:a", "96k", "-map_metadata", "-1", O + "freebird3.mp3"], check=True)
