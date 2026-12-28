"""Third test in plan.txt: as walls.py, then refine turn, size, shift, stretch and slant.  python3 analysis/dual-lock/stretch.py OUT.tsv [planted | planted-all]"""
import sys
from walls import *


def climb(E, V, p, seed, steps=700):
    r = np.random.default_rng(seed)
    def sc(p):
        T, M = turn(E, p[0] * D2, p[1], p[2], N2, p[3], p[4], p[5], p[6]); k = M.sum(); v = V[M]; t = T[M] - T[M].mean(); v = v - v.mean(); full = ((V - V.mean()) ** 2).sum(); return float((t * v).sum() / np.sqrt((t * t).sum() * max((v * v).sum(), .15 * full) + 1e-9))
    p = np.array(p, float); e = sc(p)
    for i in range(steps):
        w = .9945 ** i; z = p + np.r_[r.normal(0, .06 * w), r.normal(0, 6 * w), 0, r.normal(0, 4 * w, 2), r.normal(0, .06 * w), r.normal(0, .08 * w)] * (r.random(7) < .6)
        if .5 < z[0] < 2 and .6 < z[5] < 1.67 and abs(z[6]) < .7 and (x := sc(z)) > e: p, e = z, x
    return e, p


def best(im, V, pool, ways=(0, 1)):
    out = []
    for q in ways:
        E = edgeset(im)[q]; R = look(E, V, pool); tops = []
        for r in R:
            if all(r[3] != t[3] or abs((r[2] - t[2] + 180) % 360 - 180) > 12 or abs(np.log(r[1] / t[1])) > .12 for t in tops): tops.append(r)
            if len(tops) == 12: break
        C = list(pool.map(lambda a: climb(E, V, [a[1][1], a[1][2], a[1][3], a[1][4], a[1][5], 1, 0], a[0]), enumerate(tops))); out.append((R[0][0],) + max(C, key=lambda c: c[0]))
    return out


if __name__ == "__main__":
    out = sys.argv[1]; P = pics.short(pics.pictures()); S = pics.short(pics.shapes()); pool = ThreadPoolExecutor(5); fh = open(out, "w"); fh.write("picture\tshape\tedges\tbefore\tafter\tsize,turn,mirror,dx,dy,stretch,slant\n")
    if "planted" in sys.argv: jobs = [("LOCK", f"planted {n} {s}", pics.planted(P["LOCK"], n, s, False)) for n in (0, .3, .5, .7) for s in range(2)] + [(f"B rings {i}", "planted 0.5 0", pics.planted(P["LOCK"], .5, 0, False)) for i in range(6)]
    elif "planted-all" in sys.argv: jobs = [(p, "planted 0.5 0", pics.planted(P["LOCK"], .5, 0, False)) for p in P if p[:2] == "A "]
    else: jobs = [(p, "DUAL", S["DUAL"]) for p in P] + [("LOCK", s, S[s]) for s in S if s != "DUAL"]
    for p, s, X in jobs:
        for q, (a, e, z) in enumerate(best(P[p], wallmap(X), pool)): fh.write(f"{p}\t{s}\t{WAYS[q]}\t{a:.4f}\t{e:.4f}\t" + ",".join(f"{x:.4f}" for x in z) + "\n"); print(f"{p:22s} {s:16s} {WAYS[q]:6s} {a:.3f} -> {e:.3f}", flush=True)
        fh.flush()
