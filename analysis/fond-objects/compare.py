"""Part 2: FOND among the objects held here. Run from the project folder: python3 -B compare.py WORK OLD STEP PART PARTS
OLD holds slim-model/col.pkl, col.pkl.keep and dl2 (see analysis/slim-model/CHECKS.txt) and ps (analysis/point-source). STEP: cases, plain, deformed, half (objects of C); then fond. PART of PARTS shares the cases between processes."""
from find import *
import time, os, glob
W, OLD, STEP = sys.argv[1:4]; TWO = STEP.endswith("-two"); STEP = STEP.replace("-two", "")   # "-two": second method and new cases (CHECKS.txt)
CASES = W + ("/cases-three.pkl" if TWO else "/cases.pkl"); part, parts = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
KNOWN = "bunny dragon happy armadillo lucy suzanne nefertiti cow camel elephant lion hand head fandisk sphere cube torus cylinder plane beetle koala cheburashka igea horse teapot".split()   # models of (B) that the collection holds under another name, or used before
def usable(G): return 5000 <= G.sum() <= 21000
def cases(seed=2026):
    rng = np.random.default_rng(seed); out = []; old = {c["name"] for c in [*pickle.load(open(W + "/cases.pkl", "rb")), *[c for c in pickle.load(open(W + "/cases-two.pkl", "rb")) if c["kind"] == "held"]]} if TWO else set(); K = fresh(old) if TWO else pickle.load(open(OLD + "/slim-model/col.pkl.keep", "rb"))
    for i in rng.permutation(len(K)):
        q = K[i]() if TWO else K[i]
        if q is None: continue
        n, V, F = q; G = from_mesh(V, F, rng)
        if not usable(G): continue
        H = from_mesh(V, F, rng, rng.uniform(.6, 1.6, 3)); out.append(dict(kind="held", name=n, G=G, H=H)); print("held", n, G.sum(), flush=True)
        if len(out) == 20: break
    s = 20 if TWO else 0; k = 0
    while k < 10:
        f = arms(s); G = from_field(f, rng); s += 1
        if usable(G): A = rng.uniform(.6, 1.6, 3); H = from_field(lambda X: f(X / A), rng); out.append(dict(kind="arms", name=f"arms {s-1}", G=G, H=H)); k += 1; print("arms", s - 1, G.sum(), flush=True)
    names = {re_(l.split("\t")[1]) for l in open("analysis/slim-model/collection.tsv")} | {re_(x) for x in old} | {"suzanne"}; fs = sorted(glob.glob(OLD + "/slim-model/dl2/*/*/*")); k = 0; took = {re_(x) for x in old} if TWO else set()
    for i in rng.permutation(len(fs)):
        for n, V, F in models(fs[i]):
            if TWO and (any(w in re_(n) for w in KNOWN) or re_(n)[:5] in {x[:5] for x in names if x in took}): continue
            if V is None or re_(n) in names or len(F) < 4 or len(F) > 300000: continue
            G = from_mesh(V, F, rng)
            if not usable(G): continue
            out.append(dict(kind="other", name=n, G=G, H=from_mesh(V, F, rng, rng.uniform(.6, 1.6, 3)))); names.add(re_(n)); took.add(re_(n)); k += 1; print("other", n, G.sum(), flush=True)
        if k >= 10: break
    pickle.dump(out[:40], open(CASES, "wb"))
def fresh(old):
    "second method: every object of the two benchmarks that the collection uses, read from the archives when drawn; not those drawn before"
    z = {"psb_v1.zip": zipfile.ZipFile(glob.glob(OLD + "/slim-model/dl/princeton-psb/*/psb_v1.zip")[0]), "off.zip": zipfile.ZipFile(glob.glob(OLD + "/slim-model/dl/princeton-segeval/*/off.zip")[0])}; out = []
    def get(n, g):
        a, f = n.split("!")
        try: V, F = r_off(z[a].read(f)); return g + "/" + n, V, F
        except Exception: return None
    for l in open("analysis/slim-model/collection.tsv"):
        g, n, r = l.rstrip("\n").split("\t")[:3]
        if g.startswith("princeton") and r == "used" and g + "/" + n not in old: out.append(lambda n=n, g=g: get(n, g))
    return out
def re_(n): return "".join(c for c in n.split("/")[-1].split("!")[-1].rsplit(".", 1)[0].lower() if c.isalpha())
def collection(deformed):
    S = pickle.load(open(OLD + "/slim-model/col.pkl", "rb")); f = W + f"/numbers-{int(deformed)}.npy"
    if TWO: S += pickle.load(open(W + "/remeshed.pkl", "rb")); f = f.replace(".npy", "-two.npy")
    if not deformed: L = lambda m: m
    else:
        def L(m): G, n = even(grid(m).astype(bool)); return solid(G, n, m["name"], m["fill"])
    if not os.path.exists(f):
        N = np.full((len(S), 108), 1e3, np.float32)
        for i, m in enumerate(S):
            try: t = L(m); N[i] = numbers(grid(t), np.asarray(t["c"]) * t["n"] + (t["N"] - 1) / 2, t["vol"])
            except Exception: pass
        np.save(f + f".{os.getpid()}.npy", N); os.replace(f + f".{os.getpid()}.npy", f)
    return S, np.load(f), L
def target(G, deformed): return Body(even(G)[0]) if deformed else Body(G)
def line(kind, name, r, o, S, t):
    rk = [int(np.where(o == i)[0][0]) for i, m in enumerate(S) if m["name"] == name]; hit = r[0][0] >= .7 and r[0][0] - r[1][0] >= .05
    print(f"{kind}\t{name}\t{'first' if r[0][1] == name else 'not first'}\t{'HIT' if hit else '-'}\t{r[0][0]:.3f}\t{r[0][1]}\t{r[1][0]:.3f}\t{r[1][1]}\tplace in the first choice {min(rk) + 1 if rk else '-'}\t{t:.0f} s", flush=True)
def report(what, b, S, N, load, first, part=0, parts=1):
    "FOND against a list of solids: the best ten"
    if parts > 1: N = np.where(np.arange(len(N))[:, None] % parts == part, N, 1e6); first = first // parts
    r, o = search(b, S, N, load=load, first=first); print(f"FOND, {what}, first choice {first} of {len(S)}: {'HIT' if r[0][0] >= .7 and r[0][0] - r[1][0] >= .05 else 'no hit'}")
    for q in r[:10]: print(f"   {q[0]:.3f}  {q[1]}  ({S[q[2]].get('fill', '')}; longest side {q[3][2]:.1f} boxes)", flush=True)
def more():
    "(B): the models of dl2 and SLIM's surface, each in its forms"
    S = []; fs = sorted(glob.glob(OLD + "/slim-model/dl2/*/*/*"))
    for f in fs:
        for n, V, F in models(f):
            if V is not None and len(F) > 3 and len(F) < 400000: S += solids(n, V, F)
    X = np.loadtxt("analysis/slim-mesh/inside.csv", delimiter=",", skiprows=1, dtype=int); G = np.zeros(X.max(0) + 1, bool); G[tuple(X.T)] = 1; Z, n = centred(G); S.append(solid(Z, n, "SLIM's surface", "")); return S + [q for q in map(remeshed, S) if q]
if __name__ == "__main__":
    if STEP == "cases": cases(2028 if TWO else 2026); sys.exit()
    if STEP == "absent":       # seven models of (B) of which no name is in the collection, for gate 2
        t = open("analysis/slim-model/collection.tsv").read().lower(); rng = np.random.default_rng(7); C = [c for c in pickle.load(open(CASES, "rb")) if c["kind"] != "other" or c["name"].startswith(("penguin", "wingnut", "cat"))]; k = 0; took = {"penguin", "wingnut", "cat"}; fs = sorted(glob.glob(OLD + "/slim-model/dl2/*/*/*"))
        for i in rng.permutation(len(fs)):
            for n, V, F in models(fs[i]):
                w = "".join(c if c.isalpha() else " " for c in n.lower()).split()[0]
                if V is None or w in t or w in took or k == 7: continue
                G = from_mesh(V, F, rng)
                if usable(G): C.append(dict(kind="other", name=n, G=G, H=from_mesh(V, F, rng, rng.uniform(.6, 1.6, 3)))); took.add(w); k += 1; print("other", n, G.sum(), flush=True)
        pickle.dump(C, open(CASES, "wb")); print([c["name"] for c in C if c["kind"] == "other"]); sys.exit()
    if STEP == "remeshed":
        S = pickle.load(open(OLD + "/slim-model/col.pkl", "rb")); Q = [q for q in map(remeshed, S) if q]; pickle.dump(Q, open(W + "/remeshed.pkl", "wb")); print(len(Q), "of", len(S), "solids are changed by 3% or more"); sys.exit()
    if STEP in ("plain", "deformed"):
        d = STEP == "deformed"; S, N, load = collection(d); C = pickle.load(open(CASES, "rb"))
        for j in range(part, len(C), parts):
            if len(sys.argv) > 6 and j < int(sys.argv[6]): continue
            t = time.time(); c = C[j]; r, o = search(target(c["H" if d else "G"], d), S, N, load=load, first=600 if TWO else 700); line(c["kind"], c["name"], r, o, S, time.time() - t)
    if STEP == "half":
        S = []; f = W + "/numbers-half.npy"
        for s in ("made", "near", "shapes", "seeds-0", "seeds-1", "seeds-2", "seeds-3"):
            z = np.load(OLD + f"/ps/{s}.npz"); S += [dict(name="start %d %d selection %d" % tuple(r[:3]), row=r, b=b) for r, b in zip(z["row"], z["bits"])]
        def grid33(m): G = largest(np.unpackbits(m["b"], count=33**3).reshape((33,) * 3)); return centred(G) if G.any() else (G, 0)
        def load(m): G, n = grid33(m); return solid(G, n, m["name"]) if n > 6 else None
        if not os.path.exists(f):
            N = np.full((len(S), 108), 1e3, np.float32)
            for i in range(len(S)):
                m = load(S[i])
                if m: N[i] = numbers(grid(m), np.asarray(m["c"]) * m["n"] + (m["N"] - 1) / 2, m["vol"])
            np.save(f, N)
        N = np.load(f); print(len(S), "objects of", len({m["name"] for m in S}), "start shapes and selections;", int((N[:, 0] < 999).sum()), "used", flush=True); rng = np.random.default_rng(33); C = []
        for i in rng.permutation(len(S)):
            G, n = grid33(S[i])
            if n < 12: continue
            A = turn_any(rng) * (n / SIDE / 2); c = np.argwhere(G); c = (c.min(0) + c.max(0)) / 2; H = ND.affine_transform(ND.gaussian_filter(G.astype(np.float32), .5), A, offset=c - A @ (np.full(3, 64.) + rng.uniform(-1, 1, 3)), output_shape=(129,) * 3, order=1) > .5
            H = lossy(H, rng)
            if usable(H): C.append(dict(kind="held", name=S[i]["name"], G=H))
            if len(C) == 20: break
        C += [c for c in pickle.load(open(CASES, "rb")) if c["kind"] != "held"]
        if len(sys.argv) > 6: report("start objects of (C)", Body(fond()), S, N, load, len(S) if sys.argv[6] == "all" else 600); sys.exit()      # FOND, after the gate
        for j in range(part, len(C), parts): t = time.time(); c = C[j]; r, o = search(Body(c["G"]), S, N, load=load, first=600); line(c["kind"], c["name"], r, o, S, time.time() - t)
    if STEP == "fond":          # compare.py WORK OLD fond-two 0 1 plain|deformed|more FIRST: only after the gates
        w, first = sys.argv[6], int(sys.argv[7]); d = w == "deformed"; b = target(fond(), d)
        if w == "more": S = more(); N = np.array([numbers(grid(m), np.asarray(m["c"]) * m["n"] + (m["N"] - 1) / 2, m["vol"]) for m in S]); load = lambda m: m
        else: S, N, load = collection(d)
        report(w, b, S, N, load, min(first, len(S)), part, parts)
