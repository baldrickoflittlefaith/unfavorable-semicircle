"""belt_names.py STRANDS.pkl PUB.pkl VOCAB.pkl : whole strings of the index in BELT and RATE against all public names. Marks: CHECKS.txt, step 3"""
import sys, pickle, collections, re, numpy as np, warnings; warnings.simplefilter("ignore"); rng = np.random.default_rng(6); V = collections.Counter()
def eat(x, d=0):
    if isinstance(x, bytes): x = x.decode("latin1")
    if isinstance(x, str):
        for p in ([x] if len(x) <= 60 else re.findall(r"[ -~]{4,60}", x)):
            if 4 <= len(p) <= 60 and all(31 < ord(c) < 127 for c in p) and not re.search(r"[/\\:@]", p): V[p] += 1
    elif isinstance(x, dict): [(eat(a), eat(b)) for a, b in x.items()]
    elif isinstance(x, (list, tuple, set, frozenset)): [eat(a) for a in x]
def index_texts(b):      # counted texts of a public index, bytes already set back
    b = bytes(b); return [m.group(1).decode() for m in re.finditer(rb"[\x05-\x3d]\0\0\0([ -~]{4,60})\0", b)]
eat(pickle.load(open(sys.argv[3], "rb"))); n0 = len(V); q = pickle.load(open(sys.argv[2], "rb")); print("index file:", type(q).__name__, len(q))
def walk(x):
    if isinstance(x, (bytes, bytearray)): [V.update([t]) for t in index_texts(x) if not re.search(r"[/\\:@]", t)]
    elif isinstance(x, np.ndarray) and x.dtype.kind in "uif" and x.size > 20:
        a = np.nan_to_num(x.astype(float)); [walk(((a + k) % 256).astype("u1").tobytes()) for k in (0, -1)]
    elif isinstance(x, dict): [walk(a) for a in x.values()]
    elif isinstance(x, (list, tuple)): [walk(a) for a in x]
walk(q); [V.update([w]) for w in ("LPaddle Speed", "RPaddle Speed", "Paddle Speed", "LPaddle", "RPaddle", "Paddle", "Speed", "Ball Speed", "PaddleSpeed", "LPaddleSpeed")]; print("public names", n0, "and with the indexes", len(V)); by = collections.defaultdict(list); [by[len(w)].append(w) for w in V]; C = {n: np.array([list(w.encode()) for w in v], float) for n, v in by.items()}
ST = []
for n, s in enumerate(pickle.load(open(sys.argv[1], "rb"))):
    M = s["M"]; m = np.nanmedian(M, 0); p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); o = m[p::2]; f = np.isfinite(o); b = (np.where(f, o, 0) > .2) & f; e = np.flatnonzero(np.diff(np.r_[False, b, False].astype(int)))
    for a, z in zip(e[::2], e[1::2]):
        if 5 <= z - a <= 60: ST.append((n, len(M), int(a), o[a:z]))
def mis(h, c):
    q = h - h.mean(); g = np.clip(c @ q / (q @ q + 1e-9), 105, 145); b = np.clip(c.mean(1) - g * h.mean(), -6, 6); return np.sqrt(((g[:, None] * h + b[:, None] - c) ** 2).mean(1))
def name(h, c, w, orders=True):
    e = mis(h, c); o = np.argsort(e)[:30]; k = o[0]
    if e[k] > 6: return None
    nx = next((e[j] for j in o[1:] if sum(a != b for a, b in zip(w[j], w[k])) >= 2), 99.)
    if nx < 1.5 * e[k]: return None
    if orders and len(set(w[k])) > 2 and mis(h, np.array([rng.permutation(c[k]) for _ in range(200)])).min() <= e[k]: return None
    return w[k], e[k], nx
H = [(n, k, a, *r) for n, k, a, h in ST for r in [name(h, C[len(h)], by[len(h)])] if r]; bk = [r for _, _, _, h in ST for r in [name(h[::-1].copy(), C[len(h)], by[len(h)])] if r]
SC = {n: rng.permuted(c, axis=1) for n, c in C.items()}; SW = {n: ["".join(map(chr, r.astype(int))) for r in c] for n, c in SC.items()}; sh = [r for _, _, _, h in ST for r in [name(h, SC[len(h)], SW[len(h)], False)] if r]
print("strings", len(ST), "| named", len(H), "| backwards", len(bk), "| names with shuffled letters", len(sh)); g = collections.defaultdict(list); [g[x[3]].append(x) for x in H]
for w, v in sorted(g.items(), key=lambda t: -len(t[1])): b = min(v, key=lambda x: x[4]); print("  %-44s %3d strings in %2d strands | best %.1f, next %.1f | seen in public %d times" % (w, len(v), len({x[0] for x in v}), b[4], b[5], V[w]))
for w in ("LPaddle Speed", "RPaddle Speed", "Paddle", "Ball Speed", "Speed"):
    r = sorted((mis(h, np.array([list(w.encode())], float))[0], n, a) for n, k, a, h in ST if len(h) == len(w)); print("HULL's name %-14s strings of this length %3d, best error %s" % (w, len(r), [round(float(x[0]), 1) for x in r[:3]]))
