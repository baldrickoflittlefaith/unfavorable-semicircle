"""python bars.py [N] : check 5, bar codes. One mark = one module; H has single marks in both colours, so a module cannot be wider."""
import sys, numpy as np; sys.path.insert(0, "analysis/harvest-marks")
from common import *
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
C128 = "212222 222122 222221 121223 121322 131222 122213 122312 132212 221213 221312 231212 112232 122132 122231 113222 123122 123221 223211 221132 221231 213212 223112 312131 311222 321122 321221 312212 322112 322211 212123 212321 232121 111323 131123 131321 112313 132113 132311 211313 231113 231311 112133 112331 132131 113123 113321 133121 313121 211331 231131 213113 213311 213131 311123 311321 331121 312113 312311 332111 314111 221411 431111 111224 111422 121124 121421 141122 141221 112214 112412 122114 122411 142112 142211 241211 221114 413111 241112 134111 111242 121142 121241 114212 124112 124211 411212 421112 421211 212141 214121 412121 111143 111341 131141 114113 114311 411113 411311 113141 114131 311141 411131 211412 211214 211232".split()
assert len(set(C128)) == 106 and all(sum(map(int, c)) == 11 and sum(map(int, c[::2])) % 2 == 0 for c in C128)
C39 = "000110100 100100001 001100001 101100000 000110001 100110000 001110000 000100101 100100100 001100100 100001001 001001001 101001000 000011001 100011000 001011000 000001101 100001100 001001100 000011100 100000011 001000011 101000010 000010011 100010010 001010010 000000111 100000110 001000110 000010110 110000001 011000001 111000000 010010001 110010000 011010000 010000101 110000100 011000100 010010100 010101000 010100010 010001010 000101010".split()
assert len(set(C39)) == 44 and all(c.count("1") == 3 for c in C39)
Lc = "0001101 0011001 0010011 0111101 0100011 0110001 0101111 0111011 0110111 0001011".split(); Rc = ["".join("10"[int(x)] for x in c) for c in Lc]; Gc = [c[::-1] for c in Rc]; FIRST = "LLLLLL LLGLGG LLGGLG LLGGGL LGLLGG LGGLLG LGGGLL LGLGLG LGLGGL LGGLGL".split()
def chains(q, on, sign, size, gap=0):
    """longest chain of valid signs beginning at a run of the 'on' colour; q run lengths; the last run of a sign must fit exactly. Gives length in marks and the signs."""
    n = len(q); best = (0, 0, []); at = np.r_[0, np.cumsum(q)]; done = set()
    for i in range(0 if on else 1, n - size + 1, 2):
        if i in done: continue
        j = i; o = []
        while j + size <= n:
            v = sign("".join(map(str, q[j:j + size]))) if max(q[j:j + size]) < 10 else None
            if v is None: break
            done.add(j); o.append(v); j += size
            if gap and j < n and q[j] == 1: j += gap
            elif gap: break
        if o: best = max(best, (int(at[min(j, n)] - at[i]), len(o), o))
    return best
D128 = {c: i for i, c in enumerate(C128)}
def s39(w): D = {"".join(str(w) if x == "1" else "1" for x in c): i for i, c in enumerate(C39)}; return lambda s: D.get(s)
def sitf(w): return lambda s: s if set(s) <= {"1", str(w)} and s[::2].count(str(w)) == 2 and s[1::2].count(str(w)) == 2 else None
def ean(s):
    """longest chain of 7-mark digits of one set; whole EAN-13 with guards and check digit"""
    b = 0; full = 0; V = [{c for c in Lc + Gc}, set(Rc)]
    for S in V:
        ok = [s[i:i + 7] in S for i in range(len(s) - 6)]
        k = [0] * (len(ok) + 7)
        for i in range(len(ok) - 1, -1, -1): k[i] = k[i + 7] + 1 if ok[i] else 0
        b = max(b, 7 * max(k))
    for i in range(len(s) - 94):
        t = s[i:i + 95]
        if t[:3] == "101" and t[45:50] == "01010" and t[92:] == "101":
            l = [t[3 + 7 * j:10 + 7 * j] for j in range(6)]; r = [t[50 + 7 * j:57 + 7 * j] for j in range(6)]
            if all(x in Rc for x in r) and all(x in Lc + Gc for x in l):
                p = "".join("L" if x in Lc else "G" for x in l)
                if p in FIRST: d = [FIRST.index(p)] + [(Lc if x in Lc else Gc).index(x) for x in l] + [Rc.index(x) for x in r]; full += sum(v * (3 if j % 2 else 1) for j, v in enumerate(d)) % 10 == 0
    return b, full
def check128(o): return any(o[a] in (103, 104, 105) and any((o[a] + sum((k + 1) * v for k, v in enumerate(o[a + 1:e]))) % 103 == o[e] for e in range(a + 2, len(o))) for a in range(len(o)))
def all4(b):
    r = dict.fromkeys(("Code 128", "Code 39, wide = 2", "Code 39, wide = 3", "Interleaved 2 of 5, wide = 2", "Interleaved 2 of 5, wide = 3", "EAN-13 digits"), 0); full = 0
    for x in (b, b[::-1]):
        for c in (0, 1):
            y = x ^ c; q = runs(y); on = y[0] == 1; k = chains(q, on, D128.get, 6); r["Code 128"] = max(r["Code 128"], k[0]); full += check128(k[2])
            for w in (2, 3):
                r[f"Code 39, wide = {w}"] = max(r[f"Code 39, wide = {w}"], chains(q, on, s39(w), 9, 1)[0]); r[f"Interleaved 2 of 5, wide = {w}"] = max(r[f"Interleaved 2 of 5, wide = {w}"], chains(q, on, sitf(w), 10)[0])
            e, f = ean("".join(map(str, y))); r["EAN-13 digits"] = max(r["EAN-13 digits"], e); full += f
    return r, full
rng = np.random.default_rng(6); h, f = all4(H); S = [all4(shufB(H, rng)) for _ in range(N)]
print("longest chain of valid signs, in marks (100 needed): H | shuffles B: middle, highest, as long as H"); [print("  %-29s %3d | %3d %3d %4d" % (k, h[k], np.median(v := [s[0][k] for s in S]), max(v), sum(x >= h[k] for x in v))) for k in h]
print("complete codes with a right check digit: H", f, "| shuffles, sum", sum(s[1] for s in S))
def plant(kind):
    x = shufB(H, rng); 
    if kind == "Code 128": d = rng.integers(0, 95, 12).tolist(); o = [104] + d; o.append((104 + sum((i + 1) * v for i, v in enumerate(d))) % 103); s = "".join(C128[v] for v in o) + "2331112"; b = np.repeat((np.arange(len(s)) + 1) % 2, [int(c) for c in s])
    else:
        d = rng.integers(0, 10, 12).tolist(); d.append(-sum(v * (3 if j % 2 else 1) for j, v in enumerate(d)) % 10); p = FIRST[d[0]]; b = np.array([int(c) for c in "101" + "".join((Lc if p[j] == "L" else Gc)[d[1 + j]] for j in range(6)) + "01010" + "".join(Rc[v] for v in d[7:]) + "101"])
    p = rng.integers(1, 698 - len(b)); x[p:p + len(b)] = b; x[p - 1] = 0; x[p + len(b)] = 0; return x.astype(np.int8)
for k in ("Code 128", "EAN-13"): print("planted", k + ": complete code found in", sum(all4(plant(k))[1] > 0 for _ in range(20)), "of 20")
