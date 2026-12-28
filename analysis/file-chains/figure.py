"""figure.py: every text that came near (miss under a quarter of its spread), as a point: across, miss over spread; up, miss over the smallest of its 20 mixtures. The corner at the lower left is a HIT. Smooth texts and texts of under 8 units of spread are left out, as in hits.py."""
import csv, pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from texts import SMOOTH
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = pathlib.Path(__file__).parent; TRUE = ("DOS stub", "DOS sentence", "MIT", "MIT warranty", "CRC-32 table")
def pts(f, keep):
    o = {}
    if not (H/f).exists(): return []
    for r in csv.DictReader(open(H/f), delimiter="\t", quoting=3):
        if float(r["spread"]) < 8 or any(w in r["text"] for w in SMOOTH) or not keep(r): continue
        k = (r["id"], r["side"], r["rate"], r["text"], r["reading"].split(" (")[0], r["direction"]); p = (float(r["miss/spread"]), float(r["miss"])/max(float(r["mixtures smallest"]), .05), r)
        rank = lambda e: (e[2]["result"] != "HIT", e[0], e[1])
        if k not in o or rank(p) < rank(o[k]): o[k] = p      # a HIT goes before a near miss of the same text
    return list(o.values())
ours = pts("ours.tsv", lambda r: r["text"] in TRUE and r["result"] == "HIT"); snd = [p for f in ("texts_clock.tsv", "texts_locus.tsv", "texts_own.tsv", "texts_noise.tsv") for p in pts(f, lambda r: True)]; fa = [p for p in snd if p[2]["result"] == "HIT" and p[2]["direction"] == "backwards"]; hit = [p for p in snd if p[2]["result"] == "HIT" and p[2]["direction"] == "forwards"]; rest = [p for p in snd if p[2]["result"] != "HIT"]      # backwards: the two judged false alarms in CHECKS.txt
B = "#0c0c0c"; fig, ax = plt.subplots(figsize=(10, 6), dpi=130, facecolor=B); ax.set_facecolor(B)
ax.fill_between([0, .2], 0, .5, color="#1d2a22", lw=0); ax.text(.004, .515, "first two conditions met; gray points in here fail the third (mixtures must miss by half the spread)", color="#9fb8a8", fontsize=10)
ax.scatter([p[0] for p in rest], [min(p[1], 2) for p in rest], s=9, c="#7d8791", alpha=.55, lw=0, label=f"soundtracks, near misses ({len(rest)})"); ax.scatter([p[0] for p in ours], [p[1] for p in ours], s=20, c="#3987e5", lw=0, label=f"this project's own test sounds, texts that are in them ({len(ours)})")
if hit: ax.scatter([p[0] for p in hit], [p[1] for p in hit], s=60, c="#d95926", marker="D", lw=0, label=f"LOCUS, found ({len(hit)} pairs of text and reading, at 10 places)")
if fa: ax.scatter([p[0] for p in fa], [p[1] for p in fa], s=60, facecolors="none", edgecolors="#c9c9c9", marker="D", lw=1.3, label=f"judged false alarms ({len(fa)})")
ax.set_xlim(0, .25); ax.set_ylim(0, 2.02); ax.set_xlabel("typical miss, as a share of the text's own spread", color="#d0d0d0"); ax.set_ylabel("miss, as a share of the best mixture of the same bytes", color="#d0d0d0"); ax.tick_params(colors="#a0a0a0"); ax.grid(color="#222222", lw=.6); ax.set_axisbelow(True)
for s in ax.spines.values(): s.set_visible(False)
ax.legend(loc="upper left", bbox_to_anchor=(0, 1.14), ncol=2, frameon=False, labelcolor="#d0d0d0", fontsize=9); fig.savefig(H/"near-misses.png", facecolor=B, bbox_inches="tight"); print(len(ours), len(rest), len(hit), [(p[2]["id"], p[2]["text"]) for p in hit])
