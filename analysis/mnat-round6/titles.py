"""titles.py GROUPS STRANDS FRAMES AUDIO PUB S.pkl GROWEVEN GROWODD EXPORTS TREES : step 2c. Titles put together by the engine, the variable's name, the box numbers"""
import sys; from solve import *; from names import load
import re, json, collections
q, NM, D = load(sys.argv[5]); S = pickle.load(open(sys.argv[6], "rb")); g = np.random.default_rng(4); PL = {(p["strand"], p["i"]): p for p in playings(*sys.argv[1:4])}; RES = {r["strand"]: r for f in sys.argv[7:9] for r in pickle.load(open(f, "rb")) if r["strand"] in (25, 64)}
def err(y, C): C = np.atleast_2d(np.asarray(C, float)); d = y - C; b = np.clip(d.mean(1), -2, 2); return np.sqrt(((d - b[:, None]) ** 2).mean(1))
def again(n, extra, shut):
    """solve strand n once more: extra {place: text} known, places in shut unknown"""
    r = RES[n]; P = PL[n, r["i"]]; s, h, known, _ = start(P, sys.argv[4]); s.r, s.t0 = r["s"]; x = r["x"].copy(); k = r["known"].copy(); c = P["par"]
    for a, t in extra.items(): k[c + 2 * a:c + 2 * (a + len(t)):2] = True; x[c + 2 * a:c + 2 * (a + len(t)):2] = [z + 1 for z in t]
    for a, b in shut: k[c + 2 * a:c + 2 * b:2] = False
    x, *_ = loop(s, x, k); return x[c::2] - 1
Y = {n: S[n]["y"] for n in (25, 64)}; good = 0; KN = {25: {}, 64: {}}
for n, a, t in ((64, 79, b"Set {PinName}"), (64, 101, b"PinName"), (25, 2831, b"InputAction_Name"), (25, 2852, b"InputAction {InputActionName}"), (25, 2890, b"InputActionName"), (64, 64, b"SetPinName")):
    y = (again(n, {}, [(a, a + len(t))]) if t == b"SetPinName" else Y[n])[a:a + len(t)]; T = np.array(list(t), float); e = err(y, T)[0]; o = err(y, np.array([g.permutation(T) for _ in range(20000)])); ok = e < 1.4 * S[n]["sg"] and e < o.min(); good += ok; KN[n][a] = t; print("strand %d place %4d %-30s error %.2f (%.2f sigma), best of 20,000 orders %.2f: %s" % (n, a, t.decode(), e, e / S[n]["sg"], o.min(), "PASS" if ok else "FAIL"))
for n, a in ((25, 891), (25, 3116)):
    y = again(n, {}, [(a, a + 32)])[a:a + 32]; G = [t for t in D[32][0] if re.fullmatch(rb"[0-9A-F]{32}", t)]; G = list(set(G) | set(m for p in q for m in re.findall(rb"(?<![0-9A-F])[0-9A-F]{32}(?![0-9A-F])", bytes(p[1])))); C = np.array([list(t) for t in G], float); e = err(y, C); o = np.argsort(e); I = g.choice(np.array(list(b"0123456789ABCDEF")), C.shape); print("box number at %d, solved without knowing it: %s error %.2f, next public %.2f, best of %d invented %.2f, backwards %.2f" % (a, G[o[0]].decode(), e[o[0]], e[o[1]], len(I), err(y, I).min(), err(y[::-1], C).min()))
V = set()
def eat(x):
    if isinstance(x, bytes): x = x.decode("latin1")
    if isinstance(x, str): V.update(p for p in ([x] if len(x) <= 60 else re.findall(r"[ -~]{4,60}", x)) if not re.search(r"[/\\:@]", p))
    elif isinstance(x, dict): [(eat(a), eat(b)) for a, b in x.items()]
    elif isinstance(x, (list, tuple, set, frozenset)): [eat(a) for a in x]
eat(pickle.load(open(sys.argv[9], "rb"))); V |= {t.decode() for t in NM}
for l in open(sys.argv[10]): V |= {p.split("/")[-1].rsplit(".", 1)[0] for _, p in json.loads(l)["files"]}
W = sorted(t for t in V if len(t) == 13 and all(31 < ord(c) < 127 for c in t) and re.search("[A-Za-z]{3}", t)); C = np.array([list(t.encode()) for t in W], float); pickle.dump(sorted(V), open(sys.argv[6] + ".vocab", "wb"))
y = again(64, KN[64], [])[127:140]; e = err(y, C); o = np.argsort(e); sg = S[64]["sg"]; nx = next(e[j] for j in o[1:] if (C[j] != C[o[0]]).sum() >= 2); od = err(y, np.array([g.permutation(C[o[0]]) for _ in range(20000)])).min(); ok = e[o[0]] < 1.4 * sg and nx > 1.4 * e[o[0]] and od > e[o[0]]
print("VARIABLE'S NAME, 13 letters: %d public names; best error %.2f (%.2f sigma), next %.2f, orders %.2f: %s" % (len(W), e[o[0]], e[o[0]] / sg, nx, od, "NAMED " + W[o[0]] if ok else "not named")); print("  controls: shuffled lists, best errors", [round(float(err(y, g.permuted(C, axis=1)).min()), 2) for _ in range(20)], "backwards %.2f" % err(y[::-1], C).min()); pickle.dump(y, open(sys.argv[6] + ".y13", "wb"))
