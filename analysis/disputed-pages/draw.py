"""Draws dots.png (stray dots in each video, by date), rhythm.png (size of the step at each of six places), four joined copies of CFO, and COEF enlarged. From the project folder:
nice python3 -B analysis/disputed-pages/draw.py      Dots: analysis/dots-survey/series.tsv. Steps: viewer/composites/."""
import csv, datetime as D, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
BG, INK, DIM, FAINT, BLUE, ORANGE, GREEN = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#303034", "#338ced", "#e76624", "#5fc48a"; O = "analysis/disputed-pages/"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 20, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": DIM})
# the same videos as in analysis/dots-survey/figure.py: frames of one plain colour. NODE's counts are smudges, so it is drawn at 0
skip = "OR DELOCK nameless PER REDLOC LONE WINGSET RETIO RESQEN SQEN CREM LOVE CRIMP RECOVER HULL UPRIGHT LANYARD BRING RATE +BELT +BROTHER BERING DIFF GEN LIMIT ROOT".split() + ["BRILL B", "MAX_TEND MALFORM"]
f, a = plt.subplots(figsize=(10, 7.2)); seen = set()
for r in csv.DictReader(open("analysis/dots-survey/series.tsv"), delimiter="\t"):
    if r["series"] in skip or r["channel"] in ("SN", "imitation"): continue
    m, lo, hi = (0, 0, 0) if r["series"] == "NODE" else (float(r["mean"]), float(r["low"]), float(r["high"]))
    c, k, l = {"OT": (GREEN, "s", "OT channel"), "third": (ORANGE, "D", "Third channel and second Twitter account"), "twitter2": (ORANGE, "D", "Third channel and second Twitter account")}.get(r["channel"], (BLUE, "o", "Accepted accounts"))
    d = D.date.fromisoformat(r["date"]); a.plot([d, d], [lo, hi], color=c, alpha=.45, lw=2); a.plot(d, m, k, color=c, ms=11 if k == "s" else 9, mec=BG, mew=1, label=None if l in seen else l, zorder=4 if k == "s" else 3); seen.add(l)
a.axvline(D.date(2017, 9, 15), color=DIM, ls=(0, (4, 4)), lw=1.5); a.text(D.date(2017, 9, 28), 10.3, "September 15, 2017:\nlast accepted video", fontsize=17, color=DIM, va="top")
a.set_ylim(-.6, 15); a.set_yticks(range(0, 11, 2)); a.set_ylabel("Clear dots in one picture"); a.grid(axis="y", color=FAINT, lw=1); a.set_axisbelow(True); [a.spines[x].set_visible(False) for x in ("top", "right")]
a.set_xlim(D.date(2015, 3, 1), D.date(2020, 2, 15)); a.set_xticks([D.date(y, 1, 1) for y in range(2016, 2021)]); a.set_xticklabels(range(2016, 2021)); a.legend(loc="upper left", frameon=False, fontsize=18, borderpad=0, handletextpad=.3); f.tight_layout(); f.savefig(O + "dots.png", dpi=100, pil_kwargs={"optimize": True}); plt.close(f)

f, A = plt.subplots(2, 2, figsize=(10, 7.6), sharey=True)
for x, (n, t, c, p) in zip(A.ravel(), (("port", "PORT, third channel", ORANGE, 4), ("cfo", "CFO, third channel", ORANGE, 4), ("cullet", "CULLET, OT channel", GREEN, 3), ("stem", "STEM, second channel", BLUE, 3))):
    v = np.fromfile(f"viewer/composites/one-offs/{n}.rgb", np.uint8).reshape(-1, 3).astype(np.int16); d = np.abs(np.diff(v, axis=0)).max(1); i = np.arange(1, len(v)) % 6; m = np.array([d[i == (p + k) % 6].mean() for k in range(6)]); m /= m[[1, 2, 4, 5]].mean()
    x.bar(range(6), m, color=[c if k in (0, 3) else FAINT for k in range(6)], width=.72); x.set_title(t, fontsize=20, loc="left"); x.set_xticks(range(6)); x.set_xticklabels(["repeat", 1, 2, 3, 4, 5], fontsize=17); [x.spines[s].set_visible(False) for s in ("top", "right", "left")]; x.set_yticks([0, 1, 2]); x.set_ylim(0, 2.25); x.grid(axis="y", color=FAINT, lw=1); x.set_axisbelow(True)
    [x.text(k, m[k] + .05, f"{m[k]:.2f}", ha="center", fontsize=17, color=c) for k in (0, 3)]; print(n, m.round(2))
f.supxlabel("Frames after the repeat", fontsize=19); f.supylabel("Change of color (1 = ordinary)", fontsize=19); f.tight_layout(); f.savefig(O + "rhythm.png", dpi=100, pil_kwargs={"optimize": True})
from PIL import Image
t = Image.open("analysis/widths-and-delock/pictures/cfo-365.png").convert("RGB"); w, h = t.size; o = Image.new("RGB", (2 * w, 2 * h)); [o.paste(t, (w * i, h * j)) for i in (0, 1) for j in (0, 1)]; o.save(O + "cfo-four-copies.png", optimize=True)
t = Image.open("analysis/widths-and-delock/pictures/coef-83.png").convert("RGB"); t.resize((t.width * 8, t.height * 8), 0).save(O + "coef-83-enlarged.png", optimize=True)
