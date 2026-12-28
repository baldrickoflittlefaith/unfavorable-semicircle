"""The four pictures of this round. python -B figures.py RAR WORK ; after all other programs."""
import sys; from lib import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from PIL import Image
W = sys.argv[2]; plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
u = np.load(W + "/upright2.npz"); g = lambda a, c, k: np.clip(c + a * k, 0, 255); z = lambda a: np.kron(a, np.ones((8, 8)))
import upright as U; U.d = u["e"]; n = U.study(frames(W + "/p2.webm")[U.ix].astype("f4"), "plant", tuple(u["WebM_p"]), say=False)
P5 = [("UPRIGHT, average of the\nframes, lined up", g(u["WebM_A"], 0, 1)), ("DELOCK's still opening,\nfitted (79% of it)", g(u["WebM_Q"][2], 0, 1)), ("What is left,\nas it is", g(u["WebM_R"], 128, 1)), ("What is left,\nthree times stronger", g(u["WebM_R"], 128, 3)), ("First half of the frames,\nthree times", g(u["WebM_hr"][0], 128, 3)), ("Second half of the frames,\nthree times", g(u["WebM_hr"][1], 128, 3)), ("Control: made from DELOCK\nalone, left over, as it is", g(n["R"], 128, 1)), ("Control,\nthree times stronger", g(n["R"], 128, 3))]
f, a = plt.subplots(2, 4, figsize=(15, 8.4))
for q, (t, i) in zip(a.ravel(), P5): q.imshow(z(i), cmap="gray", vmin=0, vmax=255, interpolation="nearest"); q.set_title(t, fontsize=11); q.axis("off")
f.tight_layout(); f.savefig("upright-remainder.png", dpi=90); plt.close()
U.d = U.D.mean(0)          # moments.py compares with the average, not with the opening
import moments as M
f, a = plt.subplots(figsize=(11, 3.8)); t = np.arange(M.N)
for k, c, l in ((0, "#0072B2", "first half of UPRIGHT"), (1, "#D55E00", "second half")): a.plot(t, M.score(M.z["WebM_hr"][k], M.keep), color=c, lw=1.5, label=l)
a.axhline(0, color="#999", lw=.6); a.set_xlabel("second of DELOCK at which the window of 3 seconds begins"); a.set_ylabel("likeness between the bars"); a.annotate("seconds 0 to 2,\nthe still opening", (1, .58), (12, .5), arrowprops=dict(arrowstyle="-", color="#555")); a.annotate("53 to 55, this project's\nearlier answer", (53, .13), (58, .3), arrowprops=dict(arrowstyle="-", color="#555")); a.legend(frameon=False, loc="upper right"); f.tight_layout(); f.savefig("upright-moments.png", dpi=100); plt.close()
B = np.load(W + "/brother_WebM.npy").reshape(512, 512, 3); C = np.roll(B, (256, 256), (0, 1)); s = slice(195, 262), slice(256, 345); L = set(int(i) + k for i in np.load(W + "/levels.npy") for k in (-2, -1, 0, 1, 2)); m = np.load(W + "/map_WebM.npy")
f, a = plt.subplots(1, 3, figsize=(15.5, 5), gridspec_kw=dict(width_ratios=(1.33, 1.33, 1.15)))
for q, I, t in ((a[0], C, "The square at the corners (a part)"), (a[1], B, "The same place in the middle")): q.imshow(np.clip(I[s], 0, 255).astype(np.uint8), interpolation="nearest"); q.set_title(t); q.axis("off")
h = a[2].imshow(m, cmap="cividis", vmin=0, vmax=1); a[2].set_title("Share of lit values on the few exact levels"); a[2].axis("off"); f.colorbar(h, ax=a[2], fraction=.046); f.tight_layout(); f.savefig("brother-levels.png", dpi=100); plt.close()
import whistle as H
r, x = H.sound(glob.glob(f"{P}/archive-org/unfavorable-semicircle-archive/extracted/*/Second YouTube/*LANYARD.mp4")[0]); x = x[:, 0]; fr, p = H.spec(x, r); lev, hz = H.course(x, r, 2733, 20)
f, a = plt.subplots(1, 2, figsize=(13, 3.8)); k = (fr > 1500) & (fr < 4500); a[0].plot(fr[k], p[k] - p[k].max(), color="#0072B2", lw=1); a[0].set_xlabel("Hz"); a[0].set_ylabel("decibels under the highest"); a[0].annotate("2,733 Hz, 29 Hz wide", (2733, 0), (3000, -3), arrowprops=dict(arrowstyle="-", color="#555"))
ok = lev > np.median(lev) - 20; h = len(lev) // 2; lg = np.arange(3, 121)
for v, c, l in ((slice(0, h), "#0072B2", "first half"), (slice(h, None), "#D55E00", "second half")): a[1].plot(lg * .05, H.self_like(lev[v], ok[v], lg), color=c, lw=1.4, label=l)
for i in range(1, 10): a[1].axvline(i * .66665, color="#bbb", lw=.7 if i != 5 else 2, zorder=0)
a[1].set_xlabel("seconds later (gray: multiples of the beat; thick: five beats)"); a[1].set_ylabel("likeness of the loudness"); a[1].legend(frameon=False); f.tight_layout(); f.savefig("lanyard-band.png", dpi=100)
