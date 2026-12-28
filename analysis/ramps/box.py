"""Tree order inside the shape's own bounding box (not the 0-255 cube). For each video: all 48 axis orders and directions with
the plain box, then the box is fine-tuned for the best one. Scores are the share of random pairs in the wrong order."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from cube import *


def fitbox(P, lo0, s0, fl, o, lev=4, seed=0, n=500):
    rng = np.random.default_rng(seed); fl = np.array(fl); Q = P * fl; lo = np.minimum(lo0 * fl, (lo0 + s0) * fl); s = s0.copy(); b = rel(key(Q, lo, s, o, lev))
    for i in range(n):
        w = 8 * .992 ** i + .1; l2, s2 = lo + rng.normal(0, w, 3) * (rng.random(3) < .5), s + rng.normal(0, w, 3) * (rng.random(3) < .5); v = rel(key(Q, l2, s2, o, lev))
        if v < b: b, lo, s = v, l2, s2
    return b, lo * fl, s


if __name__ == "__main__":
    raw = open(OUT + "/results/tree-orders.tsv", "w"); raw.write("video\torder\tshare of random pairs in the wrong order\n")
    L = lambda r: load([f"{DATA}/locus-{i}.s2.rgb" for i in r])
    sets = {"DUAL": held([f"{SERIES}/dual-{i}.rgb" for i in range(10)], 2), "FEND rest": np.load(TMP + "/fend.npy")[29404:], "LOCUS 0-7": L(range(8)), "STEM": load([ONE + "/stem.rgb"])}
    for n, P in sets.items():
        if "FEND" in n: a, b = np.array([0, 0, 25.]), np.array([254, 254, 175.])
        else: a, b = np.percentile(P, .1, 0), np.percentile(P, 99.9, 0)
        p = np.median(P[:len(P) // 6 * 6].reshape(-1, 6, 3), 1); R = []
        for fl in itertools.product((1, -1), repeat=3):
            f = np.array(fl); lo = np.minimum(a * f, b * f)
            for o in itertools.permutations(range(3)): R.append((round(float(rel(key(p * f, lo, b - a, o, 4))), 4), "".join(("+" if fl[c] > 0 else "-") + "RGB"[c] for c in o), fl, o))
        R.sort(); raw.writelines(f"{n}\t{x[1]}\t{x[0]}\n" for x in R); print(n, len(P), "box", a.round(), b.round(), "best orders", [r[:2] for r in R[:4]]); v, lo, s = fitbox(p, a, b - a, R[0][2], R[0][3]); print("   tuned %.4f" % v, "start corner", lo.round(1), "size", s.round(1))
        Q = p * np.array(R[0][2]); lo2 = lo * np.array(R[0][2]); print("   by level", [round(float(rel(key(Q, lo2, s, R[0][3], l))), 4) for l in range(1, 8)], flush=True)
