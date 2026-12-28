"""figure.py: brine0_qtwebkit.txt (figure_data.py) as a picture."""
import pathlib, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = pathlib.Path(__file__).parent; d = np.loadtxt(H/"brine0_qtwebkit.txt", skiprows=1); t = (d[:, 0]+3000)/5000
fig, ax = plt.subplots(figsize=(11, 4.6), facecolor="#0c0c0c"); ax.set_facecolor("#0c0c0c")
ax.plot(t, d[:, 4], "o", ms=5, color="#d95926", label="The library with its bytes backward (control)"); ax.plot(t, d[:, 1], "o", ms=5, color="#3987e5", label="Qt5WebKit.dll 5.5.1, 64-bit")
for a, b, s in ((0, 105828/5000, "table of functions"), (105828/5000, 355638/5000, "machine code"), (355638/5000, 765300/5000, "Web Inspector, two stretches"), (765300/5000, 180, "names and tables")):
    ax.text((a+b)/2, 1.09, s, color="#c3c2b7", ha="center", va="center", fontsize=9.5)
    if a: ax.axvline(a, color="#3a3a38", lw=1)
ax.set(xlim=(0, 180), ylim=(0, 1.16), xlabel="Seconds into BRINE 0 (5,000 bytes a second)", ylabel="Likeness of the best place"); ax.set_yticks([0, .2, .4, .6, .8, 1]); ax.set_xticks(range(0, 181, 30))
ax.xaxis.label.set_color("#c3c2b7"); ax.yaxis.label.set_color("#c3c2b7"); ax.tick_params(colors="#c3c2b7", length=0); ax.grid(axis="y", color="#262625", lw=.8); ax.set_axisbelow(True); [s.set_visible(False) for s in ax.spines.values()]
fig.legend(*ax.get_legend_handles_labels(), loc="lower center", ncol=2, frameon=False, labelcolor="#ffffff", fontsize=9.5); fig.tight_layout(rect=(0, .07, 1, 1)); fig.savefig(H/"brine0_qtwebkit.png", dpi=130, facecolor="#0c0c0c")
