"""python water_lead.py > water_lead.txt : see CHECKS.txt, 04:20."""
from made import *; from marks import marks
mp = water_map(); r = np.load(WORK + "/fits/BRING-water-10-1.npy"); sc = [s for s in np.unique(r[:, 1]) if 40 < s < 80]; w = r[r[:, 0] == 0]
k = w[np.isin(w[:, 1], sc)]; print("BRING: best at each scale", " ".join("%.3f" % k[k[:, 1] == s, 6].max() for s in sc), "| highest %.3f" % k[:, 6].max(), flush=True)
for j in range(int(sys.argv[1]) if len(sys.argv) > 1 else 1, 9):
    m = search(Picture(moved(j), MASK, 1.5, 6), mp, AX, AY, AH, sc); m = m[m[:, 0] == 0]; print("moved BRING %d: highest %.3f" % (j, m[:, 6].max()), flush=True)
q = Picture(*bring(), 1.5, 6); fine = dict(turns=np.arange(-3, 3.1, .75), sizes=1.01 ** np.arange(-4, 5.)); o = []
for i in w[:, 6].argsort()[::-1][:150]: o.append((near(q, mp, w[i, 4], w[i, 5], w[i, 1], w[i, 2], int(w[i, 3]), px=2, **fine), int(w[i, 3]), w[i, 6]))
for v, m, b in sorted(o, key=lambda t: -t[0][0])[:6]: print("refined %.3f (halves %.3f, %.3f; before %.3f), %.1f m, turn %.1f, mirrored %d, %.3f N %.3f W" % (*v[:3], b, v[3], v[4], m, *(lambda p: (p[0], -p[1]))(unmerc(*v[5:7]))))
i = np.flatnonzero((abs(w[:, 1] - 56.2) < .1))[w[abs(w[:, 1] - 56.2) < .1, 6].argmax()]; v = near(q, light_map(), w[i, 4], w[i, 5], w[i, 1], w[i, 2], int(w[i, 3]), px=4, **fine); print("the 56.2 m place by brightness: %.3f (halves %.3f, %.3f)" % v[:3])
