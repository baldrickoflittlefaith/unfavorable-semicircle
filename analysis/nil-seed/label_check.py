"""label_check.py : for DEPTH, CAB and MUL, does each number of .NET's Random always go with one and the same recording? Own generator, no order of the recordings given."""
import csv, collections
M = 2147483647; w = lambda x: (x + 2**31) % 2**32 - 2**31
def draws(seed, n, N):
    a = [0] * 56; mj = w(161803398 - abs(seed)); a[55] = mj; mk = 1
    for i in range(1, 55):
        j = 21 * i % 55; a[j] = mk; mk = w(mj - mk); mk = w(mk + M) if mk < 0 else mk; mj = a[j]
    for _ in range(4):
        for i in range(1, 56): a[i] = w(a[i] - a[1 + (i + 30) % 55]); a[i] = w(a[i] + M) if a[i] < 0 else a[i]
    p, q, o = 0, 21, []
    for _ in range(n):
        p = p % 55 + 1; q = q % 55 + 1; r = w(a[p] - a[q]); r -= r == M; r = w(r + M) if r < 0 else r; a[p] = r; o.append(int(r * (1.0 / M) * N))
    return o
print("Random(0):", [draws(0, 1, M)[0]], "published 1559595546")
import sys
def test(name, seed, N, got):
    for sh in (0, 1):
        d = draws(seed, max(got) + 2, N); c = collections.defaultdict(collections.Counter); [c[d[i + sh]].update([s]) for i, s in got.items()]
        print(name, "start", seed, "| moved by" if sh else "| as is", sh, "| clips", len(got), "| recordings", len(set(got.values())), "| numbers used", len(c), "| clips in step with their number's commonest recording", sum(x.most_common(1)[0][1] for x in c.values()))
import numpy as np
lab = np.load(sys.argv[1])["label"]; num = [int(r["depth_number"]) for r in csv.DictReader(open("analysis/depth/clips.tsv"), delimiter="	") if r["file"] == "long"]; test("DEPTH", 27353390, 101, {n: int(x) for n, x in zip(num, lab)})
for k, s in (("cab", 223081250), ("mul", 306479546)): test(k.upper(), s, 19, {int(r["number"]): r["sound"] for r in csv.DictReader(open(f"transcripts/twitter/{k}-values.csv")) if r["sound"]})
A = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"          # the five letter series: every held character against its number
for k, s, N in (("NIL", 205360484, 36), ("POINT", 74861000, 36), ("LEE", 260636531, 36), ("EL", 292334500, 37), ("RIA", 194592234, 37)):
    t = open(f"analysis/nil-seed/{k}.txt").read().strip(); al = A if N == 36 else A[:26] + "?" + A[26:]; d = draws(s, len(t), N); g = [(c, al[x]) for c, x in zip(t, d) if c != "-"]; print(k, "start", s, "| characters given", sum(a == b for a, b in g), "of", len(g), "| whole tick of 15.625 ms", int(-(-s // 15.625) * 15.625) == s)
