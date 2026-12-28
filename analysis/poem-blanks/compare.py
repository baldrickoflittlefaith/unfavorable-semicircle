"""compare.py   Section 3: every mechanism against the real layout and against 1,000 random ones.   nice -n 19 python3 -B compare.py > compare.txt"""
import random, collections
from layout import *
real = real_slots(); rnd = random.Random(1); R0 = 721 - 18 - sum(real); RB = bits(0, R0, 703)
def random_layout():
    size = [e - a for a, e in cuts]; rnd.shuffle(size); s = [0] * (M - 1); a = 0
    for n in size:
        for _ in range(n): a = arrow(a)
        if a < M: s[a - 1] = 1
    return observe(s)
units = []; a = 0
while a < M: units.append(a); a = arrow(a)
at = {a: n for n, a in enumerate(units)}; at[M] = len(units); edge = [0] + [i + 1 for i, v in enumerate(real) if v] + [M]; cuts = [(at[a], at[e]) for a, e in zip(edge, edge[1:])]
print("the layout: %d pieces, %d of more than one character" % (len(cuts), sum(e - a > 1 for a, e in cuts)))
S = [random_layout() for _ in range(1000)]
print("name | V steps unexplained of 609 | R jumps | F places with a choice | bits | V of random layouts: mean, least | fits"); print("R0 | 0 | %d | 703 | %.0f | 0, 0 | fits any layout" % (R0, RB))
def row(name, V, R, F, set_, rand): b = bits(V, R, F, set_); print("%s | %d | %d | %d | %.0f | %.0f, %d | %s" % (name, V, R, F, b, sum(rand) / len(rand), min(rand), "fits" if V <= 18 and V < min(rand) and b < RB else "does not fit"), flush=True)
paths = {}
for name in ["E", "P", "N", "VW", "Vw", "EL", "PL", "L", "S"]:
    t = pieces(name); V, R, F, paths[name] = fit(t); row(name, V, R, F, 1, [fit(t, s)[0] for s in S])
ks = [(fit(pieces("K%d" % k)), k) for k in range(2, 13)]; (V, R, F, _), k = min(ks, key=lambda q: bits(*q[0][:3])); t = pieces("K%d" % k); row("K, best k = %d" % k, V, R, F, 11, [fit(t, s)[0] for s in S])
for name, t in (("A1", pieces("none")), ("A2", pieces("E", False))): V, R, F, _ = fit(t); row(name, V, 0, 0, 1, [fit(t, s)[0] for s in S])
def look(key):
    def f(seen):
        d = collections.defaultdict(collections.Counter); [d[k].update([v]) for k, v in zip(key, seen)]; return len(seen) - sum(max(c.values()) for c in d.values())
    return f
for name, key in (("A3", [T[i:j] for i, j in zip(IDX, IDX[1:])]), ("A4", [(T[j], j - i) for i, j in zip(IDX, IDX[1:])])): f = look(key); row(name, f(SEEN), 0, 0, 2 ** len(set(T)), [f(s) for s in S])
fixed = [observe([int(i % k == o) for i in range(M - 1)]) for k in range(2, 31) for o in range(k)]; f = lambda seen: min(sum(x != y for x, y in zip(seen, q)) for q in fixed); row("A5", f(SEEN), 0, 0, len(fixed), [f(s) for s in S[:200]])
after = [(e - a, BL[STEP[e - 1]], REM[STEP[e - 1]], PL[STEP[e - 1] + 1] - PL[STEP[e - 1]]) for a, e, j, _ in paths["E"] if j and e < M]
print("\nT: blocks after a run of n characters:", len(after), "| of exactly 235 blanks each:", sum(d == 235 * b + r and b > 0 for n, b, r, d in after), "| shortened by the length of the run, as padding asks:", sum((d - r) % 235 != 0 for n, b, r, d in after))
def show(k): i, j = IDX[k], IDX[k + 1]; return "line %d %s|%s (%d places, %d blocks)" % (T[:i].count("\n") + 1, vis(T[max(0, i - 9):i + 1]), vis(T[i + 1:j + 4]), REM[k], BL[k])
bad = {n: broken(p)[1] for n, p in paths.items()}
print("\nsteps against E:"); [print("  ", show(k)) for k in bad["E"]]
for n in ("P", "N", "VW", "Vw"): print("against %s, not against E:" % n); [print("  ", show(k)) for k in bad[n] if k not in bad["E"]]; print("  against E, not against %s:" % n, [show(k) for k in bad["E"] if k not in bad[n]])
print("\nsteps with more blocks than places:"); [print("  ", show(k)) for k in range(609) if BL[k] > REM[k]]
print("\nthe jumps of E:", " ".join(vis(T[a:e]) for a, e, j, _ in paths["E"] if j)); print("jumps that take a comma or full stop with the letters before it:", [vis(T[a:e]) for a, e, j, _ in paths["E"] if j and T[a].isalpha() and any(c in ",." for c in T[a:e])])
