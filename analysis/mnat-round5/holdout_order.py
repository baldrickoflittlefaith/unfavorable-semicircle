"""holdout_order.py POINTS.tsv PUB.pkl : does the template's order explain HOLDOUT's list? Marks: CHECKS.txt, step 9"""
import sys, re; from index import *
P = np.array([float(l.split("\t")[1]) for l in open(sys.argv[1]) if l[0].isdigit()]); q = pickle.load(open(sys.argv[2], "rb")); fam = {380, 444, 915, 1364, 1369}
P = P - 1; A0 = 5152 // 2 + 21; full = P[0::2].copy()   # one value a byte; A0 = first letter of AddMovementInput
if np.nanstd(P[1::2]) > np.nanstd(full): print("parity differs")
seg = full[3452 // 2:9480 // 2]; off = 3452 // 2 - A0; ok = np.isfinite(seg); print("heard bytes from the box to the second stretch: %d of %d" % (ok.sum(), len(seg)))
def key(b, w): return [m.start() - 13 for m in re.finditer(re.escape(b"FindInBlueprintManager\0" + struct.pack("<i", len(w) + 1) + w + b"\0"), b)]
def lay(b, a, s):
    i = a + off; t = np.full(len(s), np.nan); x = np.frombuffer(b, "u1").astype(float); x = np.where(x > 127, x - 256, x); lo, hi = max(0, i), min(len(x), i + len(s)); t[lo - i:hi - i] = x[lo:hi]; k = np.isfinite(s) & np.isfinite(t); return np.corrcoef(s[k], t[k])[0, 1] if k.sum() > 500 else np.nan
rows = []
for i, p in enumerate(q):
    b = p[1]
    for m in re.finditer(rb"\x11\0\0\0AddMovementInput\0", b):
        a = m.start() + 4; D = [k - (a - 21) for k in key(b, b"DefaultValue")]; C = [k - (a - 21) for k in key(b, b"PinCategory")]; I = [k - (a - 21) for k in key(b, b"IsArray")]; d = [x for x in D if abs(x - 1909) <= 3]; f = [(x, any(abs(c - x - 100) <= 3 for c in C), any(abs(c - x - 195) <= 3 for c in I)) for x in d]; n = struct.unpack_from("<I", b, a - 21)[0]
        near = min((abs(x - 1909) for x in D), default=9999); rows.append((i, p[0], i in fam, n, near, bool(d), any(g and h for _, g, h in f), lay(b, a, seg), lay(b, a, seg[::-1])))
for nm, r in (("template family", [r for r in rows if r[2]]), ("other indexes", [r for r in rows if not r[2]])):
    print("%s: %d places of AddMovementInput; a DefaultValue key at the distance: %d; all three keys: %d; best likeness of the points at the fixed distance %.3f, middle %.3f, backwards best %.3f" % (nm, len(r), sum(x[5] for x in r), sum(x[6] for x in r), np.nanmax([x[7] for x in r]), np.nanmedian([x[7] for x in r]), np.nanmax([x[8] for x in r])))
for r in sorted(rows, key=lambda r: -np.nan_to_num(r[7]))[:12]: print("  index %d version %d family %s number %d (modulo 256: %d) nearest key misses by %d, three keys %s, likeness %.3f" % (*r[:4], r[3] % 256, r[4], r[6], r[7]))
num = [(P[x] , x) for x in (3934, 4058, 4166, 4298, 4374, 4486, 4590, 4722, 4856, 4976, 5018, 5152, 5228)]; o = np.arange(len(num)); v = np.array([a for a, _ in num]) - o; print("number of AddMovementInput from 13 neighbours: %.1f, error %.1f" % (np.median(v) + 11, v.std() / len(v) ** .5))
print("the template's numbers for the same box, modulo 256:", sorted({(r[0], r[3] % 256) for r in rows if r[2]}), "| with BELT's 144 more:", sorted({(r[0], (r[3] + 144) % 256) for r in rows if r[2]}))
print("every box that calls AddMovementInput in the family: list, entry, first signs of its number, entry + 144 modulo 256")
X = rb"(?<![0-9A-F])[0-9A-F]{32}(?![0-9A-F])"; raw = P[0::2]; base = 4058 // 2 + 21; v = raw[base:base + 32]; al = sorted({g for p in q for g in re.findall(X, p[1])}); C = np.array([list(g) for g in al], float); f = np.isfinite(v); e = np.sqrt(np.mean((v[f] - C[:, f] - np.clip((v[f] - C[:, f]).mean(1), -4, 4)[:, None]) ** 2, 1)); o = np.argsort(e); place = {al[k]: i + 1 for i, k in enumerate(o)}
for i in sorted(fam):
    b = q[i][1]
    for m in re.finditer(rb"\x11\0\0\0AddMovementInput\0", b):
        g = [x for x in re.finditer(X, b[:m.start()])]
        if g: n = struct.unpack_from("<I", b, m.start() + 4 - 21)[0]; print("  list %d entry %d box %s, %d modulo 256 with the shift; place of its 32 signs in HOLDOUT among %d public numbers: %d (error %.1f)" % (i, n, g[-1].group()[:4].decode(), (n + 144) % 256, len(al), place[g[-1].group()], e[al.index(g[-1].group())]))
print("best five public numbers:", [(al[k][:4].decode(), round(float(e[k]), 1), sum(al[k] in q[i][1] for i in fam)) for k in o[:5]])
