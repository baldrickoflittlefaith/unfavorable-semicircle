"""nice PY -B analysis/mnat-round13/figures.py   (from the project folder): seven.png from seven_twitter.txt and seven_youtube.txt"""
import re, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
A = "analysis/mnat-round13/"; t = open(A + "seven_twitter.txt").read().splitlines(); p = dict((m[0], int(m[1])) for m in re.findall(r"(\S)([+-]\d+)", next(t[i + 1] for i, l in enumerate(t) if l.startswith("last tweet")).split(":")[1])); L = {m[0]: float(m[1]) for m in re.findall(r"(\S)(\d\.\d{3})", open(A + "seven_youtube.txt").readline().split("|")[0].split(":")[1])}
assert len(p) == len(L) == 36; ink, grey = "#0b0b0b", "#52514e"; f, a = plt.subplots(figsize=(8, 5), dpi=130, facecolor="#fcfcfb"); a.set_facecolor("#fcfcfb")
for q in p:
    s = q in "1489FVX"; a.plot(L[q], p[q], "o", ms=9 if s else 8, color="#2a78d6" if s else "#898781", mec="#fcfcfb", mew=1.5, zorder=3)
    if s or q in "AZIT3S": a.annotate(q, (L[q], p[q]), xytext={"F": (7, -11)}.get(q, (7, 4)), textcoords="offset points", color=ink, fontsize=11, weight="bold" if s else "normal")
a.axhline(0, color="#c3c2b7", lw=1, zorder=1); a.set_ylim(-50, 130); a.set_xlim(1.45, 2.27); a.grid(axis="y", color="#e1e0d9", lw=.7, zorder=0); [s.set_visible(False) for s in a.spines.values()]; a.tick_params(length=0, colors=grey)
a.set_xlabel("Length of the recording, seconds", color=grey); a.set_ylabel("Pause before the upload, thousandths of a second\nabove or below the usual 38 seconds", color=grey)
a.text(1.80, 92, "The seven that mnat named", color=ink, fontsize=11); a.plot(1.78, 95, "o", ms=9, color="#2a78d6"); a.text(1.80, 68, "The other 29 characters", color=ink, fontsize=11); a.plot(1.78, 71, "o", ms=8, color="#898781"); f.tight_layout(); f.savefig(A + "seven.png")
