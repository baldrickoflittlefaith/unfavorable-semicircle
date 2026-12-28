"""figure.py: the soundtracks of LOCUS laid along their files (places from CHECKS.txt; millions of bytes)."""
import pathlib, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S = 4.716896; B, O, G, I, M = "#3987e5", "#d95926", "#2c2c2a", "#ffffff", "#c3c2b7"; fig, ax = plt.subplots(figsize=(12, 5.6), facecolor="#0c0c0c"); ax.set_facecolor("#0c0c0c")
def bar(y, a, b, c, t="", ink=I, h=.42, **k): ax.barh(y, b-a-.12, left=a+.06, height=h, color=c, **k); ax.text((a+b)/2, y, t, color=ink, ha="center", va="center", fontsize=9.5)
def head(y, t): ax.text(0, y, t, color=I, fontsize=11, ha="left", va="center")
head(6.55, "Command & Conquer 3 Tiberium Wars: three files, end to end")
bar(6, 0, 2.485312, G, "", M); bar(6, 2.485312, 3.596616, G, "", M); bar(6, 3.596616, 17.66, G, "", M); ax.text(17.9, 6, "Third file: the game program, build 1.6.2717 (its length is read with blur)", color=M, fontsize=9.5, va="center"); ax.text(17.9, 5.52, "First file: game description, 2,485,312 bytes. Second: launcher, version 1.9.0.0, 1,111,304 bytes", color=M, fontsize=9.5, va="center")
[ax.text(x, 6, t, color=M, ha="center", va="center", fontsize=9.5) for x, t in ((1.24, "1"), (3.04, "2"), (10.6, "3"))]
for i, t in enumerate(("2", "14", "6")): bar(5.52, i*S, (i+1)*S, B, t)
head(4.25, "libcef.dll, 64-bit: Chromium Embedded Framework on Chromium 49.0.2623.87, built in d:\\cef-20160616")
bar(3.7, 0, 72, G, "machine code, then constants and texts (total length estimated: 72 million bytes)", M)
for t, a in (("3, 10", 1.810548), ("1", 6.527444), ("15", 11.244340), ("12, 7", 15.961236), ("8", 20.678132)): bar(3.22, a, a+S, B, t)
a0 = 28.143578
for i, t in enumerate(("0, 5", "", "", "13", "4", "", "9, 11")):
    if t: bar(2.74, a0+i*S, a0+(i+1)*S, O, t)
    else: bar(2.74, a0+i*S, a0+(i+1)*S, "none", "not heard", "#8f8e86", edgecolor="#5a5a55", lw=.8, ls="--")
h = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (B, O, G)]; fig.legend(h, ["Soundtracks, in unbroken order", "Soundtracks of a second run through libcef.dll", "The files"], loc="lower center", ncol=3, frameon=False, labelcolor=I, fontsize=9.5)
ax.set(xlim=(-.3, 73), ylim=(2.35, 6.8), xlabel="Place in the files, in millions of bytes. The numbers in the bars are LOCUS videos"); ax.set_yticks([]); ax.set_xticks(range(0, 73, 10)); ax.xaxis.label.set_color(M); ax.tick_params(colors=M, length=0); ax.grid(axis="x", color="#262625", lw=.8); ax.set_axisbelow(True); [s.set_visible(False) for s in ax.spines.values()]
fig.tight_layout(rect=(0, .06, 1, 1)); fig.savefig(pathlib.Path(__file__).parent/"locus_files.png", dpi=130, facecolor="#0c0c0c")
