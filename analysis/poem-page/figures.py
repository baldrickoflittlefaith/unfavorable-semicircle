"""figures.py: draws wave.png, line.png and steps.png for the wiki page of the poem, from FEND 12.   Run from the project folder, after facts.py:
nice python3 -B analysis/poem-page/figures.py"""
import sys; sys.path[:0] = ["analysis/poem-page", "analysis/diagrams-sound"]
from look import *; from read_one import *
V = "archive-org/unfavorablesemicircle_201912/youtube2/FEND 12-aHdHjDQxbOo.webm"; H = "analysis/poem-page/"; plt.rcParams["axes.labelcolor"] = DIM
R = [l.rstrip("\n").split("\t") for l in open(H + "characters.tsv", encoding="utf-8")][1:]; at = {int(r[4]): r[3] for r in R}
w, _ = sound(V, 0); shift, level, _, blank, v = measure(w, 121784); raw = 128 + (np.interp((np.arange(121784) + shift) * SR / RATE, np.arange(len(w)), w) - 128)
fit = lambda x: .9692 * x + .926                                                   # FEND 12's line, from facts.txt
def save(f, n): f.savefig(H + n, dpi=100, pil_kwargs={"optimize": True}); plt.close(f); print("wrote", n)
# 1. the wave of "square"
q = next(i for i in at if "".join(at.get(i + m, "") for m in range(6)) == "square"); a, b = q - 3, q + 9; t = np.arange(int((a - .5 + shift) * SR / RATE), int((b - .5 + shift) * SR / RATE)); x = t * RATE / SR - shift
f = plt.figure(figsize=(10, 9.4)); g = f.add_axes([.1, .3, .88, .58]); g.plot(x, w[t], color=BLUE, lw=4); g.axhline(128, color=DIM, lw=1.5); g.axhline(blank, color=DIM, lw=1.5, ls=(0, (4, 4)))
g.set_xlim(a - .5, b - .5); g.set_ylim(8, 150); g.set_yticks([0 + 34.3, 66, 97, 128], ["34.3", "66", "97", "128"]); g.set_xticks([]); [g.spines[z].set_visible(False) for z in ("top", "right", "bottom")]
g.text(a - .4, 133, "Silence, 128", va="bottom", fontsize=22, color=DIM); g.text(b - .55, blank - 6, "Rest level, 34.3", ha="right", va="top", fontsize=22, color=DIM)
f.text(.02, .93, "FEND 12, %.2f to %.2f s: twelve characters" % (t[0] / SR, t[-1] / SR), fontsize=27)
f.text(.02, .245, "Level at the dot", fontsize=20, color=DIM); f.text(.02, .155, "Byte, smear undone", fontsize=20, color=DIM); f.text(.02, .065, "Character", fontsize=20, color=DIM)
for i in range(a, b):
    g.plot([i, i], [8, raw[i]], color=FAINT, lw=2, zorder=0); g.scatter(i, raw[i], s=120, color=ORANGE if i in at else DIM, zorder=5); X = .1 + .88 * (i - a + .5) / 12; on = i in at
    f.text(X, .2, "%.1f" % raw[i], ha="center", fontsize=18, color=INK if on else DIM); f.text(X, .11, "%.1f" % (fit(level[i]) if level[i] != 32 else 32), ha="center", fontsize=18, color=INK if on else DIM)
    f.text(X, .012, at[i] if on else "blank", ha="center", fontsize=34 if on else 18, color=ORANGE if on else DIM)
save(f, "wave.png")
# 2. level against byte
fixed = [l.replace("[", "").replace("]", "") for l in open("analysis/poem/poem.txt", encoding="utf-8")]; P = np.array([(level[i], {"<line end>": 0}.get(c, ord(c[0]))) for i, c in at.items() if c != "\ufffd" and level[i] != 32], float)
le = [i for i, c in at.items() if c == "<line end>"]; val = {i: (13 if k % 2 == 0 else 10) for k, i in enumerate(sorted(le))}; P = np.array([(level[i], val.get(i, ord(c[0]))) for i, c in at.items() if c != "\ufffd"], float)
f = plt.figure(figsize=(10, 9.6)); g = f.add_axes([.12, .11, .85, .78]); z = np.array([0, 135]); g.plot(z, fit(z), color=BLUE, lw=3, zorder=1); g.scatter(P[:, 0], P[:, 1], s=26, color=ORANGE, lw=0, alpha=.75, zorder=2); g.scatter([32], [32], s=130, color=INK, zorder=3)
g.set_xlim(0, 135); g.set_ylim(0, 135); g.set_xticks([0, 32, 64, 96, 128]); g.set_yticks([10, 32, 46, 66, 97, 122], ["10", "32", "46 .", "66 B", "97 a", "122 z"]); g.set_xlabel("Level measured in FEND 12 (rest level = 32, silence = 128)", fontsize=22); [g.spines[s].set_visible(False) for s in ("top", "right")]
f.text(.02, .935, "Byte against level, %d characters of the poem" % len(P), fontsize=27); g.text(37, 28, "Blank (the space, 32)", va="center", fontsize=22); g.text(18, 11.5, "Line ends, 13 and 10", va="center", fontsize=22, color=DIM); g.text(50, 42, "Comma and period, 44 and 46", va="center", fontsize=22, color=DIM); g.text(20, 108, "byte = 0.969 × level + 0.93", fontsize=25, color=BLUE)
save(f, "line.png"); r = P[:, 1] - fit(P[:, 0]); print("points %d, spread about the line %.3f" % (len(P), r.std()))
# 3. sound, rows, page
page = characters(level); byte_of = {c + PAD: i for c, i in page.items()}; poem = {(int(r[1]) - 1, int(r[2]) - 1) for r in R}; first = next(int(r[1]) for k, r in enumerate(R) if "".join(z[3] for z in R[k:k + 6]) == "Hidden") - 1
f = plt.figure(figsize=(10, 15.2)); f.text(.02, .972, "1. The sound, cut into rows of 236 characters", fontsize=27)
place = np.zeros(121784, int); p = i = 0; start = {}
while i < 121784: start[p + PAD] = i; i += 1 if level[i] < 150 else 2 if level[i] < 212 else 3; p += 1
for k in range(5):
    row = first + k; s0, s1 = start[row * WIDTH], start[(row + 1) * WIDTH]; g = bare(f.add_axes([.1, .885 - .073 * k, .88, .068])); u = np.arange(int((s0 + shift - .5) * SR / RATE), int((s1 + shift - .5) * SR / RATE)); g.plot(np.linspace(0, WIDTH, len(u)), w[u], color=BLUE, lw=1.5); g.set_xlim(0, WIDTH); g.set_ylim(-10, 235)
    f.text(.085, .905 - .073 * k, "Row\n%d" % (row + 1), ha="right", va="center", fontsize=18, color=DIM, linespacing=1)
    for c in range(WIDTH):
        if (row, c) in poem: i = byte_of[row * WIDTH + c]; z = (i - s0 + .5) * WIDTH / (s1 - s0); g.scatter(z, raw[i], s=70, color=ORANGE, zorder=4); g.text(z + 4.5, raw[i] + 6, char(fit(level[i])), color=ORANGE, fontsize=28, va="center")
f.text(.02, .553, "2. The rows, one under the other", fontsize=27); g = bare(f.add_axes([.02, .015, .56, .525])); g.set_facecolor("#17171b"); C = np.array([divmod(c, WIDTH) for c in byte_of]); g.scatter(C[:, 1], C[:, 0], s=4, color="#8a8a88", lw=0); C = np.array(sorted(poem)); g.scatter(C[:, 1], C[:, 0], s=11, color=ORANGE, lw=0); g.set_xlim(-1, 237); g.set_ylim(514, -1); g.plot([0, 236, 236, 0, 0], [first - 2, first - 2, first + 6, first + 6, first - 2], color=BLUE, lw=2.5)
Y = lambda r: .015 + .525 * (514 - r) / 515
for r, words in ((1, "Row 2, first place:\n“By the swing of the”"), (first + 3, "Rows %d to %d,\ndrawn above" % (first + 1, first + 5)), (509, "Row %s: “split.”" % R[-1][1])): f.text(.6, Y(r), words, fontsize=22, va="top" if r < 70 else "bottom" if r > 500 else "center", linespacing=1.1)
f.text(.6, Y(200), "Orange: the poem\nGray: scattered\ncharacters", fontsize=22, va="center", color=DIM, linespacing=1.15); save(f, "steps.png")
