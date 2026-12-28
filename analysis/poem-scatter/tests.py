"""tests.py   Sections 2 to 6 of CHECKS.txt, on table.tsv.   OMP_NUM_THREADS=1 nice python3 -B analysis/poem-scatter/tests.py > analysis/poem-scatter/tests.txt   (numpy; run from the project folder)"""
import numpy as np, collections, random
rng = np.random.default_rng(20161); W = 236; NS = 1000; PV = []
def p(name, got, null, high=True):
    null = np.asarray(null, float); q = (1 + np.sum(null >= got if high else null <= got)) / (1 + len(null)); PV.append((name, q)); print("  %-66s %10.3f | shuffles: middle %.3f, 95%% %.3f, most extreme %.3f | p %.4f" % (name, got, np.median(null), np.quantile(null, .95 if high else .05), null.max() if high else null.min(), q)); return q
T = [l.rstrip("\n").split("\t") for l in open("analysis/poem-scatter/table.tsv", encoding="utf-8")][1:]
S = [(int(r[0]) + 3, r[3]) for r in T if r[7] == "" and r[6] not in ("faint", "edge")]; F = [(int(r[0]) + 3, r[3]) for r in T if r[6] == "faint"]; Q = [(int(r[0]) + 3, r[3]) for r in sorted((r for r in T if r[7] != ""), key=lambda r: int(r[7]))]
place = np.array([c for c, _ in S]); mark = [m for _, m in S]; row, col = place // W, place % W; TOTAL = 121042; kinds = sorted(set(mark)); code = np.array([kinds.index(m) for m in mark]); isl = np.array([m.isascii() and len(m) == 1 and m.islower() for m in mark])
print("scattered %d (one byte %d, symbols %d), faint ones besides %d; different one-byte characters %d, different symbols %d" % (len(S), sum(len(m) == 1 for m in mark), sum(m.startswith("sym") for m in mark), len(F), len({m for m in mark if len(m) == 1}), len({m for m in mark if m.startswith("sym")})))
free = np.setdiff1d(np.arange(3, TOTAL), [c for c, _ in Q]); fresh = lambda: np.sort(rng.choice(free, len(place), replace=False))
print("\n2 WHERE")
rc = lambda x: np.bincount(x // W, minlength=513); chi = lambda o, e: float(((o - e) ** 2 / e).sum()); null = [fresh() for _ in range(NS)]
r8 = lambda x: np.histogram(x // W, 8, (0, 513))[0]; c8 = lambda x: np.histogram(x % W, 8, (0, W))[0]
print("  number per row: %s (rows with 0, 1, 2 ... marks); variance / mean %.3f" % (np.bincount(rc(place)).tolist(), rc(place).var() / rc(place).mean())); print("  in 8 bands of rows %s, of columns %s" % (r8(place).tolist(), c8(place).tolist()))
p("spread of the number per row, too uneven", rc(place).var() / rc(place).mean(), [rc(x).var() / rc(x).mean() for x in null]); p("spread of the number per row, too even", rc(place).var() / rc(place).mean(), [rc(x).var() / rc(x).mean() for x in null], False)
e = len(place) / 8; p("8 bands of rows, chi-square", chi(r8(place), e), [chi(r8(x), e) for x in null]); p("8 bands of columns, chi-square", chi(c8(place), e), [chi(c8(x), e) for x in null])
pr = {}; [pr.setdefault(c // W, []).append(c % W) for c, _ in Q]
near = np.zeros((513, W), bool)
for r, cs in pr.items():
    for c in cs: near[max(0, r - 5):r + 6, max(0, c - 5):c + 6] = True
near = near.ravel(); print("  share of page places within 5 of the path: %.4f" % near[free].mean()); p("marks within 5 places of the path", near[place].sum(), [near[x].sum() for x in null]); p("marks within 5 places of the path, too few", near[place].sum(), [near[x].sum() for x in null], False)
g = np.diff(place); p("mean square distance to the next mark in order", (g ** 2).mean() / 1e4, [(np.diff(x) ** 2).mean() / 1e4 for x in null])
print("\n3 RANDOM?"); AZ = "abcdefghijklmnopqrstuvwxyz"; let = [m for m, z in zip(mark, isl) if z]; o = np.array([let.count(a) for a in AZ]); n = len(let); print("  letters %d: %s" % (n, " ".join("%s%d" % z for z in zip(AZ, o))))
book = open("analysis/widths-and-delock/public/1342-0.txt", encoding="utf-8").read().lower(); eng = np.array([book.count(a) for a in AZ], float); eng /= eng.sum(); poem = "".join(m for _, m in Q if len(m) == 1 and m.isalpha()).lower(); po = np.array([poem.count(a) + .5 for a in AZ], float); po /= po.sum()
for name, f in (("even use", np.full(26, 1 / 26)), ("English", eng), ("the poem", po)): p("a letters against %s, chi-square" % name, chi(o, n * f), [chi(rng.multinomial(n, f), n * f) for _ in range(NS)])
ll = lambda f: float((o * np.log(f)).sum()); print("  log likelihood of the 195 letters: even %.1f, English %.1f, poem %.1f" % (ll(np.full(26, 1 / 26)), ll(eng), ll(po)))
one = collections.Counter(m for m in mark if len(m) == 1); v = np.array([one.get(chr(k), 0) for k in list(range(39, 65)) + list(range(93, 124))]); p("b one-byte characters 39-64 and 93-123, even use", chi(v, v.mean()), [chi(rng.multinomial(v.sum(), np.full(len(v), 1 / len(v))), v.mean()) for _ in range(NS)]); print("    counts", {chr(k): one.get(chr(k), 0) for k in range(33, 127)}, "| faint:", collections.Counter(m for _, m in F))
sy = collections.Counter(m for m in mark if m.startswith("sym")); print("    symbols, number of times each: ", sorted(sy.values(), reverse=True))
occ = lambda x: set(x.tolist())
def touch(x):
    s = occ(x); return [sum(int(c) + d in s and not (d in (1, 237) and c % W == W - 1) and not (d == 235 and c % W == 0) for c in x) for d in (1, W, W + 1, W - 1)]
got = touch(place); nul = np.array([touch(x) for x in null]); [p("c touching pairs " + a, got[k], nul[:, k]) for k, a in enumerate(("right", "below", "diagonal \\", "diagonal /"))]
at = {int(c): k for k, c in enumerate(place)}; pairs = np.array([(k, at[int(c) + d]) for k, c in enumerate(place) for d in (1, W, W + 1, W - 1) if int(c) + d in at]); shuf = [rng.permutation(len(code)) for _ in range(NS)]; p("c touching pairs with the same character", (code[pairs[:, 0]] == code[pairs[:, 1]]).sum(), [(code[z][pairs[:, 0]] == code[z][pairs[:, 1]]).sum() for z in shuf])
def runs(x):
    s = occ(x); best = 0
    for c in x:
        for d in (1, W, W + 1, W - 1):
            k = 1
            while int(c) + d * k in s: k += 1
            best = max(best, k)
    return best
p("d longest straight run of touching marks", runs(place), [runs(x) for x in null[:300]])
def rep(z):
    for L in range(2, 9):
        s = [tuple(z[i:i + L]) for i in range(len(z) - L + 1)]
        if len(set(s)) == len(s): return L - 1
    return 9
def nrep(z): s = [tuple(z[i:i + 2]) for i in range(len(z) - 1)]; return len(s) - len(set(s))
p("e longest repeated string in row order", rep(code.tolist()), [rep(code[z].tolist()) for z in shuf]); p("e pairs that occur again in row order", nrep(code.tolist()), [nrep(code[z].tolist()) for z in shuf]); p("e equal characters next to each other in row order", (code[1:] == code[:-1]).sum(), [(code[z][1:] == code[z][:-1]).sum() for z in shuf])
WORDS = {w for w in open("analysis/ramps/data/english-words.txt").read().lower().split() if len(w) >= 3 and w.isalpha() and w.isascii()}; PRE = {w[:k] for w in WORDS for k in range(1, len(w) + 1)}
def words(chars, skip):
    """total letters in the longest word that starts at each letter, by the poem's rule; and the number of paths of three letters"""
    total = 0; found = []; paths = 0; filled = set(chars)
    def nxt(c, d):
        for k in range(1, skip + 2):
            if c + d * k in filled: return c + d * k if chars[c + d * k].isalpha() else None
        return None
    for c in chars:
        if not chars[c].isalpha(): continue
        stack = [(c, chars[c].lower(), False)]; best = ""
        while stack:
            h, s, r = stack.pop(); paths += len(s) == 3
            if s in WORDS and len(s) > len(best): best = s
            if len(s) >= 3 and s not in PRE: continue
            for d in ((1,) if r else (1, W)):
                q = nxt(h, d)
                if q is not None: stack.append((q, s + chars[q].lower(), d == 1))
        if best: found.append(best); total += len(best)
    return total, found, paths
pc = {c: m if len(m) == 1 else "#" for c, m in Q}
for skip in (0, 2):
    m0 = [m if len(m) == 1 else "#" for m in mark]; t, f, n3 = words(dict(zip(place.tolist(), m0)), skip); p("f letters in words, up to %d empty places skipped" % skip, t, [words(dict(zip(place.tolist(), [m0[k] for k in z])), skip)[0] for z in shuf]); print("     paths of three letters: %d; words found: %d (not named unless significant); control, the poem itself: %d letters in %d words" % (n3, len(f), *(lambda a: (a[0], len(a[1])))(words(pc, 0))))
print("\n4 RELATION TO THE POEM")
pm = collections.defaultdict(list); [pm[m].append(c) for c, m in Q if len(m) == 1]
def shift(ms): return max(collections.Counter(int(c) - q for c, m in zip(place, ms) if m in pm for q in pm[m]).values())
t = shift(mark); p("a most scattered characters equal to the poem at one shift", t, [shift([mark[k] for k in z]) for z in shuf[:200]])
li = [k for k in range(len(mark)) if isl[k]]; ctl = list(mark); d = 1417; ps = {c: m for c, m in Q}; pos2 = np.array([c + d for c, m in Q if len(m) == 1 and m.isalpha()][:195]); keep = place; place = pos2; print("     control, 195 poem letters copied at one shift: %d at one shift" % shift([ps[int(c) - d] for c in pos2])); place = keep
rk = lambda a: np.argsort(np.argsort(a, kind="stable"), kind="stable").astype(float); cv = np.array([ord(m[0]) if len(m) == 1 else 1000 for m in mark]); L = cv[isl]; colorder = np.lexsort((row[isl], col[isl])); perm = [rng.permutation(len(L)) for _ in range(NS)]
for name, z in (("row", np.arange(len(L))), ("column", colorder)):
    y = L[z]; sp = lambda a: abs(np.corrcoef(rk(a), np.arange(len(a)))[0, 1]); p("c letters rise or fall along the %s order, |rank correlation|" % name, sp(y), [sp(y[k]) for k in perm]); p("c next letter of the alphabet follows, %s order" % name, (np.diff(y) == 1).sum(), [(np.diff(y[k]) == 1).sum() for k in perm])
    st = "".join(map(chr, y)); tg = [a for b in ("bureaucracybelated", "atacostand") for a in (b, b[::-1])]; longest = lambda s: max(k for b in tg for k in range(1, len(b) + 1) if any(b[i:i + k] in s for i in range(len(b) - k + 1))); p("d longest piece of HOLDOUT's extra words, %s order" % name, longest(st), [longest("".join(st[k] for k in z)) for z in perm])
rows15 = [c // W for c, _ in Q]; ends = [k for k, (c, m) in enumerate(Q) if m == "<LF>"]; lo, hi = Q[ends[13] + 1][0] // W - 25, Q[ends[15]][0] // W + 25; box = [m for c, m, z in zip(place, mark, isl) if z and lo <= c // W <= hi]; need = collections.Counter("bureaucracybelatedatacostand"); print("     rows %d to %d around lines 15 and 16 hold the scattered letters %s; of the 28 letters needed %d are there" % (lo + 1, hi + 1, "".join(box), sum(min(v, box.count(a)) for a, v in need.items())))
al = [m for m, z in zip(mark, isl) if z]; have = lambda x: sum(min(v, x.count(a)) for a, v in need.items()); p("d letters of the extra words present in those rows", have(box), [have(list(np.array(al)[z][:len(box)])) for z in perm])
print("\n5 HOW MADE"); home = np.isin(L, [ord(a) for a in "asdfghjkl"]).sum(); p("home-row letters", home, rng.binomial(len(L), 9 / 26, NS)); K = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]; xy = {a: (j + .5 * i, i) for i, k in enumerate(K) for j, a in enumerate(k)}; s = [chr(k) for k in L]; close = lambda s: sum((xy[a][0] - xy[b][0]) ** 2 + (xy[a][1] - xy[b][1]) ** 2 < 1.6 for a, b in zip(s, s[1:])); p("same or touching keys follow each other", close(s), [close([s[k] for k in z]) for z in perm])
expect = len(S) / len(free) * 570; spaces = sum((b - a) % 235 - 1 for (a, _), (b, _) in zip(Q, Q[1:])) + 3; print("     replaced poem letters 4, expected at the page's rate %.1f; replaced spaces between words 3 or 4 of %d, expected %.1f" % (expect, spaces, spaces * len(S) / len(free)))
print("\n6 FIXED READINGS"); ck = lambda t: "".join(a for a in t if a in AZ); B = np.full((26, 26), .5); bt = ck(book); ix = np.frombuffer(bt.encode(), np.uint8) - 97; np.add.at(B, (ix[:-1], ix[1:]), 1); LP = np.log(B / B.sum(1, keepdims=True)) - np.log(B.sum(0) / B.sum())
print("     (score: mean log of how much likelier the pair is than its two letters by chance)")
lr, lc = row[isl], col[isl]; m = len(L); H = 513
def spiral(cw):
    k = {}; t, b, l, r = 0, H - 1, 0, W - 1; n = 0
    while t <= b and l <= r:
        ring = [(t, c) for c in range(l, r + 1)] + [(q, r) for q in range(t + 1, b + 1)] + ([(b, c) for c in range(r - 1, l - 1, -1)] if b > t else []) + ([(q, l) for q in range(b - 1, t, -1)] if r > l else [])
        if not cw: ring = [ring[0]] + ring[:0:-1]
        for z in ring: k[z] = n; n += 1
        t += 1; b -= 1; l += 1; r -= 1
    return np.argsort([k[z] for z in zip(lr.tolist(), lc.tolist())])
orders = {"rows": np.arange(m), "columns": colorder, "diagonal \\": np.lexsort((lr, lc - lr)), "diagonal /": np.lexsort((lr, lc + lr)), "spiral clockwise": spiral(True), "spiral anticlockwise": spiral(False)}; orders.update({"every %d" % n: np.concatenate([np.arange(a, m, n) for a in range(n)]) for n in range(2, 41)})
O = np.array(list(orders.values())); names = list(orders); sc = lambda y: np.concatenate([LP[y[O][:, :-1], y[O][:, 1:]].mean(1), LP[y[O][:, 1:], y[O][:, :-1]].mean(1)]); y = L - 97; a = sc(y); k = int(a.argmax()); nm = [sc(y[z]).max() for z in perm]; p("best of %d readings" % len(a), a.max(), nm); print("     the best is %s, %s" % (names[k % 45], "forwards" if k < 45 else "backwards"))
pl = np.frombuffer(ck(poem)[:m].encode(), np.uint8).astype(int) - 97; c = []
for j in range(45): t = np.empty(m, int); t[O[j]] = pl; c.append(sc(t)[j])
print("     control, 195 letters of the poem laid out in each of the 45 orders: found with at least %.3f" % min(c), "| shuffles reach at most %.3f" % max(nm))
print("\nALL TESTS: %d; significant means p < %.5f (0.05 / number); the smallest a shuffle test can give is 0.00100" % (len(PV), .05 / len(PV))); [print("  %.4f %s%s" % (q, n, "  <-- below the mark" if q < .05 / len(PV) else "")) for n, q in sorted(PV, key=lambda z: z[1])[:10]]
