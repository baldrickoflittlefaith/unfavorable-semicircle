"""figures.py [NAME ...]: the drawings of this folder, on the wiki's dark ground. Names: breaks, plan, alphabet, order, levels. All if none is given.
   nice python3 -B analysis/text-pages/figures.py     (from the project folder; levels needs levels.npz from levels.py)"""
import glob, subprocess, sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
BG, INK, DIM, BLUE, ORANGE, GREEN = "#0c0c0c", "#e8e8e6", "#8d8d92", "#5aa9e6", "#e7843a", "#5fbf8a"; O = "analysis/text-pages/"; V = "archive-org/unfavorablesemicircle_201912/youtube2/"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": DIM, "ytick.color": DIM, "axes.edgecolor": "#444", "font.size": 17, "axes.spines.top": False, "axes.spines.right": False})
def sound(pat, side=0, rate=44100, t0=0, dur=None):
    f = glob.glob(pat)[0]; n = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",")); x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-i", f] + (["-t", str(dur)] if dur else []) + ["-map", "0:a:0", "-ar", str(rate), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, n); return x[:, side].astype(float)
def low(x, cut): F = np.fft.rfft(x); F[np.fft.rfftfreq(len(x), 1 / 44100) > cut] = 0; return np.fft.irfft(F, len(x))
def breaks():
    v = 128 + 128 * low(sound(V + "*CLEAN 0-*", 1, dur=20), 150); fig, ax = plt.subplots(3, 1, figsize=(10, 13), constrained_layout=True)
    # places from clean_breaks.txt: "gold" ends at character 2215 (7.383 s) and 4254 (14.180 s)
    for a, first, text, new, title in ((ax[0], 2215 - 41, "...stabilitory...gold...stabilitory...gold", (), "The plain loop"), (ax[1], 4254 - 11, "tory...gold......testing...stabilitory...g", (17, 24), "126 of the 147 breaks, here at 14.2 seconds"), (ax[2], 2215 - 11, "tory...gold......testing...no_resultsstabi", (17, 24, 27, 37), "The other 21 breaks, here at 7.4 seconds")):
        k = np.arange(len(text)); s = (first + k[0]) * 147 + 129; t = np.arange(s - 73, s + 147 * len(text)); a.plot((t - s) / 147, v[t], color=BLUE, lw=1.6); a.plot(k, v[s + 147 * k], "o", color=INK, ms=4)
        for i, c in enumerate(text): on = any(p <= i < q for p, q in zip(new[::2], new[1::2])); a.text(i, 138, c, ha="center", va="bottom", color=ORANGE if on else INK, fontsize=19, family="monospace", weight="bold" if on else "normal")
        a.set(ylim=(28, 152), xlim=(-1, len(text)), xticks=[], yticks=[32, 46, 97, 122], yticklabels=["space 32", "period 46", "a 97", "z 122"]); a.set_title(title, loc="left", fontsize=18); a.spines["bottom"].set_visible(False)
    fig.savefig(O + "clean-breaks.png", dpi=100)
def plan():
    fig, ax = plt.subplots(figsize=(10, 6.6), constrained_layout=True); m = 1 / 60; al, po, vo, ot = GREEN, ORANGE, BLUE, "#55555c"; rows = [("FEND, sound A\n9 videos", [(0, 1.99, ot)]), ("FEND, sound B\n6 videos", [(0, 87.3, al)]), ("FEND, sound C\n5 videos", [(0, 1217.9, po)]), ("FOND, left\n8 videos", [(258.196 * i, min(258.196 * (i + 1), 1665), ot) for i in range(7)])]
    page = [(0, 87.3, al), (87.3, 1305.2, po), (1312.5, 1399.8, al), (1471.3, 1558.6, al)]; rows += [("FOND, right\nthe same 8", page), ("MAX TEND\n1 video", page)]
    for y, (n, parts) in enumerate(rows):
        ax.barh(y, 1666 * m, color="#1b1b1e", height=.6)
        for i, (a, b, c) in enumerate(parts): ax.barh(y, max(b - a, 3) * m - (.08 if c == ot and len(parts) > 1 else 0), left=a * m, color=c, height=.6)
    ax.barh(5, 18 * m, left=3 * m, color=vo, height=.25); ax.set_yticks(range(6), [r[0] for r in rows], fontsize=15, color=INK); ax.invert_yaxis(); ax.set(xlabel="Minutes", xlim=(0, 28), xticks=range(0, 28, 5)); ax.tick_params(left=False)
    h = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (al, po, vo, ot, "#1b1b1e")]; fig.legend(h, ["Alphabet page", "Poem page", "The usual voice", "Not text", "Silence"], loc="outside upper center", ncols=3, frameon=False, fontsize=16); fig.savefig(O + "plan.png", dpi=100)
def alphabet():
    v = 128 + 128 * low(np.r_[np.zeros(0), sound(V + "*FEND 2-*", dur=90)], 50); q = v[427::441][:8730]; base = np.median(q); names = "bcdefghijklmnopqrstuvwxyz1234567890"
    m = [int(np.argmax(np.abs(q[a:a + 5] - base))) + a for a in 234 + 236 * np.arange(35) - 2]; print("places", m[:4], "all 236 apart:", set(np.diff(m).tolist()))
    fig, ax = plt.subplots(2, 1, figsize=(10, 9.5), height_ratios=(1, 1.5), constrained_layout=True); t = np.arange(0, 12 * 44100); ax[0].plot(t / 44100, v[t], color=BLUE, lw=1.5)
    for i in range(5): ax[0].text((m[i] + .5) / 100, q[m[i]] + 4, names[i], ha="center", color=ORANGE, fontsize=24, weight="bold")
    ax[0].set(ylim=(20, 118), xlabel="Seconds", yticks=[32, 98], yticklabels=["space 32", "b 98"]); ax[0].set_title("The first 12 seconds of FEND 2", loc="left", fontsize=18)
    want = np.array([ord(c) for c in names]); h = q[m]; c = np.polyfit(h[:25], want[:25], 1); y = np.polyval(c, h); print("line on b to z:", c.round(4), "| digits off by", (y[25:] - want[25:]).round(2).tolist(), "| a blank", np.polyval(c, base).round(2))
    ax[1].plot([45, 125], [45, 125], color="#55555c", lw=1.5); ax[1].plot(want, y, "o", color=BLUE, ms=7)
    for i, (w, z, n) in enumerate(zip(want, y, names)): ax[1].text(w + (-1.2 if i % 2 else 1.2), z + (3 if i % 2 else -7), n, ha="center", color=INK, fontsize=16)
    ax[1].set(xlabel="Number of the character in ASCII", ylabel="Number measured from the sound", ylim=(44, 130)); ax[1].set_title("All 35 marks. The scale was set on b to z only", loc="left", fontsize=18); fig.savefig(O + "alphabet.png", dpi=100)
def order():
    P = np.concatenate([np.fromfile("viewer/composites/series/fend-%d.rgb" % i, np.uint8).reshape(-1, 3)[:50000] for i in range(20)]).astype(float); p = (np.arange(len(P)) + 1) // 3; P = np.stack([np.bincount(p, P[:, c]) for c in range(3)], 1) / np.bincount(p)[:, None]; Q = P[29404:]; n = len(Q)
    fig, ax = plt.subplots(2, 2, figsize=(10, 10.6), constrained_layout=True)
    for a, f, name in zip(ax.flat, (.07, .41, .85, 1), ("After 7% of the squares", "After 41%", "After 85%", "All 303,929")):
        q = Q[:int(n * f)]; x, y = q[:, 0].round().astype(int), q[:, 1].round().astype(int); k = np.zeros((256, 256)); s = np.zeros((256, 256)); np.add.at(k, (y, x), 1); np.add.at(s, (y, x), q[:, 2]); A = np.where(k > 0, s / np.maximum(k, 1), np.nan); cm = plt.get_cmap("gray").copy(); cm.set_bad(BG); a.imshow(A, cmap=cm, vmin=0, vmax=190, interpolation="nearest"); a.axvline(127.7, color=ORANGE, lw=1); a.axhline(127.4, color=ORANGE, lw=1); a.set(xticks=[], yticks=[]); a.set_title(name, fontsize=18, loc="left")
        for z in a.spines.values(): z.set(visible=True, color="#333")
    fig.savefig(O + "fend-order.png", dpi=100)
def levels():
    Z = np.load(O + "levels.npz"); rows = [("The usual voice", None), ("FEND 2", "FEND 2 (alphabet)|"), ("FEND 12", "FEND 12 (poem)|"), ("FOND, right", "FOND 0|R"), ("MAX TEND", "MAX TEND|"), ("CLEAN 0, right", "CLEAN 0|R"), ("CULLET", "CULLET|"), ("CLEAN 0, left", "CLEAN 0|L"), ("LOYAL", "LOYAL|"), ("BROAD 0", "BROAD 0|"), ("HULL", "HULL|L"), ("CRIMP, left", "CRIMP|L"), ("DIAGONAL", "DIAGONAL|"), ("FOLD", "FOLD|"), ("GOLDEN", "GOLDEN|"), ("DUAL 0", "DUAL 0|L")]
    voice = np.histogram(sound("analysis/voice-page/full-reading.mp3"), 4001, (-2.0005, 2.0005))[0]; fig, ax = plt.subplots(figsize=(10, 13), constrained_layout=True)
    for i, (n, k) in enumerate(rows):
        h = Z[k] if k else voice; e = np.convolve(h, np.ones(25), "same")[::12]; x = np.linspace(-2, 2, 4001)[::12]; e = (e / e.max()) ** .5; c = GREEN if i == 0 else ORANGE if i < 7 else BLUE; ax.fill_between(x, i, i - .85 * e, color=c, lw=0); ax.plot(x[[0, -1]], [i, i], color="#333", lw=.8)
    ax.axvline(0, color=DIM, lw=1); ax.axvline(-1, color=DIM, lw=1, ls=":"); ax.axvline(-.75, color=DIM, lw=1, ls="--"); ax.set(xlim=(-1.3, 1.3), ylim=(len(rows) - .5, -1.6), xticks=[-1, -.5, 0, .5, 1], xlabel="Height of the wave"); ax.set_yticks(range(len(rows)), [r[0] for r in rows], color=INK, fontsize=16); ax.tick_params(left=False)
    ax.text(-1.02, -1.05, "lowest", ha="right", color=DIM, fontsize=15); ax.text(-.73, -1.05, "space", color=DIM, fontsize=15); ax.text(.02, -1.05, "middle", color=DIM, fontsize=15); fig.savefig(O + "levels.png", dpi=100)
ALL = dict(breaks=breaks, plan=plan, alphabet=alphabet, order=order, levels=levels)
for n in sys.argv[1:] or ALL: ALL[n]()
