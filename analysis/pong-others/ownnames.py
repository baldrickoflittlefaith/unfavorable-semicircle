"""ownnames.py PATHLIST NT.pkl OUT.txt : test 2 of CHECKS.txt. Prints only names of the public tutorial, and "LPaddle Speed" from HULL."""
import sys, collections, pickle, numpy as np
sys.path.insert(0, "analysis/pong-others"); import lib
rng = np.random.default_rng(3); pub = collections.Counter(); P = {}; pongs = {}; seen = set()
for f in open(sys.argv[1]):
    f = f.rstrip("\n")
    if f.endswith((".n", ".py", ".npy", ".log", ".txt", ".pkl")): continue
    try: b = open(f, "rb").read(400000)
    except OSError: continue
    r = lib.names(b)
    if not r or not r[2] or tuple(r[1]) in seen: continue
    seen.add(tuple(r[1])); tut = "/hull-source/ay/" in f; pong = tut or "/hull-source/pk/" in f or "pong" in f.lower().split("/")[-1]
    if tut: pongs[f.split("/")[-1][9:]] = r[1]
    elif not pong: pub.update(set(r[1])); P[f] = r
TP = set(w for N in pongs.values() for w in N); proj = lambda N: [w for w in N if 5 <= len(w) <= 60 and all(32 <= ord(x) < 127 for x in w) and w[0] != "/"]
# names of the public tutorial that also stand, by chance, in a file of an unrelated held copy of it are taken out by the count
by = collections.defaultdict(list)
for w in pub:
    if 0 < len(w) <= 100 and all(32 <= ord(x) < 127 for x in w): by[len(w)].append(w)
def read(c, S, T, L, w, known):
    """best place for w: (places allowed, misfit, better public names, better shuffles, slot)"""
    best = None; low = w.lower()
    for i, (p, l, _) in enumerate(T):
        if l != L: continue
        a = [k for q, k in known if q < p][-3:]; z = [k for q, k in known if q > p][:3]     # neighbours: two of three known names must agree with the alphabet
        if sum(k <= low for k in a) < min(2, len(a)) or sum(k >= low for k in z) < min(2, len(z)): continue
        r = lib.misfits(c, S, p, L, [w])[0]
        if best is None or r < best[0]: best = (r, i)
    if best is None: return None
    p = T[best[1]][0]; V = by[L]; a = [k for q, k in known if q < p][-3:]; z = [k for q, k in known if q > p][:3]
    v = lib.misfits(c, S, p, L, V) if V else np.array([99.]); W = ["".join(rng.permutation(list(w))) for _ in range(2000)]; s = lib.misfits(c, S, p, L, W)
    return best[0], int((v <= best[0]).sum()), len(V), int(((s <= best[0]) & (np.array(W) != w)).sum()), best[1], v.min(), [V[i] for i in np.argsort(v)[:1]]
own = {f: [w for w in proj(N) if pub[w] == 0] for f, N in pongs.items()}
O = open(sys.argv[3], "w"); BEST = {"809259": "BP_Ball.uasset", "150399": "BP_Paddle_L.uasset", "176309": "BP_HorizontalBoundry.uasset", "990284": "BP_PongHUD.uasset", "719594": "P1_Main.umap"}
# controls: files of 4.7 with own names of their own project
cnt1 = {f: [w for w in proj(r[1]) if pub[w] == 1] for f, r in P.items() if r[0] == 434}; ctrl = [f for f in cnt1 if len(cnt1[f]) >= 10]; rng.shuffle(ctrl); ctrl = ctrl[:200]
for c in lib.CL:
    S = lib.noise(c); T = lib.slots(c); known = []
    for p, L, w in T:                                                                      # neighbours = sure names of the engine
        if w and pub[w] >= 30: known.append((p, w.lower()))
    O.write("\n%s\n" % c); tot = {}
    for f in pongs:
        n = 0; lines = []
        for w in own[f]:
            r = read(c, S, T, len(w), w, known)
            if r: ok = r[1] == 0 and r[3] == 0; n += ok; lines.append((ok, w, r))
        tot[f] = (n, len(own[f]))
        if f == BEST[c]:
            for ok, w, r in lines: O.write("   %-5s %-52s misfit %5.1f  public names of this length that fit better %4d of %5d (best %.1f)  other orders %4d of 2,000\n" % ("READ" if ok else "", w, r[0], r[1], r[2], r[5], r[3]))
            O.write("   own names without a free place of their length and letter: %d of %d\n" % (len(own[f])-len(lines), len(own[f])))
    O.write("   READ, by file of the tutorial: "+", ".join("%s %d/%d" % (f.split(".")[0], *t) for f, t in sorted(tot.items(), key=lambda z: -z[1][0]) if t[1])+"\n")
    m = max(5, len(own[BEST[c]])); C = []
    for f in ctrl:
        q = cnt1[f][:]; rng.shuffle(q); n = 0
        for w in q[:m]:
            pub_w = by[len(w)]; r = read(c, S, T, len(w), w, known)
            if r and r[1] <= 1 and r[3] == 0 and (r[6] == [w] or r[1] == 0): n += 1
        C.append(n)
    C = np.array(C); O.write("   CONTROL, own names of %d files of other projects, at most %d each: READ 0 in %d, 1 in %d, more in %d (highest %d)\n" % (len(C), m, (C == 0).sum(), (C == 1).sum(), (C > 1).sum(), C.max())); O.flush()
    if c == "150399":
        for w in ("LPaddle Speed", "LPaddleSpeed", "AI Paddle Speed", "RPaddle Speed"):
            r = read(c, S, T, len(w), w, known); O.write("   from HULL or like it: %-16s %s\n" % (w, "no place" if not r else "misfit %.1f, byte %d; public names that fit better %d of %d (best %.1f); other orders %d of 2,000" % (r[0], T[r[4]][0], r[1], r[2], r[5], r[3])))
