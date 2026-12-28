"""The figure, read from joined.txt and joins.txt. PYTHON -B figure.py      needs matplotlib"""
import re, pathlib, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = pathlib.Path(__file__).resolve().parent; BG = "#0c0c0c"; INK = "#ffffff"; MUT = "#a3a29c"; GR = "#2c2c2a"; plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": MUT, "xtick.color": MUT, "ytick.color": INK})
NM = {"B3": "BRINE 3, 2:11", "B0a": "BRINE 0, 0:34", "B0b": "BRINE 0, 1:45", "B0c": "BRINE 0, 2:15", "B2": "BRINE 2, 1:45", "B7": "BRINE 7, 1:24", "B8": "BRINE 8, 1:39", "B9": "BRINE 9, 2:55"}
C = {"WebM": ("#3987e5", "o"), "MP4": ("#199e70", "s"), "Joined": ("#c98500", "D")}; t = (H/"joined.txt").read_text().split("== 40 to 1700 Hz")[1].split("==")[0]; V = {}
for l in t.split("\n"):
    m = re.match(r"\s+(B\w+)\s+WebM plain \S+\s+(\S+) \| MP4 plain \S+\s+(\S+) \|.*joined \S+\s+(\S+)", l)
    if m: V[m[1]] = [-float(x) for x in m.groups()[1:]]
fig, (a, b) = plt.subplots(1, 2, figsize=(13, 5.2), facecolor=BG, gridspec_kw=dict(wspace=.42, left=.115, right=.98, top=.85, bottom=.13))
for x in (a, b):
    x.set_facecolor(BG); [s.set_visible(False) for s in x.spines.values()]; x.grid(axis="x", color=GR, lw=1); x.set_axisbelow(True); x.tick_params(length=0)
for i, p in enumerate(V):
    a.plot([min(V[p]), max(V[p])], [i, i], color="#52514e", lw=2, zorder=1)
    for (n, (c, k)), v in zip(C.items(), V[p]): a.scatter(v, i, s=80, color=c, marker=k, edgecolor=BG, lw=1.5, zorder=3, label=n if not i else None)
a.set_yticks(range(len(V)), [NM[p] for p in V]); a.invert_yaxis(); a.set_xlim(15, 25); a.set_xlabel("Recording above the rest, dB (40 to 1,700 Hz)"); a.set_title("How clean the recording is, by place", loc="left", color=INK, fontsize=12.5, pad=34); a.legend(loc="lower left", bbox_to_anchor=(-.01, 1.0), ncol=3, frameon=False, handletextpad=.2, columnspacing=1.4)
sec = {k: (H/"joins.txt").read_text().split(f"== {k} Hz")[1].split("== ")[0] for k in ("40-1700", "200-1700")}; rows = []
for p, k in (("B3", 56), ("B2", 18), ("B2", 97), ("B8", 76)):
    for s, nm in (("40-1700", "with hum"), ("200-1700", "hum removed")):
        blk = sec[s].split(f"{p} piece {k},")[1]; g = lambda v: re.search(rf"\n\s+{v}\s+(\S+) \(\d+\) \| \[\(\d+, (\S+)\).*?\] \| (\S+) \| (\S+) / (\S+)", blk); w, j = g("webm"), g("joined"); rows.append((f"Piece {k}, {nm}", float(w[1]), float(j[1]), max(float(x) for x in j.groups()[1:])))
for i, (n, w, j, c) in enumerate(rows):
    y = i+i//2*.5; b.plot([w, j], [y, y], color="#52514e", lw=2, zorder=1); b.scatter(w, y, s=80, color=C["WebM"][0], marker="o", edgecolor=BG, lw=1.5, zorder=3, label=None if i else "WebM, right piece"); b.scatter(j, y, s=80, color=C["Joined"][0], marker="D", edgecolor=BG, lw=1.5, zorder=3, label=None if i else "Joined, right piece"); b.plot([c, c], [y-.32, y+.32], color=INK, lw=2, label=None if i else "Best control")
b.set_yticks([i+i//2*.5 for i in range(8)], [r[0] for r in rows]); b.invert_yaxis(); b.set_xlim(0, 1.03); b.set_xlabel("Likeness (1 = identical)"); b.set_title("The four shortest ends", loc="left", color=INK, fontsize=12.5, pad=34); b.legend(loc="lower left", bbox_to_anchor=(-.01, 1.0), ncol=3, frameon=False, handletextpad=.3, columnspacing=1.2, fontsize=10)
fig.savefig(H/"cleaner-joins.png", dpi=130, facecolor=BG)
