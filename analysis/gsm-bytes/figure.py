"""PY -I -B figure.py WORK  -> frames.png beside this script"""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); from common import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W_ = sys.argv[1]; INK, SEC, BLUE, GRAY = "#191919", "#666666", "#2a78d6", "#8a8a8a"; plt.rcParams.update({"font.size": 15, "text.color": INK, "axes.labelcolor": SEC, "xtick.color": SEC, "ytick.color": INK})
f, (a, b) = plt.subplots(1, 2, figsize=(15, 5.6), gridspec_kw=dict(wspace=.36, left=.13, right=.975, top=.84, bottom=.2)); g = np.random.default_rng(1)
def dots(ax, y, x, c): ax.scatter(x, y + g.uniform(-.2, .2, len(x)), s=64, color=c, edgecolor="white", lw=1.2, zorder=3); ax.plot([np.median(x)]*2, [y-.36, y+.36], color=INK, lw=2.5, zorder=4)
rows = [("♐621998", "clip_f47ccf3f"), ("♐781246", "clip_5e1085c4"), ("test: Unreal file", "unreal"), ("test: JPEG", "jpeg"), ("not GSM", "not_unreal")]
for i, (n, s) in enumerate(rows): r = np.load(f"{W_}/s1_{s}_0.npz"); k = (r["reps"] >= 3) & (r["E"] >= 0); dots(a, -i, 100*r["left"][k], GRAY if s.startswith("not") else BLUE)
a.set_xscale("log"); a.set_yticks([-i for i in range(5)], [r[0] for r in rows]); a.set_xticks([.1, 1, 10], ["0.1%", "1%", "10%"]); a.minorticks_off(); a.set_xlabel("sound left unexplained by the best GSM frame"); a.set_title("GSM fits both clips better than the control", loc="left", fontsize=18, pad=14)
rows = [("program", "r_program"), ("Unreal file", "r_unreal"), ("program,\nwith help", "r_program_help"), ("Unreal file,\nwith help", "r_unreal_help")]
for i, (n, s) in enumerate(rows):
    r = np.load(f"{W_}/{s}.npz"); by = np.load(f"{W_}/{s.split('_')[1]}.npz")["bytes"]; dots(b, -i, 100*np.array([((q > .5) == bits(unpack(by[x]))).mean() for q, x in zip(r["q"], r["frame"])]), BLUE)
b.axvline(80, color=INK, lw=1.5, ls=(0, (4, 3))); b.text(80.8, .52, "needed for half", va="bottom", color=SEC, fontsize=13); b.set_xlim(38, 101); b.set_yticks([-i for i in range(4)], [r[0] for r in rows]); b.set_xticks([50, 60, 70, 80, 90, 100], ["50%\n(chance)", "60%", "70%", "80%", "90%", "100%"]); b.set_xlabel("bits read correctly in each frame"); b.set_title("Known files: most frames are misread", loc="left", fontsize=18, pad=26)
for x in (a, b): x.spines[["top", "right", "left"]].set_visible(False); x.spines["bottom"].set_color("#cccccc"); x.grid(axis="x", color="#e8e8e8", lw=1, zorder=0); x.tick_params(length=0)
f.savefig(HERE + "/frames.png", dpi=100)
