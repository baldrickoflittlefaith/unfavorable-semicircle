"""Do NIL's spoken letters differ from evenly random ones as a text in a fixed public form would? Marks and rules: CHECKS.txt.
  python3 -B analysis/nil-letters/nil_letters.py PROJECT LM_FOLDER [F] > results.txt      LM_FOLDER holds lm4.npy (xz -dc analysis/hunt/kept/creator/lm4.npy.xz)
  F = take NIL 1 as F"""
import csv, re, sys, os, math, collections as C, numpy as np
from scipy.stats import chi2, binom, poisson, ncx2
P = sys.argv[1] + "/"; AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; DG = "0123456789"; A = DG + AZ; B = AZ + DG
LP = np.load(sys.argv[2] + "/lm4.npy")                     # order A-Z0-9
# ---------- data
s = list("".join(open(P + "transcripts/nil.txt").read().split()))
for i, c in zip(range(5259, 5264), "D95X9"): assert s[i] == "-"; s[i] = c
for r in csv.DictReader(open(P + "analysis/mnat-repo/first/april-10-cells.tsv"), delimiter="\t"):
    i = int(r["cell_in_NIL"])
    if s[i] == "-": s[i] = r["character"]
if "F" in sys.argv[3:]: s[1] = "F"
W = "".join(s); F = W[:949]; N2 = (("FIRST", F), ("WHOLE", W))
O = {}
T = {r["youtube_id"]: r for r in csv.DictReader(open(P + "transcripts/retranscribed.csv", encoding="utf-8"))}; one = lambda t: t if len(t) == 1 and t in A else "-"
for m in csv.reader(l for l in open(P + "transcripts/original-unnamed-series.csv", encoding="utf-8") if not l.startswith("#")):
    if len(m) >= 8: O["season " + m[1]] = O.get("season " + m[1], "") + one(T[re.sub(r"(\.f\d+)?\.\w+$", "", m[7])[-11:]]["transcript"])
b = ["-"] * 29274
for r in T.values():
    m = re.search(r"BRILL\s*(\d+)$", r["title"])
    if m: b[int(m[1])] = one(r["transcript"])
O["BRILL"] = "".join(b); O["POINT"] = "".join(open(P + "transcripts/point.txt").read().split())
for k in ("el", "ria", "lee"):
    R = {int(r["number"]): one(r["transcript"]) for r in csv.DictReader(open(P + f"transcripts/twitter/{k}.csv", encoding="utf-8"))}; O[k.upper()] = "".join(R.get(i, "-") for i in range(max(R) + 1))
for k in ("mul", "cab"):
    R = {int(r["number"]): one(r["letter"].upper()) for r in csv.DictReader(open(P + f"transcripts/twitter/{k}-values.csv", encoding="utf-8"))}; O[k.upper()] = "".join(R.get(i, "-") for i in range(max(R) + 1))
O = {k: v for k, v in O.items() if sum(c != "-" for c in v)}
code = lambda t, al=A: np.array([al.find(c) for c in t])
book = open(P + "analysis/widths-and-delock/public/1342-0.txt", encoding="utf-8").read(); book = re.sub("[^A-Z]", "", book[book.index("It is a truth universally"):].upper())
eng = np.bincount([ord(c) - 65 for c in book], minlength=26) / len(book); K = 36 * (eng ** 2).sum() - 1; IC = (eng ** 2).sum()
for n, t in N2: print(f"{n}: {len(t)} numbers, {len(t) - t.count('-')} signs, {t.count('-')} blank in {len(re.findall('-+', t))} places, longest run without a blank {max(map(len, t.split('-')))}")
print("others:", {k: len(v) - v.count("-") for k, v in O.items()}); LEV = .01
def need(df, a, pw=.95):                                    # noncentrality that passes level a with power pw
    c = chi2.isf(a, df); lo, hi = 0, 1e6
    for _ in range(80): m = (lo + hi) / 2; lo, hi = (m, hi) if ncx2.sf(c, df, m) < pw else (lo, m)
    return hi
print("\n1. COUNTS")
def chi(t): c = np.array([t.count(x) for x in A]); n = c.sum(); return ((c - n / 36) ** 2 * 36 / n).sum(), c, n
for n, t in N2:
    x, c, k = chi(t); d = need(35, LEV / 2); f = math.sqrt(d / (k * K)); o = np.argsort(c)
    print(f"   {n}: unevenness {x:.1f}, P {chi2.sf(x, 35):.3f}; {k / 36:.0f} each if even; rarest {A[o[0]]} {c[o[0]]}, commonest {A[o[-1]]} {c[o[-1]]}; digits {c[:10].sum()} (expected {k * 10 / 36:.0f}, z {(c[:10].sum() - k * 10 / 36) / math.sqrt(k * 10 / 36 * 26 / 36):.1f}); reach: English of {f * k:.0f} signs among even ones ({100 * f:.1f}%); whole English would give {k * K:.0f}")
x = [chi(W[i * 949:i * 949 + 949])[0] for i in range(32)]; i = int(np.argmax(x)); p = chi2.sf(x[i], 35); print(f"   32 blocks of 949: highest {x[i]:.1f} in block {i}, P of the highest among 32 {1 - (1 - p) ** 32:.3f}; sum {sum(x):.0f}, expected 1120, P {chi2.sf(sum(x), 1120):.3f}")
h = [chi(W[:15331])[1], chi(W[15331:])[1]]; a, b2 = h[0].sum(), h[1].sum(); x = ((h[0] * math.sqrt(b2 / a) - h[1] * math.sqrt(a / b2)) ** 2 / (h[0] + h[1])).sum(); print(f"   half against half: {x:.1f}, P {chi2.sf(x, 35):.3f}")
print("\n2. EQUAL SIGNS AT A DISTANCE")
def equal(t, D):
    v = code(t); r = []
    for d in range(1, D + 1): g = (v[d:] >= 0) & (v[:-d] >= 0); r.append((int((v[d:] == v[:-d])[g].sum()), int(g.sum())))
    return np.array(r)
for (n, t), D in zip(N2, (800, 3000)):
    e = equal(t, D); q = binom.sf(e[:, 0] - 1, e[:, 1], 1 / 36); l = binom.cdf(e[:, 0], e[:, 1], 1 / 36); z = (e[:, 0] - e[:, 1] / 36) / np.sqrt(e[:, 1] * 35 / 1296); i, j = int(q.argmin()), int(l.argmin()); cz = -__import__("scipy.stats").stats.norm.ppf(LEV / 4 / D) + 1.645
    m = e[0, 1]; f = math.sqrt(cz * math.sqrt(m * 35 / 1296) / m / (IC - 1 / 36))
    print(f"   {n}: next to each other {e[0, 0]} equal of {e[0, 1]}, expected {e[0, 1] / 36:.0f}; most at distance {i + 1}: {e[i, 0]} (expected {e[i, 1] / 36:.0f}), P times {2 * D} = {q[i] * 2 * D:.2f}; fewest at {j + 1}: {e[j, 0]}, P times {2 * D} = {l[j] * 2 * D:.2f}; spread of z {z.std():.3f}; reach near distance 1: {'share ' + format(100 * f, '.0f') + '% of the signs' if f < 1 else 'none'} written with one repeating key or none")
print("\n3. PAIRS AT DISTANCES 1 TO 10 (chi-square of 1,296 pairs, 1,225 free)")
for n, t in N2:
    v = code(t); r = []
    for d in range(1, 11):
        g = (v[d:] >= 0) & (v[:-d] >= 0); M = np.bincount(v[:-d][g] * 36 + v[d:][g], minlength=1296).reshape(36, 36).astype(float); E = M.sum(1, keepdims=True) * M.sum(0) / M.sum(); r.append(((M - E) ** 2 / E).sum())
    # few signs a square: P from tables with the same margins, signs in random order
    rng = np.random.default_rng(1); u = v[v >= 0]; S = []
    for _ in range(4000):
        w = rng.permutation(u); M = np.bincount(w[:-1] * 36 + w[1:], minlength=1296).reshape(36, 36).astype(float); E = M.sum(1, keepdims=True) * M.sum(0) / M.sum(); S.append(((M - E) ** 2 / E).sum())
    S = np.array(S); print(f"   {n}:", " ".join(f"{x:.0f}" for x in r), f"| random order gives {S.mean():.0f} +- {S.std():.0f}; P by distance", " ".join(f"{(S >= x).mean():.3f}" for x in r))
print("\n4. STRETCHES THAT COME BACK (length of the longest; P = chance of one that long)")
def chunks(t): return [x for x in t.split("-") if x]
def grams(ts, L): return C.Counter(t[i:i + L] for t in ts for i in range(len(t) - L + 1))
def longest(a, b=None):                                    # a, b lists of strings; b None = twice within a
    L = 1; hit = None
    while True:
        g = grams(a, L)
        q = [x for x, k in g.items() if k > 1] if b is None else [x for x in grams(b, L) if x in g]
        if not q: return L - 1, hit
        hit = q[0]; L += 1
def apart(a, bk):                                          # longest stretch whose reverse stands elsewhere, not overlapping itself
    L = 1
    while True:
        pos = {}; [pos.setdefault(t[i:i + L], []).append((j, i)) for j, t in enumerate(a) for i in range(len(t) - L + 1)]
        if not any((j, i) != (j2, len(a[j2]) - L - i2) and (j != j2 or abs(i - (len(a[j2]) - L - i2)) >= L) for j2, t in enumerate(bk) for i2 in range(len(t) - L + 1) for j, i in pos.get(t[i2:i2 + L], ())): return L - 1, None
        L += 1
def palin(ts): return max(b - a for t in ts for c in range(len(t)) for a, b in [next((c - r + 1, c + r) for r in range(1, 99) if c - r < 0 or c + r >= len(t) or t[c - r] != t[c + r])])
def diffs(ts, al): n = len(al); return ["".join(chr(65 + (al.index(y) - al.index(x)) % n) for x, y in zip(t, t[1:])) for t in ts]
def neg(ts, n): return ["".join(chr(65 + (65 - ord(c)) % n) for c in t) for t in ts]
lett = lambda t: re.sub("[0-9]", "", t); size = lambda ts: sum(map(len, ts))
tot = 0; res = []
for n, t in N2:
    a = chunks(t); L = palin(a); print(f"   {n}: longest palindrome (odd length) {L} signs, P {1 - math.exp(-size(a) * 36.0 ** -(L // 2)):.2f}")
    forms = [("36 signs", a, 36, 0, lambda ts: ts), ("36, shift 0-Z", diffs(a, A), 36, 1, lambda ts: diffs(ts, A)), ("36, shift A-9", diffs(a, B), 36, 1, lambda ts: diffs(ts, B)), ("letters", chunks(lett(t)), 26, 0, lambda ts: [lett(x) for x in ts]), ("letters, shift", diffs(chunks(lett(t)), AZ), 26, 1, lambda ts: diffs([lett(x) for x in ts], AZ))]
    for fn, x, k, e, mk in forms:
        for on, o in [("itself", None), ("itself backwards", t)] + list(O.items()):
            back = on.endswith("backwards"); src = chunks(o) if o else None
            for dn, y in ([("", None)] if o is None else [("backwards", mk([c[::-1] for c in src]))] if back else [("", mk(src)), ("backwards", mk([c[::-1] for c in src]))]):
                if y is not None and size(y) < 5: continue
                L, hit = longest(x, y) if not back else apart(x, y); m = size(x) ** 2 / 2 if y is None else size(x) * size(y) / (2 if back else 1)
                p = -math.expm1(-m * (1 - 1 / k) * k ** -float(L)) if L else 1; res.append((p, n, fn, on, dn if not back else "", L + e)); tot += 1
res.sort(); print(f"   {tot} comparisons; smallest P {res[0][0]:.4f}, times {tot} = {res[0][0] * tot:.2f}. First five:"); [print("     ", r) for r in res[:5]]
for r in sorted(res, key=lambda r: (r[1], r[3])):
    if r[2] == "36 signs" : print(f"      {r[1]} with {r[3]} {r[4]}: {r[5]} signs, P {r[0]:.2f}")
print("   reach: a returned stretch is noticed from", {n: math.ceil(math.log((len(t) ** 2 / 2) * tot / LEV, 36)) for n, t in N2}, "signs on within NIL, against BRILL from", {n: math.ceil(math.log(len(t) * 29000 * tot / LEV, 36)) for n, t in N2}, "(36 signs, no blank inside)")
print("\n5. TEXT, scored by letter groups")
def best(x, lnq):
    if len(x) < 8: return 0, 0, 0
    l = LP[((x[:-3] * 36 + x[1:-2]) * 36 + x[2:-1]) * 36 + x[3:]] - lnq; c = np.r_[0, np.cumsum(l, dtype=float)]; d = c - np.minimum.accumulate(c); e = int(d.argmax()); st = int(np.flatnonzero(c[:e + 1] == np.minimum.accumulate(c)[e])[-1]); return float(d[e]), st, e + 3
def readings(t):
    for dn, u in (("forwards", t.replace("-", "")), ("backwards", t.replace("-", "")[::-1])):
        for on, al in (("0-Z", A), ("A-9", B)):
            v = code(u, al); to = np.array([B.index(c) for c in al])
            for k in range(36):
                yield (dn, on, "shift", k), to[(v + k) % 36], 36
                yield (dn, on, "atbash+shift", k), to[(35 - v + k) % 36], 36
        v = code(lett(u), AZ)
        for k in range(26): yield (dn, "letters", "shift", k), (v + k) % 26, 26; yield (dn, "letters", "atbash+shift", k), (25 - v + k) % 26, 26
        g = [int(c) for c in u if c in DG]
        for st in (0, 1):
            q = np.array([x * 10 + y for x, y in zip(g[st::2], g[st + 1::2])]); yield (dn, "digit pairs 01-26, others left out", "start", st), q[(q > 0) & (q < 27)] - 1, 26
R = {n: list(readings(t)) for n, t in N2}; nr = sum(map(len, R.values()))
for n, t in N2:
    r = sorted(((*best(x, -math.log(k)), nm, x) for nm, x, k in R[n]), key=lambda r: -r[0]); top = r[0]; nd = math.log(nr * len(t) / LEV)
    print(f"   {n}: {len(r)} readings, needed score {nd:.1f}; best {top[0]:.1f}, {top[3]}, signs {top[1]} to {top[2]}: {''.join(B[c] for c in top[4][top[1]:top[2]])}; as written: {best(R[n][0][1], -math.log(36))[0]:.1f}")
    rng = np.random.default_rng(2); out = []                 # reach: share of passages of the novel whose own score passes
    for L in (15, 20, 25, 30, 40, 50): 
        q = [best(np.array([ord(c) - 65 for c in book[p:p + L]]), -math.log(36))[0] >= nd for p in rng.integers(0, len(book) - L, 1000)]; out.append(f"{L}: {np.mean(q):.0%}")
    print("      share of passages of the novel that score enough, by length:", ", ".join(out))
print("\n6. KNOWN WORDS")
poem = re.sub(r"[\[\]]", "", open(P + "analysis/poem/poem.txt").read()); clean = lambda x: re.sub("[^A-Z0-9]", "", x.upper())
sent = {"poem": poem, "HOLDOUT's added words": "bureaucracy belated at a cost and", "art": "Art is a diverse range of human activities in creating visual, auditory or performing artifacts artworks, expressing the author's", "DUAL": "There is always more", "third channel": "help me Did you hear my song help song", "2022 tweet": "meaningless poem unfound", "alphabet": AZ + DG + "1234567890"}
tot = 0; res = []
for n, t in N2:
    for sn, x in sent.items():
        for dn, y in (("", clean(x)), ("backwards", clean(x)[::-1])):
            for fn, a, bb, k, e in (("36 signs", chunks(t), [y], 36, 0), ("letters", chunks(lett(t)), [lett(y)], 26, 0), ("letters, shift", diffs(chunks(lett(t)), AZ), diffs([lett(y)], AZ), 26, 1), ("letters, atbash+shift", neg(diffs(chunks(lett(t)), AZ), 26), diffs([lett(y)], AZ), 26, 1)):
                if sn == "alphabet" and e: continue          # the alphabet shifted is one repeated step; a run of it is counted without shift
                L, hit = longest(a, bb); p = 1 - math.exp(-size(a) * size(bb) * (1 - 1 / k) * k ** -float(L)) if L else 1; res.append((p, n, sn, dn, fn, L + e, hit if not e else "")); tot += 1
res.sort(); print(f"   sentences: {tot} comparisons, smallest P {res[0][0]:.4f}, times {tot} = {res[0][0] * tot:.2f}:", res[:4]); print("      longest stretch of the poem as written:", [r for r in res if r[2] == "poem" and r[4] == "36 signs" and not r[3]])
for n, t in N2:
    y = code(clean(poem)); v = code(t); m = np.array([(v[i:i + len(y)] == y[:len(v) - i]).sum() for i in range(len(v) - 100)]); k = np.array([(v[i:i + len(y)] >= 0).sum() for i in range(len(v) - 100)]); p = binom.sf(m - 1, k, 1 / 36); i = int(p.argmin()); print(f"   poem ({len(y)} signs) laid on {n}: from number 0 {m[0]} equal of {k[0]}, expected {k[0] / 36:.0f}; most from number {i}: {m[i]} of {k[i]}, P times {len(m)} = {p[i] * len(m):.2f}")
words = set()
for d in ("twitter", "second-channel", "first-channel", "third-channel", "stabilitory-newing"):
    for f in sorted(os.listdir(P + "wiki/pages/" + d)) if os.path.isdir(P + "wiki/pages/" + d) else []:
        m = re.search(r'^title: "?(.+?)"?$', open(P + f"wiki/pages/{d}/{f}", encoding="utf-8").read(), re.M)
        if m: words |= {clean(w) for w in re.findall(r"\b[A-Z0-9][A-Z0-9]{3,}\b", m[1])}
words |= set("ALFA ALPHA BRAVO CHARLIE DELTA ECHO FOXTROT GOLF HOTEL INDIA JULIETT JULIET KILO LIMA MIKE NOVEMBER OSCAR PAPA QUEBEC ROMEO SIERRA TANGO UNIFORM VICTOR WHISKEY XRAY YANKEE ZULU ZERO THREE FOUR FIVE SEVEN EIGHT NINE UNFAVORABLE SEMICIRCLE STABILITORY NEWING FREEBIRD HOMESICK IAMNOTH REDLOCK SEQUENCE GREET TESTING NORESULTS ESTAB DISCON LIST GENERATION HOURS STATICINDEF RETSPLIT MALFORM OLDTHOUGHT SAGITTARIUS".split())
words = {w for w in words if len(w) >= 4 and not w.isdigit()}; words = sorted(w for w in words if not any(x != w and x in w for x in words)); print("  ", len(words), "words:", " ".join(words))
def count(ts, ws): u = "-".join(ts); return C.Counter({w: k for w in ws if (k := sum(u.startswith(w, i) for i in range(len(u)) if u[i] == w[0]))}) if len(u) < 2000 else C.Counter({w: k for w in ws if (k := len(re.findall("(?=" + w + ")", u)))})
for n, t in N2:
    for fn, a, k, al in (("36 signs", chunks(t), 36, B), ("letters", chunks(lett(t)), 26, AZ)):
        r = []
        for dn in (0, 1):
            for refl in (0, 1):
                for sh in range(k):
                    if k == 36 and (sh or refl): continue
                    ws = {w: "".join(al[(k - 1 - al.index(c) if refl else al.index(c)) - sh if 0 else ((k - 1 - al.index(c) if refl else al.index(c)) + sh) % k] for c in (w[::-1] if dn else w)) for w in words if k == 36 or w.isalpha()}
                    c = count(a, ws.values()); r.append((sum(c.values()), (["forwards", "backwards"][dn], ["", "atbash"][refl], sh), sorted((w, c[x]) for w, x in ws.items() if c[x])))
        ex = sum(sum(max(0, len(x) - len(w) + 1) for x in a) * k ** -float(len(w)) for w in words if k == 36 or w.isalpha()); r.sort(key=lambda q: -q[0]); al2 = sum(q[0] for q in r)
        print(f"   {n}, {fn}: {len(r)} readings, {ex:.2f} words expected in each; as written {[q for q in r if q[1] == ('forwards', '', 0)][0][::2]}; all readings {al2}, expected {ex * len(r):.1f}, P {poisson.sf(al2 - 1, ex * len(r)):.3f}; most {r[0][:2]}, P times {len(r)} = {poisson.sf(r[0][0] - 1, ex) * len(r):.2f}; longest found", sorted({w for q in r for w, _ in q[2]}, key=len)[-3:])
print("\n7. NUMBERS AS BYTES")
for n, t in N2:
    k = len(t) - t.count("-")
    for nm, al in (("base 32 of RFC 4648, A-Z 2-7", AZ + "234567"), ("base 32, hex form, 0-9 A-V", (DG + AZ)[:32]), ("Crockford's base 32, no I L O U", "".join(c for c in A if c not in "ILOU")), ("hexadecimal", A[:16])):
        o = sum(c not in al for c in t if c != "-"); print(f"   {n}, {nm}: {o} of {k} signs outside, {k * (36 - len(al)) / 36:.0f} expected of even letters; longest stretch inside the alphabet {max(len(x) for x in re.split('[^' + al + ']', t))}, expected about {math.log(k * (1 - len(al) / 36)) / -math.log(len(al) / 36):.0f}")
PR = np.zeros(256, bool); PR[32:127] = 1; PR[[10, 13]] = 1; best7 = []; tot = 0
for n, t in N2:
    for nm, al, u in (("36, 0-Z", A, t), ("36, A-9", B, t), ("26, letters", AZ, lett(t))):
        k = len(al)
        for dn, x in (("forwards", u), ("backwards", u[::-1])):
            v = [al.find(c) for c in x]
            for g in range(2, 14):
                nb = int(g * math.log2(k) / 8)
                if nb < 1: continue
                p = min(1, 256.0 ** nb / k ** g) * (97 / 256) ** nb; ok = []
                for i in range(len(v) - g + 1):
                    q = v[i:i + g]
                    if min(q) < 0: ok.append(0); continue
                    z = 0
                    for d in q: z = z * k + d
                    ok.append(int(z < 256 ** nb and all(PR[c] for c in z.to_bytes(nb, "big"))))
                top = 0
                for st in range(g):
                    c = 0
                    for y in ok[st::g]: c = c + 1 if y else 0; top = max(top, c)
                best7.append((1 - math.exp(-len(v) * (1 - p) * p ** top) if top else 1, n, nm, dn, f"groups of {g}", f"{top} groups, {top * nb} bytes")); tot += 1
best7.sort(); print(f"   {tot} readings; smallest P {best7[0][0]:.4f}, times {tot} = {best7[0][0] * tot:.2f}:", best7[:3]); print("   reach: groups needed at 1% over all readings, whole of NIL: pairs in base 36", math.ceil(math.log(30663 * tot / LEV) / -math.log(256 / 1296 * 97 / 256)), "bytes; groups of 13 (8 bytes)", math.ceil(math.log(30663 * tot / LEV) / -math.log(256.0 ** 8 / 36 ** 13 * (97 / 256) ** 8)) * 8, "bytes")
if "-" not in F:
    for nm, al in (("0-Z", A), ("A-9", B)):
        for dn, x in (("forwards", F), ("backwards", F[::-1])):
            z = 0
            for c in x: z = z * 36 + al.index(c)
            y = z.to_bytes((z.bit_length() + 7) // 8, "big"); print(f"   the 949 as one number in base 36, {nm}, {dn}: {len(y)} bytes, printable {sum(bool(PR[c]) for c in y) / len(y):.3f}, expected {97 / 256:.3f}")
else: print("   the 949 have blanks and cannot be one number")
print("\n8. THE POSTING PROGRAM")
for n, t in N2: k = len(t) - t.count("-"); print(f"   {n}: {len(set(t) - {'-'})} different signs; chance that even picks would miss any of 36: {36 * (35 / 36) ** k:.1e}; first number by which all 36 have come: {max(t.index(c) for c in A)}; even picks need about {36 * sum(1 / i for i in range(1, 37)):.0f}, with a spread of {math.sqrt(sum((1 - i / 36) / (i / 36) ** 2 for i in range(1, 37))):.0f}")
sys.path.insert(0, P + "analysis/mnat-repo/first"); import clock_titles as Q
def rule(v, k):
    g = np.arange(55, len(v)); g = g[(v[g] >= 0) & (v[g - 55] >= 0) & (v[g - 34] >= 0)]; key = v[g - 55] * k + v[g - 34]; c = np.bincount(key * k + v[g], minlength=k ** 3).reshape(-1, k); m = c.sum(1); return int((c * (c - 1) // 2).sum()), int((m * (m - 1) // 2).sum())
def draws(seed, n):                                         # .NET's published generator, n draws
    mj = 161803398 - abs(seed); S = [0] * 56; S[55] = mj; mk = 1
    for i in range(1, 55): ii = 21 * i % 55; S[ii] = mk; mk = mj - mk; mk += Q.M * (mk < 0); mj = S[ii]
    for _ in range(4):
        for i in range(1, 56): S[i] -= S[1 + (i + 30) % 55]; S[i] += Q.M * (S[i] < 0)
    a, b, o = 0, 21, []
    for _ in range(n): a = a % 55 + 1; b = b % 55 + 1; r = S[a] - S[b]; r -= r == Q.M; r += Q.M * (r < 0); S[a] = r; o.append(r)
    return o
assert draws(1, 3) == [534011718, 237820880, 1002897798]
D = np.array([r * 36 // Q.M for r in draws(1, len(W))]); e, m = rule(D, 36); print(f"   a) check of the count on .NET's own numbers: {e} equal of {m} pairs of clips with the same two earlier signs ({e / m:.3f}); even letters give {1 / 36:.3f}")
for n, t in (*N2, ("BRILL (its 37th sound left out)", O["BRILL"]), ("POINT", O["POINT"]), ("LEE", O["LEE"])):
    e, m = rule(code(t), 36); print(f"      {n}: {e} of {m}, expected {m / 36:.1f}, P {poisson.sf(e - 1, m / 36):.3f}" + (f"; one generator would give about {m / 2:.0f}" if m else ""))
Ainv = pow(Q.linear(0)[0], -1, Q.M); Z = 148804013; d0 = 1460259000000 % Q.M; X = []; bad = 0
import datetime as dt
for r in csv.DictReader(open(P + "analysis/mnat-repo/first/april-10-cells.tsv"), delimiter="\t"):
    if not r["moment_from_the_title_UTC"]: continue
    h, mi, se = r["moment_from_the_title_UTC"].split(":"); ms = 1460246400000 + round((int(h) * 3600 + int(mi) * 60 + float(se)) * 1000); hit = 0
    for j in (0, -1, 1):
        sd = (ms + j + Z) % Q.M; o = draws(sd, 8)
        if o[0] * 1000000 // Q.M == int(r["title"]): hit = 1; X.append((A.index(r["character"]), [y * 36 // Q.M for y in o])); break
    bad += not hit
v = np.array([x[0] for x in X]); rng = np.random.default_rng(3); print(f"   b) start of the generator known and giving the title: {len(X)} clips, {bad} not")
def tab(a, c): M = np.bincount(a * 36 + c, minlength=1296).reshape(36, 36).astype(float); E = M.sum(1, keepdims=True) * M.sum(0) / M.sum(); return np.where(E > 0, (M - E) ** 2 / np.where(E > 0, E, 1), 0).sum()
for j in range(8 if X else 0):
    w = np.array([x[1][j] for x in X]); x = tab(v, w); S = np.array([tab(rng.permutation(v), w) for _ in range(2000)]); print(f"      draw {j + 1}: chi-square {x:.0f}, letters exchanged give {S.mean():.0f} +- {S.std():.0f}, P {(S >= x).mean():.3f}; a fixed link would give {35 * len(X)}")
