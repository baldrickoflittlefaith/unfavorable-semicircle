"""figure7.py : the unexplained lines of CLEAN's list, wave and bytes (CLEAN 0, 100 bytes a second, median of 41 rounds)"""
from odd7 import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
Y = loop100(0, p=.005); v = BL.copy(); v[OL] = [33, 147, 35, 36, 13, 10, 120, 37, 120, 145, 153, 174, 169]
fig, ax = plt.subplots(1, 2, figsize=(13, 4.2), gridspec_kw=dict(width_ratios=[26, 15]), sharey=True); fig.patch.set_facecolor("#111")
for a, (s, e), new in ((ax[0], (24, 53), {27: "!", 30: "\u201c", 33: "#", 36: "$", 41: "x", 42: "%", 43: "x", 46: "\u2018"}), (ax[1], (688, 703), {694: "\u2122", 697: "\u00ae", 700: "\u00a9"})):
    k = np.arange(s, e); a.plot((k[:, None] + np.arange(PH)[None] / PH).ravel(), Y[s:e].ravel(), color="#6aa9d8", lw=1.2); a.scatter(k, v[k], s=16, color=["#ffa94d" if i in new else "#999" for i in k], zorder=3)
    for i in k:
        t = new.get(i) or (chr(int(v[i])) if 32 < v[i] < 127 else {178: "\u00b2", 166: "\u00a6"}.get(int(v[i]))); 
        if t: a.text(i, v[i] + 9, t, color="#ffa94d" if i in new else "#ccc", ha="center", fontsize=15); a.text(i, v[i] - 17, int(v[i]), color="#aaa", ha="center", fontsize=8)
    a.set_facecolor("#111"); a.tick_params(colors="#aaa"); a.set_ylim(-20, 210); a.set_xlabel("place in one round of 767 bytes", color="#aaa"); [q.set_color("#444") for q in a.spines.values()]
ax[0].set_ylabel("height of the wave, 0 to 255", color="#aaa"); plt.tight_layout(); plt.savefig("clean-odd-lines.png", dpi=110)
