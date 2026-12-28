"""nametable.py PATHLIST OUT.pkl OUT.txt : test 1 of CHECKS.txt."""
import sys, collections, pickle, hashlib, numpy as np, bisect
sys.path.insert(0, "analysis/pong-others"); import lib
F = {}; seen = {}
for f in open(sys.argv[1]):
    f = f.rstrip("\n")
    if f.endswith((".n", ".py", ".npy", ".log", ".txt", ".pkl")): continue
    try: b = open(f, "rb").read(400000)
    except OSError: continue
    r = lib.names(b)
    if not r or not r[2] or len(r[1]) < 60 or not 380 <= r[0] <= 510: continue
    h = hashlib.md5("\0".join(r[1]).encode("latin1", "replace")).hexdigest()
    if h in seen: F[seen[h]][2].append(f); continue
    seen[h] = f; F[f] = (r[0], r[1], [f])
print("files with a whole name table, all different:", len(F), flush=True)
by = collections.defaultdict(set)
for v, N, _ in F.values():
    for w in N:
        if 0 < len(w) <= 100 and all(32 <= ord(x) < 127 for x in w): by[len(w)].add(w)
by = {L: sorted(s) for L, s in by.items()}; out = open(sys.argv[3], "w"); keep = {}
for c in lib.CL:
    S = lib.noise(c); T = lib.slots(c); G = {}; fits = []; mis = []
    for i, (p, L, w) in enumerate(T):
        if L not in by: mis.append(None); continue
        r = lib.misfits(c, S, p, L, by[L]); mis.append(r)
        if w in by[L]: fits.append((p, r[by[L].index(w)]))
    P = np.array(fits); loc = lambda p: np.percentile(P[np.argsort(abs(P[:, 0]-p))[:31], 1], 95)
    for i, (p, L, w) in enumerate(T):
        if mis[i] is None: continue
        t = loc(p); u = np.median(mis[i]); 
        for j in np.flatnonzero(mis[i] <= t): G.setdefault(by[L][j], []).append((i, L*max(1e-3, u*u-mis[i][j]**2)/(t*t/2.7)))
    R = []
    for f, (v, N, al) in F.items():
        q = []                                                    # heaviest rising chain (Fenwick of maxima)
        tr = [(0., 0, None)]*(len(T)+1); 
        for a, w in enumerate(N):
            new = []
            for i, g in G.get(w, ()):
                best = (0., 0, None); k = i
                while k > 0: best = max(best, tr[k], key=lambda z: z[0]); k -= k & -k
                new.append((i, (best[0]+g, best[1]+1, (i, w, best[2]))))
            for i, z in new:
                k = i+1
                while k <= len(T):
                    if z[0] > tr[k][0]: tr[k] = z
                    k += k & -k
        z = (0., 0, None); k = len(T)
        while k > 0: z = max(z, tr[k], key=lambda y: y[0]); k -= k & -k
        R.append((2*z[1]/(len(T)+len(N)), z[1], len(N), z[0], v, f, al, z[2]))
    R.sort(key=lambda z: -z[0]); keep[c] = R[:40]
    out.write("%s: %d names in the sound\n" % (c, len(T)))
    for n, r in enumerate(R):
        tut = any("/hull-source/ay/" in a for a in r[6]); mx = any("maxmousee" in a for a in r[6])
        if n < 12 or tut or "/hull-source/pk/" in r[5]:
            if n < 12 or tut: out.write("  place %5d  score %.3f  %3d of %3d names  gain %6.0f  version %d  %s%s\n" % (n+1, r[0], r[1], r[2], r[3], r[4], "/".join((r[5].split("/")[-2:])), "  TUTORIAL" if tut else ""))
    out.flush()
pickle.dump(keep, open(sys.argv[2], "wb"))
