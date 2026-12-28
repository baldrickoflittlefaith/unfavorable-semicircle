"""follow.py POINTS.npz FILE START : the points of the whole sound laid on FILE (signed bytes), point 0 of the alphabet at byte START. One line for each row of 326 points with sound; luck: the same rows at 40 other distances."""
import sys, numpy as np
P = np.load(sys.argv[1])["P"]; P = P[:10850]; b = np.fromfile(sys.argv[2], "i1").astype(float); s = int(sys.argv[3]); L = 163
r = lambda a, c: np.corrcoef(a, c)[0, 1] if a.std() > .5 and c.std() > .5 else 0.
o = []; g = np.random.default_rng(0)
for i in range(0, len(P)-L, L):
    q = np.clip(P[i:i+L], -40, 90); k = np.isfinite(q)
    if k.sum() < 120 or not (0 <= s+i-6 and s+i+L+6 <= len(b)): continue
    v = [r(q[k], b[s+i+d:s+i+d+L][k]) for d in range(-6, 7)]; j = int(np.argmax(v)); z = g.integers(0, len(b)-L, 40); o.append((i, v[6], j-6, v[j], max(r(q[k], b[x:x+L][k]) for x in z)))
if __name__ == "__main__":
    for x in o: print("points %5d  likeness %.2f  best within 6 bytes %+d %.2f  luck %.2f" % x)
    v = np.array([x[1] for x in o]); print("rows %d, at 0.8 or more %d, middle %.2f; luck highest %.2f" % (len(v), (v >= .8).sum(), np.median(v), max(x[4] for x in o)))
