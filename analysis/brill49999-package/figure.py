"""usage, from the project folder: B49999=WORK figure.py NOISE.pkl OUT.png"""
import sys, os, pickle, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.dont_write_bytecode = True; W = os.environ["B49999"]; noise, out = sys.argv[1:3]; sys.argv = ["x", noise, W, "-"]; sys.path.insert(0, "analysis/brill49999-package")
import waves as Q
r = pickle.load(open(W + "/waves.pkl", "rb")); v = Q.v; n0 = int(np.load(W + "/stream_n0.npy")); a = [x["a"] for k, x in pickle.load(open(noise, "rb")).items() if k.startswith("fa8ce465")][0][1600:, 0]
q = np.array([np.abs(a[i:i + 100]).max() for i in range(0, len(a) - 100, 100)]); e = (np.flatnonzero(q > .03)[-1] + 1) * 100; print("the noise falls silent at value", e, "= byte", e + 448, "of its file; in BRILL 49999 the file runs from %.3f s to %.2f s" % (Q.start + (1132 - 448) / 2400, Q.start + (1132 + e) / 2400))
plt.rcParams.update({"figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c", "text.color": "#ddd", "axes.labelcolor": "#ddd", "xtick.color": "#aaa", "ytick.color": "#aaa", "axes.edgecolor": "#444", "font.size": 11})
f, ax = plt.subplots(1, 4, figsize=(15, 6.4), gridspec_kw={"width_ratios": [2.3, 1, .75, 1]})
for k, c, l in ((("8f9439bb", "u8", 0), "#777777", "noise of ♐809259"), (("fa8ce465", "alaw", 0), "#5aa9ff", "noise of ♐150399")):
    R = r[k][0]; ax[0].plot([(x[1] + 448) / 1000 for x in R if x[1] < 262000], [Q.start + x[2] / 2400 for x in R if x[1] < 262000], "o", ms=4.5, color=c, label=l.replace("♐", ""), alpha=.95)
ax[0].set_xlabel("place in the file, thousand bytes"); ax[0].set_ylabel("best place in BRILL 49999, seconds"); ax[0].legend(facecolor="#0c0c0c", edgecolor="#444", loc="upper center", bbox_to_anchor=(.5, 1.1), ncol=2); ax[0].set_ylim(0, 150)
def im(q, i, n, w, t): q.imshow(v[i:i + n * w].reshape(n, w), aspect="auto", cmap="gray", vmin=0, vmax=255, interpolation="nearest", extent=(0, w, Q.start + (i + n * w) / 2400, Q.start + i / 2400)); q.set_title(t, fontsize=10.5); q.set_xlabel("byte of the row")
im(ax[1], 1132 + 6048, 169, 68, "First file:\n68-byte rows"); im(ax[2], -n0 + 68 - 90 * 28, 90, 28, "Second file:\n90 rows of 28"); im(ax[3], -n0 + 68, 622, 68, "Second file:\n622 rows of 68"); ax[1].set_ylabel("seconds")
plt.tight_layout(); plt.savefig(out, dpi=100)
