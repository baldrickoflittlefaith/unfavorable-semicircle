"""figure.py CONTROLS.tsv SCAN.tsv OUT.png : clock and height of the steady one-in-four tone, our test files and all soundtracks."""
import sys, json, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from table import A
bg, fg, dim = "#0c0c0c", "#e6e6e6", "#8a8a8a"; plt.rcParams.update({"font.size": 11, "text.color": fg, "axes.labelcolor": fg, "xtick.color": fg, "ytick.color": fg, "axes.edgecolor": "#444"})
f, ax = plt.subplots(1, 2, figsize=(12, 5), sharex=True, sharey=True, facecolor=bg); O = {"vox": [], "ima": []}; S = []
for l in open(sys.argv[1]):
    d = json.loads(l); n = d["f"].split("/")[-1]; x = [q for q in A(d["ch"]["L"])[0] if q[0] >= 30 and q[3] >= .9]
    if x and n[:3] in O: O[n[:3]].append((x[0][1], x[0][2], x[0][4] == "smooth"))
for l in open(sys.argv[2]):
    d = json.loads(l); n = d["f"].split("/")[-1].lstrip("♐⊕ ").split("-")[0].replace(".webm", "").replace(".mp4", "")
    for c in "LR":
        for q in A(d["ch"].get(c, {"A": []}))[0][:1]:
            if q[0] >= 30: S.append((n+{"L": " left", "R": " right"}[c] if len(d["ch"]) > 1 else n, *q))
for i, a in enumerate(ax):
    a.set_facecolor(bg); a.set_xscale("log"); a.grid(color="#222"); a.set_ylim(.4, 1.02); a.set_axisbelow(True); a.set_xlabel("Clock, half bytes a second")
    for s in ("top", "right"): a.spines[s].set_visible(False)
for k, c, nm in (("vox", "#4fb3ff", "opened as VOX"), ("ima", "#ffa24a", "opened as IMA")):
    for soft in (True, False): v = np.array([(r, h) for r, h, s in O[k] if s == soft]); ax[0].scatter(v[:, 0], v[:, 1], c=c, marker="o" if soft else "^", s=42, alpha=.8, label=nm+(", rounded joining" if soft else ", sharp joining"))
ax[0].legend(facecolor=bg, edgecolor="#444", labelcolor=fg, loc="lower right", fontsize=10); ax[0].set_title("Test files made for this project", fontsize=12); ax[0].set_ylabel("Height of the tone, share of the full range"); ax[1].set_title("Soundtracks with 30 or more matching passages", fontsize=12); seen = set()
for n, w, r, h, ag, sh, nb, lk in S:
    hit = n.startswith(("SLIM", "HARVEST")); ax[1].scatter(r, h, c="#4fb3ff" if hit else dim, marker="o" if sh.startswith("smooth") else "^", s=70 if hit else 32)
    b = n.split(" ")[0]
    if b in seen: continue
    seen.add(b); lab = {"SLIM": "SLIM 0 and 1, right", "CLEAN": "CLEAN 0 to 2, left"}.get(b, n); ax[1].annotate(lab, (r, h), xytext=(8, 6), textcoords="offset points", color=fg if hit else dim, fontsize=10)
print(S); plt.tight_layout(); plt.savefig(sys.argv[3], dpi=110, facecolor=bg)
