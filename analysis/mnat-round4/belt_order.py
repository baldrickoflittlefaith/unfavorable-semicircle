"""belt_order.py STRANDS.pkl PUB.pkl : do the strings of a strand stand in the order and at the distances of one public index? Marks: CHECKS.txt, step 3d"""
import sys, re, pickle, collections, numpy as np; from belt_file import strand, q, st, hold, G
def strings(o):
    f = np.isfinite(o); b = (np.where(f, o, 0) > .2) & f; e = np.flatnonzero(np.diff(np.r_[False, b, False].astype(int))); return [(int(a), o[a:z]) for a, z in zip(e[::2], e[1::2]) if 9 <= z - a <= 60]
def mis(h, c): d = h - h.mean(); g = np.clip(c @ d / (d @ d + 1e-9), 105, 145); b = np.clip(c.mean(1) - g * h.mean(), -6, 6); return np.sqrt(((g[:, None] * h + b[:, None] - c) ** 2).mean(1))
IX = []
for p in q:
    t = collections.defaultdict(list)
    for m in re.finditer(rb"(?=([\x0a-\x3d])\0\0\0([ -~]{9,60})\0)", p[1]):
        if m.group(1)[0] == len(m.group(2)) + 1: t[len(m.group(2))].append((m.start(2), m.group(2)))
    IX.append({n: (np.array([a for a, _ in v]), np.array([list(w) for _, w in v], float)) for n, v in t.items()})
def score(S, ix, tol=2, lim=6.):
    P = []
    for a, h in S:
        if len(h) in ix: pl, C = ix[len(h)]; e = mis(h, C); k = e < lim; P += [(int(x) - a, a) for x in pl[k]]
    if not P: return 0, 0
    P.sort(); D = np.array([p[0] for p in P]); best = (0, 0)
    for i in range(len(P)):
        j = np.searchsorted(D, D[i] + tol, "right"); n = len({p[1] for p in P[i:j]}); best = max(best, (n, int(D[i])))
    return best
gu = {g for i in hold for g in re.findall(rb"(?<![0-9A-Fa-f])[0-9A-F]{32}(?![0-9A-Fa-f])", q[i][1])}; allg = sorted({g for p in q for g in re.findall(rb"(?<![0-9A-Fa-f])[0-9A-F]{32}(?![0-9A-Fa-f])", p[1])}); AG = np.array([list(g) for g in allg], float); tot = collections.Counter(); print("numbers of boxes in all public indexes", len(allg), "in the template family", len(gu))
if __name__ == "__main__":
    for n, s in enumerate(st):
        o = strand(s); S = strings(o)
        for a, h in S:
            if len(h) == 32:
                e = mis(h, AG); k = np.argsort(e)[:2]; tot["strings of 32"] += 1
                if e[k[0]] < 4 and e[k[1]] > 1.4 * e[k[0]]: tot["public number"] += 1; tot["of the template family"] += allg[k[0]] in gu; print("  strand %d place %d: number of a box, error %.1f, next %.1f, template family: %s, in %d public indexes" % (n, a, e[k[0]], e[k[1]], allg[k[0]] in gu, sum(allg[k[0]] in p[1] for p in q)))
        if n in (0, 1, 2, 3, 8, 14, 19, 25, 26, 28, 32, 52, 60, 62, 64, 66):
            R = sorted(((*score(S, ix), i) for i, ix in enumerate(IX)), reverse=True); f = [r for r in R if r[2] in hold][0]; r = [r for r in R if r[2] not in hold][0]
            print("strand %2d, %2d strings: template family %d on one distance (index %d, version %d) | best of the other %d: %d | first five %s" % (n, len(S), f[0], f[2], q[f[2]][0], len(q) - len(hold), r[0], [(x[0], x[2], q[x[2]][0]) for x in R[:5]]), flush=True)
    print(dict(tot))
