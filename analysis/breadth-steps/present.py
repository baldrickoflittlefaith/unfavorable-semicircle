"""The turned corners that are present, part 1 (start mesh of 177 corners) and far copies; C6 on part 1; do the two copies of one corner agree?   PYTHON -B analysis/breadth-steps/present.py BP BS > analysis/breadth-steps/present.txt   Leaves BS/present.npz: state (step Y, step Z, corner, copy): 0 not seen, 1 near sphere, 2 far sphere"""
import numpy as np, sys; BP, BS = sys.argv[1:3]; sys.path[:0] = ["analysis/breadth-steps"]; import path as P
z = np.load(BS + "/old_cube.npz"); nz = lambda v: v / np.linalg.norm(v, axis=1)[:, None]; v, e = nz(z["2.74v"]), z["2.74e"]; p2 = np.load(BS + "/path2.npz"); ok = np.load(BS + "/start.npz")["ok"]; S = P.slots(e); order = np.concatenate([S[n][0] for n in ("Y", "own0", "Z", "own")]); A = [np.concatenate([S[n][1][h] for n in ("Y", "own0", "Z", "own")]) for h in range(3)]; B = [np.concatenate([S[n][2][h] for n in ("Y", "own0", "Z", "own")]) for h in range(3)]; u = np.argsort(order); order = order[u]; A = [x[u] for x in A]; B = [x[u] for x in B]
B0, C0 = 18464, 18464 + 98816; n0 = B0; NE = 394240; st = np.zeros((16, 16, 386, 2), int); bad = 0; there = np.zeros((NE, 2), bool); votes = {}
for cp, tag, cut in ((0, "2.74", 14), (1, "far2.74", 68)):
    Q = P.places(v=v if cp == 0 else -v)
    for i, s in zip(p2[tag + "i"], p2[tag + "s"]):
        w = s - n0; assert order[w] == s; a, b = tuple(int(x[w]) for x in A), tuple(int(x[w]) for x in B)
        if not (ok[a[2]] and ok[b[2]]): continue
        there[s, cp] = True; r, F = P.r[i], P.F[i]; d = lambda p, q: ((Q[a] * r[p] - F[p]) ** 2).sum() + ((Q[b] * r[q] - F[q]) ** 2).sum(); g = (0, 1) if d(0, 1) <= d(1, 0) else (1, 0)
        for c, h in ((a, g[0]), (b, g[1])): votes.setdefault((cp,) + c, []).append((int(r[h] > cut) + 1, int(s)))
for k, x in votes.items(): t = [a for a, _ in x]; st[k[1], k[2], k[3], k[0]] = 1 + int(np.mean(t) > 1.5)
for cp in (0, 1):
    m = [x for k, x in votes.items() if k[0] == cp and len(x) > 1]; print("copy", cp + 1, ": turned corners seen", sum(k[0] == cp for k in votes), "; in 2 or more edges", len(m), "of one sphere only %.3f" % np.mean([len(set(a for a, _ in x)) == 1 for x in m]))
    n = {t: [0, 0] for t in ("Y", "own", "Z")}
    for nm in ("own0", "own", "Z", "Y"):
        s, a, b = S[nm]; keep = ok[a[2]] & ok[b[2]] & (a[0] >= 7) & (b[0] >= 7) if nm == "Y" else ok[a[2]] & ok[b[2]]
        if cp: iso = np.isin(a[2], [15, 36, 80, 93, 116, 141, 148, 150, 155, 158, 180, 199, 200, 304, 309, 374, 381]); keep = keep & iso & (nm in "YZ")
        for w in np.flatnonzero(keep):
            f = [any(q != s[w] for _, q in votes.get((cp,) + tuple(int(x[w]) for x in X), ())) for X in (a, b)]
            if all(f): t = nm[:3]; n[t][0] += 1; n[t][1] += there[s[w], cp]
        print("   ", nm, "share of possible edges there %.3f" % there[s[keep], cp].mean() if keep.any() else "")
    print("   C6 both corners known from other edges:", {t: "%d of %d = %.3f" % (x[1], x[0], x[1] / max(1, x[0])) for t, x in n.items()})
iso = np.array([15, 36, 80, 93, 116, 141, 148, 150, 155, 158, 180, 199, 200, 304, 309, 374, 381]); a, b = st[1:, :, iso, 0].ravel(), st[1:, :, iso, 1].ravel(); print("isolated corners, first copy (rows: not seen, 10.5, 18) against second copy (not seen, 49.5, 86.8):", np.array([[((a == i) & (b == j)).sum() for j in range(3)] for i in range(3)]).tolist())
np.savez(BS + "/present.npz", st=st, there=there)
