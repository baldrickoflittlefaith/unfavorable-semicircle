"""compare.py FOLDER OUT S.pkl PUB : step 4. The search indexes in the packages of the public projects: version, template boxes, classes of 24 letters ending in Character_C, and box numbers that BELT plays. Bytes only; run with python -I and numpy. Repository names are printed only for packages that reach a mark."""
import sys, os, re, json, glob, struct, pickle, hashlib, collections, numpy as np
R = sys.argv[1]; KEY = "".join(chr(ord(c) + 1) for c in "FindInBlueprintManager").encode("utf-16le"); own = {}
for l in open(f"{R}/_lists/trees.jsonl"):
    r = json.loads(l); own[r["dir"].split("/")[-1]] = (r["repo"], r.get("date", ""), {h: p for h, p in r["files"]})
IDX = {}; ver = collections.Counter(); n = 0; cls = collections.Counter()
for f in sorted(glob.glob(f"{R}/*-files/*.bin")):
    b = open(f, "rb").read(); n += 1; i = b.find(KEY); cls.update(m for m in re.findall(rb"(?<![A-Za-z0-9_])[A-Za-z0-9_]{13}Character_C(?![A-Za-z0-9_])", b))
    if i < 0: continue
    a = e = i
    while a >= 2 and b[a - 1] <= 1 and b[a - 2:a] != b"\0\0": a -= 2
    while e + 1 < len(b) and b[e + 1] <= 1 and b[e:e + 2] != b"\0\0": e += 2
    u = np.frombuffer(b[a:a + (e - a) // 2 * 2], "<u2"); s = ((u.astype(int) - 1) & 255).astype("u1").tobytes(); h = hashlib.sha1(s).digest()
    if len(s) > 1500 and h not in IDX: IDX[h] = (f, struct.unpack("<i", b[12:16])[0], s); ver[struct.unpack("<i", b[12:16])[0]] += 1; cls.update(m for m in re.findall(rb"(?<![A-Za-z0-9_])[A-Za-z0-9_]{13}Character_C(?![A-Za-z0-9_])", s))
print("packages", n, "| different indexes", len(IDX), "| file versions", sorted(ver.items())); print("classes of 24 letters ending in Character_C:", len(cls), "in all")
g = lambda s: set(re.findall(rb"(?<![0-9A-F])[0-9A-F]{32}(?![0-9A-F])", s)); pub = pickle.load(open(sys.argv[4], "rb")); old = set().union(*[g(bytes(p[1])) for p in pub]); fam = set().union(*[g(bytes(pub[i][1])) for i in (380, 444, 915, 1364, 1369)]); K = [b"0D550275", b"85B233A8"]; new = {}; T = []
for f, v, s in IDX.values():
    G = g(s); T.append((len(G & fam), f, v, s, G)); [new.setdefault(x, []).append(f) for x in G - old]
D = [t for t in T if t[0] >= 3]; print("indexes with 3 template boxes or more:", len(D), "| new box numbers", len(new), "| versions of those", sorted(collections.Counter(t[2] for t in D).items())); WANT = (b"GetObjectClass", b"Make Vector", b"SwitchEnum")
print("  of them with", {w.decode(): sum(w in t[3] for t in D) for w in WANT}, "| all three", sum(all(w in t[3] for w in WANT) for t in D))
S = pickle.load(open(sys.argv[3], "rb")); N = sorted(new); C = np.array([list(x) for x in N], "f4"); r = np.random.default_rng(9); I = np.array(list(b"0123456789ABCDEF"), "f4")[r.integers(0, 16, C.shape)]; z = lambda a: (a - a.mean(1, keepdims=True)) / (a.std(1, keepdims=True) + 1e-9) / 32 ** .5
W = []; at = []
for k, d in S.items():
    y = d["y"]
    for a in range(len(y) - 31):
        h = y[a:a + 32]
        if np.isfinite(h).all() and 40 < h.mean() < 75 and h.min() > 30 and h.max() < 90: W.append(h); at.append((k, a, d["sg"]))
W = np.array(W, "f4"); print("stretches of 32 values that can be a box number:", len(W))
for lab, w in (("forwards", W), ("backwards", W[:, ::-1])):
    for l2, c in (("new public", C), ("invented", I), ("known public", np.array([list(x) for x in sorted(old)], "f4"))):
        q = z(w) @ z(c).T; o = np.sort(q.max(1))[::-1][:6]; print("  %-9s %-12s best likeness" % (lab, l2), np.round(o, 3).tolist())
        if lab == "forwards" and l2 == "new public": hit = [(at[i], N[j], float(q[i, j])) for i, j in zip(range(len(w)), q.argmax(1)) if q[i, j] > .94]
print("places with a new public number at 0.94 or more:", len(hit), "different numbers", len({h[1] for h in hit})); C2 = collections.Counter(f for _, x, _ in hit for f in new[x]); print([(own[os.path.basename(os.path.dirname(f))[:-6]][:2], c) for f, c in C2.most_common(5)])
pickle.dump([(f, v, s) for f, v, s in IDX.values()], open(sys.argv[2], "wb")); pickle.dump(cls, open(sys.argv[2] + ".cls", "wb"))
