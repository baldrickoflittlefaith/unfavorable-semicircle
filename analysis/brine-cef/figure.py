"""figure.py LINE.txt OUT.png: reads line.txt only."""
import sys, re, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
t = open(sys.argv[1]).read(); bg, W, G, Q, C, D = "#0c0c0c", "#e8e8e8", "#9a9a9a", "#f0a23c", "#4a90d9", "#6b6b6b"
plt.rcParams.update({"font.size": 23, "text.color": W, "axes.labelcolor": W, "xtick.color": W, "ytick.color": W, "axes.edgecolor": "#555", "figure.facecolor": bg, "axes.facecolor": bg}); fig = plt.figure(figsize=(14, 17), dpi=100)
own = float(re.search(r"BRINE  6 .*?at 0.9: +([\d.]+)%", t)[1]); o = {k: float(re.search(k+r".*BRINE 6 .*0.9: ([\d.]+)%", t)[1]) for k in ("cef3.2272.32", "obs0123", "cep7")}
B = [("3.2272.2029 (in BLUI)", own, C), ("3.2272.32, nuget.org", o["cef3.2272.32"], D), ("3.2272.32, OBS Studio", o["obs0123"], D), ("3.2272.74, Adobe", o["cep7"], D)]
fig.text(.04, .965, "BRINE 6 follows one build of libcef.dll", fontsize=31); fig.text(.04, .938, "blocks of 4,096 bytes that fit on one line, in %", color=G)
a = fig.add_axes([.36, .74, .54, .18])
for i, (n, v, c) in enumerate(B): a.barh(i, v, height=.55, color=c); a.text(v+1.5, i, f"{v:.0f}", va="center")
a.set_yticks(range(4), [b[0] for b in B]); a.invert_yaxis(); a.set_xlim(0, 105); a.set_xticks([]); a.tick_params(length=0); [s.set_visible(False) for s in a.spines.values()]
fig.text(.04, .675, "Where each video lies in its file", fontsize=31)
for x, c, n in ((.11, C, "libcef.dll 3.2272.2029"), (.55, Q, "Qt5WebKit.dll of Shotcut")): fig.text(x, .642, "■", color=c, fontsize=26); fig.text(x+.03, .642, n)
a = fig.add_axes([.11, .075, .85, .555]); [a.axhline(i, color="#262626", lw=1.5, zorder=0) for i in range(16)]
for m in re.finditer(r"BRINE +(\d+) \|.*?= (\w+) +(\d+) to +(\d+) ", t):
    n, k, x, y = int(m[1]), m[2], int(m[3])/1e6, int(m[4])/1e6
    for r in ([8, 14] if n == 8 else [n]): a.barh(r, y-x, left=x, height=.66, color=C if k == "libcef" else Q, zorder=2)
a.set_yticks(range(16)); a.invert_yaxis(); a.set_xlim(0, 54.8); a.set_xticks(range(0, 51, 10)); a.set_xlabel("place in the file, millions of bytes"); a.set_ylabel("BRINE"); a.tick_params(length=0); [a.spines[k].set_visible(False) for k in ("top", "right", "left")]
fig.savefig(sys.argv[2], facecolor=bg)
