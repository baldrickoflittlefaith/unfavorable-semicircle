"""Draws which pairs of alike videos are missing (repeats.png), with real pairs as examples. Run from the project folder:
nice python3 -B analysis/diagrams-words/repeats.py
Counts: lines A, C and D of analysis/dots-survey/pairs.txt. D is every pair with a visible dot, so C is taken off to leave the pairs whose dots differ.
Examples: white videos of season 9 and black ones of season 11, from analysis/layout/tab.npz and the unpacked clips (tools/unpack_clips.sh)."""
import csv, glob, gzip, re, sys; sys.path.insert(0, "analysis/diagrams-words")
from style import *
P = open("analysis/dots-survey/pairs.txt").read(); get = lambda k: [float(x) for x in re.search(k + r".*?same picture +(\d+) +same sound too +(\d+) +luck +([\d.]+)", P).groups()]
A, C, D = get("A pure black"), get("C dot visible, same place"), get("D dot visible"); E = [d - c for d, c in zip(D, C)]; print("dot elsewhere", E, "same dot", C, "black", A)
z = np.load("analysis/layout/tab.npz", allow_pickle=True); R = list(csv.DictReader(gzip.open("analysis/hunt/kept/videos-first-version.csv.gz", "rt", encoding="utf-8")))
T = {r["youtube_id"]: r["transcript"] for r in csv.DictReader(open("transcripts/retranscribed.csv"))}; say = lambda i: T.get(R[i]["youtube_id"]) or R[i]["char"]
W = [i for i, r in enumerate(R) if r["season"] == "9" and r["series"] == "unnamed" and z["y"][i] > 234 and z["depth"][i] > 40 and 5 < z["dx"][i] < 45 and 5 < z["dy"][i] < 42]; spot = lambda i: (int(z["dx"][i]), int(z["dy"][i]))
same = next((i, j) for i in W for j in W if i < j and spot(i) == spot(j) and say(i) != say(j) and max(say(i), say(j)) in "01"); i = W[0]; other = (i, next(j for j in W[1:] if say(j) == say(i) and abs(spot(j)[0] - spot(i)[0]) > 12))
K = [i for i, r in enumerate(R) if r["season"] == "11" and r["series"] == "unnamed" and z["y"][i] == 16 and r["r"] == "0" == r["g"] == r["b"]]; black = (K[0], K[1])
def first(i): return frames(glob.glob(f"archive-org/first-channel-clips/original/*{glob.escape(R[i]['youtube_id'])}.mp4")[0], 1)[0]
f, a = canvas(10.9); a.text(20, 34, "Two videos of the original series, compared", va="center", fontsize=27)
for k, (pair, name, words, (n, got, luck)) in enumerate(((other, "Same color, dot elsewhere", "", E), (same, "Same color, same dot", "", C), (black, "Both pure black", "The dot can't be seen", A))):
    y = 84 + k * 312; print(name, [(R[i]["title"], say(i), spot(i)) for i in pair], "share of luck %.3f" % (got / luck))
    for j, i in enumerate(pair):
        x = 20 + j * 218; m = first(i); a.imshow(m, extent=(x, x + 204, y + 204, y), interpolation="nearest", aspect="auto"); a.add_patch(plt.Rectangle((x, y), 204, 204, fill=False, ec=DIM, lw=2, zorder=3)); a.text(x + 102, y + 234, f"says “{say(i)}”", ha="center", va="center", fontsize=25)
        if k < 2:
            g = m.sum(2).astype(int); qy, qx = np.unravel_index(g.argmin(), g.shape); assert (qx, qy) == spot(i), ((qx, qy), spot(i)); a.add_patch(plt.Circle((x + (qx + .5) * 4.08, y + (qy + .5) * 4.08), 17, fill=False, ec=ORANGE, lw=4, zorder=5))
    X = 476; a.text(X, y + 14, name, va="center", fontsize=28); a.text(X, y + 56, "Pairs that also say the same", va="center", fontsize=23, color=DIM); w = 490
    a.text(X, y + 104, f"By luck  {round(luck + 1e-6, -2 if luck > 1e4 else 0):,.0f}", va="center", fontsize=25); a.add_patch(plt.Rectangle((X, y + 126), w, 26, fc="#5d5d63", ec="none"))
    a.text(X, y + 186, f"Found  {got:,.0f}", va="center", fontsize=25); a.add_patch(plt.Rectangle((X, y + 208), w * got / luck, 26, fc=ORANGE if k else BLUE, ec="none"))
a.set_xlim(0, 1000); a.set_ylim(1090, 0)
a.text(20, 1022, "The orange circles are ours, around the dot. Each pair of bars has", va="center", fontsize=22, color=DIM); a.text(20, 1056, "its own scale. In the last two, the matching pairs are missing", va="center", fontsize=22, color=DIM)
save(f, "repeats.png")
