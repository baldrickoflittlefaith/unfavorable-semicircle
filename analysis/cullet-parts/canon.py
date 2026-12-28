"""A set of faces with first corners and directions, without the order of the list: one name for all lists that differ only in order. (canon) As flat: first corners ignored too."""
def canon(F, starts=True):
    E = {}
    for i, f in enumerate(F):
        for k in range(len(f)): E.setdefault((f[k], f[(k + 1) % len(f)]), []).append((i, k)); 
    V = {}
    for i, f in enumerate(F):
        for k, a in enumerate(f): V.setdefault(a, []).append((i, k))
    best = None
    for s in range(len(F)):
        for s0 in ((0,) if starts else range(len(F[s]))):
            nm = {}; code = []; done = {s}; q = [(s, s0)]; j = 0
            while j < len(q):
                i, k0 = q[j]; j += 1; f = F[i]; n = len(f); code.append((n, -k0 % n if starts else 0) + tuple(nm.setdefault(f[(k0 + t) % n], len(nm)) for t in range(n)))
                for t in range(n):
                    a, b = f[(k0 + t) % n], f[(k0 + t + 1) % n]
                    for key in ((b, a), (a, b)):
                        for (i2, k2) in E.get(key, ()):
                            if i2 not in done: done.add(i2); q.append((i2, k2))
            if len(done) < len(F): return ("loose", tuple(sorted(canon(part_of(F, d), starts) for d in pieces(F))))
            c = tuple(code)
            if best is None or c < best: best = c
    return best
def pieces(F):
    p = {}
    def f(a):
        while p[a] != a: a = p[a]
        return a
    ed = {}
    for i, x in enumerate(F): p[i] = i
    for i, x in enumerate(F):
        for k in range(len(x)):
            e = frozenset((x[k], x[(k + 1) % len(x)]))
            if e in ed: p[f(i)] = f(ed[e])
            else: ed[e] = i
    g = {}
    for i in p: g.setdefault(f(i), []).append(i)
    return list(g.values())
def part_of(F, d): return [F[i] for i in d]
def flip(F): return [[f[0]] + f[:0:-1] for f in F]
def both(F, starts=True): return min(canon(F, starts), canon(flip(F), starts), key=str)
