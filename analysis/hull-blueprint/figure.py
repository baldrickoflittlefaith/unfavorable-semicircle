"""figure.py OUT.png : what each version of the engine predicts, and what HULL holds; numbers from layout.txt, feature_dates.txt and fib.txt. Run: PYTHON -B figure.py hull-blueprint.png"""
import sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13, "text.color": "#e6e6e6", "axes.labelcolor": "#e6e6e6"}); BG, G, Y, N = "#0c0c0c", "#9a9a9a", "#e8a33d", "#2a2a2a"; Bl = "#5b9bd5"
f, (a, b) = plt.subplots(2, 1, figsize=(10, 8.3), facecolor=BG, gridspec_kw={"height_ratios": [1, 2.1], "hspace": .5}); [q.set_facecolor(BG) for q in (a, b)]
a.set_title("HULL's sound: two pieces, laid over each other", loc="left", fontsize=15, color="#fff", pad=10)
for y, x0, x1, c, t in ((1, .09, 15.9, Bl, "first piece"), (0, 12.14, 20.33, Y, "second piece")): a.barh(y, x1-x0, left=x0, height=.62, color=c, alpha=.9); a.text(x0-.2 if y == 0 else x0+.9, y, t, va="center", ha="right" if y == 0 else "left", color="#e6e6e6" if y == 0 else "#0c0c0c", fontsize=13)
a.barh(1, .67, left=.09, height=.62, color="#d5e6f7"); a.annotate("search index", (.4, 1.31), (.4, 1.72), color="#d5e6f7", fontsize=12, ha="left", arrowprops={"arrowstyle": "-", "color": "#d5e6f7"}); a.text(7.4, 1.72, "joints of the boxes", color=Bl, ha="center", fontsize=12)
a.text(16.2, 0, "“This node is disabled …”", va="center", ha="center", color="#0c0c0c", fontsize=12.5)
a.set(xlim=(0, 20.5), ylim=(-.45, 2.1), yticks=[], xticks=range(0, 21, 5)); a.set_xlabel("seconds", fontsize=12); a.tick_params(colors=G); [s.set_visible(False) for s in a.spines.values()]
V = ["4.4", "4.5", "4.6", "4.7", "4.8", "4.9–4.10"]
R = [("Search index\nof two-byte text", ["0 of 125", "0 of 172", "0 of 348", "160 of 499", "241 of 740", "285 of 1,044"], [0, 0, 0, 1, 1, 1], "files that hold it"),
     ("“This node is\ndisabled …”", ["0 of 125", "0 of 172", "0 of 348", "91 of 499", "143 of 740", "170 of 1,044"], [0, 0, 0, 1, 1, 1], ""),
     ("Fields of a joint:\nmisfit in the sound", ["42.5", "5.0", "4.9", "9.0", "39.5", "38.1"], [0, 1, 1, 1, 0, 0], "")]
b.set_title("Which version of the engine writes what HULL holds", loc="left", fontsize=15, color="#fff", pad=22); b.set(xlim=(-2.35, 6), ylim=(-.62, 3.0)); b.axis("off")
for i, v in enumerate(V): b.text(i+.5, 2.72, v, ha="center", fontsize=14, color=Y if v == "4.7" else "#e6e6e6", weight="bold" if v == "4.7" else "normal")
for r, (t, L, ok, _) in enumerate(R):
    y = 2-r; b.text(-2.35, y+.02, t, va="center", fontsize=13)
    for i, (l, k) in enumerate(zip(L, ok)): b.add_patch(plt.Rectangle((i+.04, y-.4), .92, .8, color="#2f6b3f" if k else N)); b.text(i+.5, y, l.replace(" of ", "\nof "), ha="center", va="center", fontsize=12, color="#fff" if k else G)
b.add_patch(plt.Rectangle((3, -.5), 1, 3.0, fill=False, ec=Y, lw=2.5)); b.text(-2.35, -.6, "Green: agrees with HULL. Counts: public Blueprints of that version. Misfit: middle of 13 places, in bytes of 0 to 255.", fontsize=10.5, color=G, va="top")
f.savefig(sys.argv[1], dpi=140, facecolor=BG, bbox_inches="tight", pad_inches=.2)
