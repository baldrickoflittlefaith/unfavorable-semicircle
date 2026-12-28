"""The map as one picture.   PY picture.py map.png"""
import os, sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); B, P0 = .78331644, .71512; mn = lambda k: (P0 + k * B) / 60
plt.rcParams.update({"font.size": 12, "axes.edgecolor": "#c3c2b7", "text.color": "#0b0b0b", "axes.labelcolor": "#52514e", "xtick.color": "#52514e", "ytick.color": "#52514e"})
f, ax = plt.subplots(figsize=(13, 9), facecolor="#fcfcfb"); ax.set_facecolor("#fcfcfb"); C = {"A": "#2a78d6", "B": "#1baf7a", "S": "#eda100"}
for l in list(open(H + "/smap.tsv"))[1:]:
    a, b, c, d, u, v, z = l.split()
    if float(z) >= .035 and d == "-": ax.plot([mn(int(a)), mn(int(b) + 1)], [mn(float(u) + 1), mn(float(v))], color=C["S"], lw=6, alpha=.75, solid_capstyle="butt", zorder=2)
for l in list(open(H + "/placed.tsv"))[1:]:
    a, b, u, v, d, s = l.split(); a, b, u, v, d = int(a), int(b), float(u), float(v), int(d)
    if s == "OPEN": continue
    g = "B" if u > 614 or a in (1061, 1073, 1546, 1609) else "A"; ax.plot([mn(a), mn(b + 1)], [mn(u + d), mn(v + 1 - d)], color=C[g], lw=2.4, solid_capstyle="butt", zorder=3)
ax.axhline(mn(615), color="#c3c2b7", lw=1); ax.text(22.15, mn(615) + .12, "8:02, end of the restored sound", ha="right", fontsize=11, color="#52514e")
for t in (103.8, 632.5, 999.1): ax.axvline(t / 60, color="#898781", lw=1, ls=(0, (2, 3)), zorder=1); ax.text(t / 60 + .08, 21.9, "voice", fontsize=11, color="#52514e")
ax.text(.8, 2.4, "forward", rotation=33, fontsize=11, color="#52514e"); ax.text(18.0, 2.35, "backward", rotation=-33, fontsize=11, color="#52514e")
for k, n in (("A", "both sides alike: library + Unreal files"), ("B", "right side: library alone"), ("S", "left side only: loud, filtered library, backward")): ax.plot([], [], color=C[k], lw=5, label=n)
ax.legend(loc="upper center", bbox_to_anchor=(.5, -.08), ncol=3, frameon=False, fontsize=11); ax.set_xlim(0, 22.2); ax.set_ylim(-.3, 22.6); ax.set_xlabel("minutes in the video"); ax.set_ylabel("place in the library file, in minutes from the first byte played"); ax.grid(color="#e1e0d9", lw=.6); ax.set_axisbelow(True); [ax.spines[q].set_visible(False) for q in ("top", "right")]
ax.set_title("The long BRILL 49999: which place of the files plays when", loc="left", fontsize=14); f.tight_layout(); f.savefig(sys.argv[1], dpi=100)
