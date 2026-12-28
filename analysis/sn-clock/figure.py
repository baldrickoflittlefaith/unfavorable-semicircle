"""figure.py OUT : left, one sample of BELT 1 read at its clock at two speeds; right, where the clocks lie between the quarter semitones."""
import sys, pickle, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; plt.style.use("dark_background"); plt.rcParams.update({"figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c"})
from records import *
V = pickle.load(open(f"{W}/BE/values.pkl", "rb")); like, rev = pickle.load(open(f"{W}/BE/pairs.pkl", "rb")); N = 36*60
c = [(like[i, j], i, j) for i in range(len(V)) for j in range(len(V)) if V[i][0] == V[j][0] == "BE1" and V[j][4] < V[i][4]*.97 and like[i, j] >= .9 and rev[i, j] < .7 and min(len(V[i][5]), len(V[j][5])) > N+400]; _, i, j = max(c); v, w = V[i][5], V[j][5]; best = (0,)
for o in range(0, len(v)-N, 97):
    t = v[o:o+N]; t = t-t.mean()
    k = np.correlate(w, t, "valid")/np.sqrt(np.maximum(np.convolve(w*w, np.ones(N), "valid"), 1e-6))/np.linalg.norm(t); best = max(best, (float(k.max()), o, int(k.argmax())))
m, o, u = best; fig, ax = plt.subplots(1, 4, figsize=(13, 5.2), gridspec_kw={"width_ratios": [1, 1, 1.5, 1.5]})
for a, x, k, s in ((ax[0], v, i, o), (ax[1], w, j, u)):
    y = x[s:s+N].reshape(-1, 36); q = np.percentile(abs(y), 99); a.imshow(y, cmap="gray", vmin=-q, vmax=q, aspect="auto", interpolation="nearest"); a.set_title(f"⊕BELT 1, {int(V[k][2]//60)}:{V[k][2]%60:04.1f}\n{V[k][4]:,.0f} values a second", fontsize=10); a.set_xlabel("36 values to a row"); a.set_yticks([])
for a, s, n in ((ax[2], "BE", "⊕BELT"), (ax[3], "RATE", "⊕RATE")):
    R = [l.split("\t") for l in open(f"{H}/survey-{s}.tsv")][1:]; q = np.array([t[2] for t in {(r[0], r[1], round(float(r[6]), 2)) for r in R if r[11].strip() == "1"}]); a.hist((q+.005) % .25-.005, np.arange(-.005, .2451, .01), color="#7fb2e5"); a.axhline(len(q)/25, color="#888", lw=1, ls="--"); a.set_title(f"{n}: {len(q)} different clocks", fontsize=10); a.set_xlabel("semitones past the nearest quarter step\nunder 44,100 a second"); a.set_ylabel("clocks"); [a.spines[k].set_visible(False) for k in ("top", "right")]
plt.tight_layout(); plt.savefig(sys.argv[1], dpi=110); print("likeness of the two readings %.2f over %d values" % (m, N), V[i][:3], V[j][:3], round(V[i][4]), round(V[j][4]))
