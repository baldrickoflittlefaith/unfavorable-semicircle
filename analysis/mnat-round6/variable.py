"""variable.py STRANDS PUB S.pkl EXPORTS TREES [planted] : step 2d"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/mnat-round5")
import words5 as W5; from words5 import *; import json
S = pickle.load(open(sys.argv[3], "rb")); y = pickle.load(open(sys.argv[3] + ".y13", "rb")); sg = S[64]["sg"]; SRC = collections.defaultdict(set)
def strings(y, sg): o = y > max(9., 3 * sg); e = np.flatnonzero(np.diff(np.r_[False, o, False].astype(int))); return [(int(a), int(b)) for a, b in zip(e[::2], e[1::2])]
def eat(x, i):
    if isinstance(x, bytes): x = x.decode("latin1")
    if isinstance(x, str): [SRC[p].add(i) for p in ([x] if len(x) <= 40 else []) if len(p) > 2 and re.fullmatch(r"[ -~]+", p) and re.search("[A-Za-z]{2}", p) and not re.search(r"[/\\:@]", p)]
    elif isinstance(x, dict): [(eat(a, i), eat(b, i)) for a, b in x.items()]
    elif isinstance(x, (list, tuple, set, frozenset)): [eat(a, i) for a in x]
for i, (k, v) in enumerate(pickle.load(open(sys.argv[4], "rb")).items()): eat(v, ("p", i))
for t, w in NAMES.items(): SRC[t] |= {("i", j) for j in w}
for l in open(sys.argv[5]):
    r = json.loads(l); [SRC[p.split("/")[-1].rsplit(".", 1)[0]].add(("r", r["repo"])) for _, p in r["files"]]
W2 = collections.defaultdict(set)
for t, w in SRC.items():
    for u in SPLIT.findall(t): W2[u] |= w
VOC2 = {u: len(w) for u, w in W2.items() if len(w) >= 2 or (len(u) == 1 and not u.isalpha())}; TT = sum(VOC2.values()); by = collections.defaultdict(list); [by[len(u)].append(u) for u in VOC2]; W5.BYL = {n: (v, np.array([list(u.encode("latin1")) for u in v], float), np.array([math.log(VOC2[u] / TT) for u in v])) for n, v in by.items() if n <= 20}; print("names", len(SRC), "words", len(VOC2))
def e13(a, b): d = a - b; return float(np.sqrt(np.mean((d - np.clip(d.mean(), -2, 2)) ** 2)))
Z = []; bk = 0
for n, d in S.items():
    if d["sg"] > 3.5: continue
    J = 1.3 * np.hypot(d["sg"], sg); v = d["y"]
    for a in range(len(v) - 12):
        h = v[a:a + 13]
        if not np.isfinite(h).all() or (n == 64 and a == 127): continue
        if e13(h, y) < J: Z.append((n, a, round(e13(h, y), 2), h, d["sg"]))
        bk += e13(h, y[::-1]) < J
print("the 13 letters heard again:", [z[:3] for z in Z], "| backwards", bk)
if Z: w = [1 / sg ** 2] + [1 / z[4] ** 2 for z in Z]; y = (y * w[0] + sum(q * z[3] for q, z in zip(w[1:], Z))) / sum(w); s13 = max(1.0, sum(w) ** -.5)
else: s13 = sg
cand = [t for t, w in SRC.items() if 10 <= len(t) <= 16 and len(w) == 1 and re.search("[A-Za-z]{3}", t)]; T = collections.Counter(); r = np.random.default_rng(77)
for t in r.permutation(cand)[:400]:
    d = S[64]; e = np.concatenate([d["er"][j] for j in r.permutation(len(d["er"]))[:12]])[:len(t)]; sk = {u for u in SPLIT.findall(t) if W2[u] <= SRC[t]}; v = verdict(np.array(list(t.encode())) + e, sg, 20, sk); T["planted"] += 1; T[v[3] or "none"] += 1; T[(v[3] or "none") + " right"] += v[0] == t; T["best row right"] += v[0] == t
print("PLANTED", dict(T)); ok = T["READ"] >= 20 and T["READ right"] >= .95 * T["READ"]
v = verdict(y, s13); b = verdict(y[::-1], s13); print("the variable: sigma %.2f, margin %.1f, error %.2f: %s | backwards %s, margin %.1f" % (s13, v[1], v[2], ("READ " + v[0] if v[3] == "READ" and ok else (v[3] or "open")), b[3] or "open", b[1])); T = collections.Counter()
for n in (19, 25, 64):
    d = S[n]
    for a, b in strings(d["y"], d["sg"]):
        z = d["y"][a:b]
        if not 4 <= b - a <= 40 or b - a == 32 or not np.isfinite(z).all() or abs(d["y"][a - 4] - 1 - (b - a)) > 3 * d["sg"] + 1: continue
        if np.abs(z - np.round(z)).max() < 1e-6: continue
        v = verdict(z, d["sg"], 100); k = verdict(z[::-1], d["sg"], 20); s = verdict(rng.permutation(z), d["sg"], 20); T[v[3] or "none"] += 1; T["backwards " + (k[3] or "none")] += 1; T["shuffled " + (s[3] or "none")] += 1; print("   strand %d place %d, %d letters: %s margin %.1f" % (n, a, b - a, "READ " + v[0] if v[3] == "READ" and ok else v[3] or "open", v[1]))
print(dict(T))
