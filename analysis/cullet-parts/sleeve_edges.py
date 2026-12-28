"""Which orders of the ten-face box's edges give the sleeve's first round of 12 sides? python -B sleeve_edges.py"""
import itertools, random
R = [9, 2, 11, 6, 7, 3, 0, 5, 8, 4, 10, 1]            # columns of the first 12 sides in the order written; wall k covers columns 2k-1 and 2k
wall = lambda c: ((c + 1) // 2) % 6
def pats():
    for P in itertools.combinations(range(13), 6):
        rest = [i for i in range(13) if i not in P]
        for d in rest:
            pos = []; x = 0
            for i in range(13):
                if i in P: pos.append(x); x += 2
                else: x += 2 if i == d else 1
            yield P, d, pos
ALL = []
for P, d, pos in pats():
    idx = [(p + h, k, h) for k, p in enumerate(pos) for h in (0, 1)]
    two = len({5 * i % 17 for i, _, _ in idx}) < 12       # two edges want one place: chained, in one of two orders; both are tried
    for tie in (1, -1)[:1 + two]: ALL.append((P, d, pos, [(k, h) for _, _, k, h in sorted((5 * i % 17, tie * i, k, h) for i, k, h in idx)], two))
def fits(R):
    out = []
    for P, d, pos, o, two in ALL:
        for s in range(12):
            a = {}
            if all(a.setdefault(k, {}).setdefault(h, c) == c for (k, h), c in zip(o, R[s:] + R[:s])) and all(wall(x[0]) == wall(x[1]) for x in a.values()): out.append((P, d, [(wall(a[k][0]), "+" if (a[k][0] - a[k][1]) % 12 == 11 else "-") for k in range(6)]))
    return out
if __name__ == "__main__":
    F = fits(R); print("patterns", len(ALL), "(those with two edges on one place counted twice:", sum(x[4] for x in ALL), ")"); print("fits", len(F), "different orders of walls", len({str(f[2]) for f in F}))
    print('direction of the edges of walls 0 to 5 in the fits:', sorted({''.join(dict(f[2])[k] for k in range(6)) for f in F}))
    random.seed(1); n = 0
    for _ in range(1000): r = R[:]; random.shuffle(r); n += bool(fits(r))
    print("random rounds that fit some order:", n, "of 1000")
