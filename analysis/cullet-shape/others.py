"""Check 6: do other 3D videos send closed faces? nice python -B analysis/cullet-shape/others.py"""
import numpy as np, glob, re, os
rng = np.random.default_rng(0)
def score(g):
    """share of the groups that move by 1.5 levels or more whose fifth point is nearer the first than the third is; and how many move"""
    g = g[np.linalg.norm(g - g.mean(1, keepdims=True), axis=2).max(1) >= 1.5]; return ((np.linalg.norm(g[:, 4] - g[:, 0], axis=1) < np.linalg.norm(g[:, 2] - g[:, 0], axis=1)).mean() if len(g) >= 20 else np.nan), len(g)
def best(v):
    out = []
    for s in range(6):                      # six frames with one repeat, wherever it is, and five frames as they come
        n = (len(v) - s) // 6; g = v[s:s + 6 * n].reshape(n, 6, 3)
        for r in range(1, 6): out.append((*score(g[:, [k for k in range(6) if k != r]]), "six, from %d, without place %d" % (s, r + 1)))
    for s in range(5): n = (len(v) - s) // 5; out.append((*score(v[s:s + 5 * n].reshape(n, 5, 3)), "five, from %d" % s))
    return max((o for o in out if o[0] == o[0]), default=(np.nan, 0, "too few groups move"))
names = ["one-offs/cullet", "one-offs/stem", "one-offs/hull", "one-offs/diagonal"] + ["series/" + os.path.basename(f)[:-4] for w in ("dual", "locus", "fend", "breadth") for f in sorted(glob.glob("viewer/composites/series/%s-*.rgb" % w), key=lambda f: int(re.findall(r"-(\d+)\.", f)[0]))]
print("best of 35 ways to cut into groups; then the same frames in random order inside runs of 30"); hit = []
for n in names:
    v = np.fromfile("viewer/composites/%s.rgb" % n, "u1").reshape(-1, 3).astype(float); m = len(v) // 30 * 30; c = np.take_along_axis(v[:m].reshape(-1, 30, 3), rng.permuted(np.tile(np.arange(30), (m // 30, 1)), axis=1)[:, :, None], 1).reshape(-1, 3); b, k = best(v), best(c); print("%-20s %.3f of %6d (%s) | control %.3f" % (n[n.index("/") + 1:], *b, k[0])); hit += [n] * int(b[0] >= .8)
    if n.endswith("stem"): b = best(v[:42]); g = v[:60].reshape(-1, 6, 3); print("   stem, first ten groups of six: fifth point to the first", np.linalg.norm(g[:, 4] - g[:, 0], axis=1).round(0).astype(int).tolist(), "sixth to the first", np.linalg.norm(g[:, 5] - g[:, 0], axis=1).round(0).astype(int).tolist(), "third to the first", np.linalg.norm(g[:, 2] - g[:, 0], axis=1).round(0).astype(int).tolist())
print("over the mark of 0.8:", hit)
