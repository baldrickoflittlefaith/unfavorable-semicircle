"""Do the letters follow the recipe of .NET's Random, draw n = draw n-55 minus draw n-34, one draw a clip? No seed is used. Rules: CHECKS.txt.
  python3 -B analysis/nil-letters/generator.py PROJECT > generator.txt"""
import csv, re, sys, numpy as np, itertools
P = sys.argv[1] + "/"; AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; DG = "0123456789"; ORD = {"0-9 A-Z": DG + AZ, "A-Z 0-9": AZ + DG}
raw = "".join(open(P + "transcripts/nil.txt").read().split()); s = list(raw); fill = {}
for i, c in zip(range(5259, 5264), "D95X9"): s[i] = c; fill[i] = c
for r in csv.DictReader(open(P + "analysis/mnat-repo/first/april-10-cells.tsv"), delimiter="\t"):
    i = int(r["cell_in_NIL"])
    if s[i] == "-": s[i] = r["character"]; fill[i] = r["character"]
W = "".join(s); code = lambda t, o: np.array([ORD[o].find(c) for c in t])
def sums(v, a=55, b=34, k=36):                             # for every n: 1 obeys, 0 not, -1 a blank in the sum
    r = np.full(len(v), -1); n = np.arange(a, len(v)); ok = (v[n] >= 0) & (v[n - a] >= 0) & (v[n - b] >= 0); e = (v[n - a] - v[n - b] - v[n]) % k; r[n] = np.where(ok, (e <= 1).astype(int), -1); return r
share = lambda r: f"{(r == 1).sum()} of {(r >= 0).sum()} ({(r == 1).sum() / max(1, (r >= 0).sum()):.4f})"
print("NIL, numbers 0 to 15330:", {o: share(sums(code(W[:15331], o))) for o in ORD}); o = max(ORD, key=lambda o: (sums(code(W[:15331], o)) == 1).mean())
v = code(W, o); r = sums(v); print("order chosen:", o); print("numbers 15331 to 30662, judged:", share(r[15331:]), "; even letters", f"{2 / 36:.4f}"); print("whole of NIL:", share(r), "; first 949:", share(r[:949]))
for a, b in ((54, 34), (56, 34), (55, 33), (55, 35), (55, 21), (55, 24)): print(f"   control, distances {a} and {b}:", share(sums(v, a, b)))
g = np.flatnonzero(v >= 0); w = v.copy(); w[g] = np.random.default_rng(0).permutation(v[g]); print("   control, letters in random order:", share(sums(w))); print("   control, letters backwards:", share(sums(v[::-1])))
n = np.flatnonzero(r == 1); e = (v[n - 55] - v[n - 34] - v[n]) % 36; print("which of the two values: the lower one in", int((e == 1).sum()), "of", len(e), f"({(e == 1).mean():.4f}; a generator gives 0.5)")
bad = np.flatnonzero(r == 0); print("sums that fail:", len(bad), bad[:60].tolist())
def judge(i):
    q = []
    for c in range(36):
        x = v.copy(); x[i] = c; y = sums(x); z = [y[j] for j in (i, i + 34, i + 55) if j < len(x) and y[j] >= 0]; q.append((sum(z), len(z)))
    return q
def told(i): q = judge(i); m = q[0][1]; return m, "".join(ORD[o][c] for c in range(36) if q[c][0] == m)
q = judge(1); print("NIL 1: sums it enters", q[0][1], "; obeyed with 5:", q[ORD[o].index("5")][0], "with F:", q[ORD[o].index("F")][0])
print("   signs the rule allows for NIL 1:", told(1)[1]); held = {int(q["number"]): q["transcript"] for q in csv.DictReader(open(P + "transcripts/twitter/nil.csv", encoding="utf-8"))}; both = [(int(q["cell_in_NIL"]), held[int(q["cell_in_NIL"])], q["character"]) for q in csv.DictReader(open(P + "analysis/mnat-repo/first/april-10-cells.tsv"), delimiter="\t") if int(q["cell_in_NIL"]) in held]
print("numbers held both as a NIL clip and as a clip of 10 April:", len(both), "; different:", [q for q in both if q[1] != q[2]])
print("signs filled in, with the signs the rule allows:", [(i, c, *told(i)) for i, c in sorted(fill.items())])
if len(bad): print("numbers near failing sums that one other sign would mend:", [(int(i), W[i], told(i)) for i in sorted({int(b - d) for b in bad for d in (0, 34, 55)}) if v[i] >= 0 and told(i)[1] and W[i] not in told(i)[1] and told(i)[0] > 1][:40])
bl = np.flatnonzero(v < 0); c = [len(told(i)[1]) for i in bl]; print("blanks:", len(bl), "; signs still possible for each:", dict(zip(*map(lambda a: a.tolist(), np.unique(c, return_counts=True)))))
print("\nEXTRAS"); X = {"POINT": "".join(open(P + "transcripts/point.txt").read().split())}
for k in ("el", "ria", "lee"):
    R = {int(q["number"]): q["transcript"] for q in csv.DictReader(open(P + f"transcripts/twitter/{k}.csv", encoding="utf-8"))}; X[k.upper()] = "".join(R.get(i, "-") if len(R.get(i, "-")) == 1 else "-" for i in range(max(R) + 1))
for k, t in X.items():
    y = sums(code(t, o)); f = np.flatnonzero(y == 0)
    if len(f): print("   ", k, "by hundreds of numbers, obeying/sums:", " ".join(f"{i}:{(q == 1).sum()}/{(q >= 0).sum()}" for i in range(0, len(y), 100) if ((q := y[i:i + 100]) >= 0).any()))
    print(f"   {k}: {share(y)}; failing at {f[:30].tolist()}")
T = {q["youtube_id"]: q for q in csv.DictReader(open(P + "transcripts/retranscribed.csv", encoding="utf-8"))}; al = DG + AZ + "*"; one = lambda t: "*" if t.startswith("ABC") else t if len(t) == 1 and t in al else "-"; S = {}
for m in csv.reader(l for l in open(P + "transcripts/original-unnamed-series.csv", encoding="utf-8") if not l.startswith("#")):
    if len(m) >= 8: S.setdefault("season " + m[1], []).append(one(T[re.sub(r"(\.f\d+)?\.\w+$", "", m[7])[-11:]]["transcript"]))
b = ["-"] * 29274
for q in T.values():
    m = re.search(r"BRILL\s*(\d+)$", q["title"])
    if m: b[int(m[1])] = one(q["transcript"])
S["BRILL"] = b
for k, t in S.items():
    v2 = np.array([al.find(c) for c in t]); m = len(set(v2.tolist()) - {-1}); n = np.arange(55, len(v2))
    if len(n) < 1 or m < 2: continue
    n = n[(v2[n] >= 0) & (v2[n - 55] >= 0) & (v2[n - 34] >= 0)]; c = np.bincount((v2[n - 55] * 37 + v2[n - 34]) * 37 + v2[n], minlength=37 ** 3).reshape(-1, 37); z = c.sum(1); a, d = int((c * (c - 1) // 2).sum()), int((z * (z - 1) // 2).sum())
    if d > 100: print(f"   {k}, {m} signs, order free: {a} equal of {d} ({a / d:.4f}); even letters {1 / m:.4f}")
