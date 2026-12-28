"""Part 4: which corner each of the six frames of a group is. Part 3: do the seven large squares turn with the shape? And the units of 416.   nice PYTHON -B analysis/stem-blender/corners.py WORK > analysis/stem-blender/corners.txt"""
import sys, itertools; sys.path.insert(0, "analysis/stem-blender"); from pooled import *
G = groups(); d = np.abs(np.diff(G, axis=1)).max(2) == 0; print("neighbouring frames of a group exactly the same colour (1-2, 2-3, 3-4, 4-5, 5-6):", d.mean(0).round(3), " 6 with 1:", round(float((G[:, 0] == G[:, 5]).all(1).mean()), 3), " last with first of the next group:", round(float((G[:-1, 5] == G[1:, 0]).all(1).mean()), 3))
Q = subdivide(*PLANE, 5); B = Q.mean(1); O = Q - B[:, None]                                    # corners about the middle
for side, nm in ((0, "first 1,024"), (1024, "second 1,024")):
    acc = {}; 
    for k in "ABDEF":
        for r in range(3):
            a = r * R + S[k] + side; x = G[a:a + 1024]; f, t = turn(x.mean(1), B); o = (O @ t["r"]) * t["k"]; y = x - x.mean(1, keepdims=True)
            for fr in range(6):
                for c in range(4): acc.setdefault((fr, c), []).append((y[:, fr] * o[:, c]).sum() / (o[:, c] ** 2).sum())
    m = np.array([[np.mean(acc[f_, c]) for c in range(4)] for f_ in range(6)]); s = np.array([[np.std(acc[f_, c]) / 15 ** .5 for c in range(4)] for f_ in range(6)]); print(f"\n{nm}: how much of corner 1 2 3 4 of the 2.78 list is in each frame (1 = that corner, -1 = the opposite one)"); [print(f"   frame {i+1}", m[i].round(2).tolist(), "+-", s[i].max().round(2), "-> corner", int(m[i].argmax()) + 1) for i in range(6)]
    T = []
    for c in range(4):
        for w in (1, -1): q = [c, (c + w) % 4, (c + 2) % 4, (c + 2) % 4, (c + 3 * w) % 4, c]; v = np.array([[acc[i, q[i]][n] for i in range(6)] for n in range(15)]).mean(1); T.append((v.mean(), v.std(ddof=1) / 15 ** .5, [int(i) + 1 for i in q], v))
    T.sort(key=lambda t: -t[0]); z = T[0][3] - T[1][3]; print("   best order", T[0][2], round(T[0][0], 3), " next", T[1][2], round(T[1][0], 3), f" apart by {z.mean()/(z.std(ddof=1)/15**.5):.1f} standard errors over 15 pieces")
C = rounds(); print("\nSEVEN SQUARES, turned back with the shape's own turn: distance of corners from round 1, levels:", [[round(float(np.linalg.norm(C[r, i] - C[0, i], axis=1).mean()), 1) for i in range(7)] for r in (1, 2, 3)])
q = C[0, :7]; print("sides, levels:", np.linalg.norm(q - np.roll(q, -1, 1), axis=2).mean(1).round(1).tolist())
A = AV[25727:25727 + 8 * 416].reshape(8, 416, 3); e = lambda a, b: turn(a, b)[0](b); print("\nUNITS OF 416 from 25727: share explained by a turn, shift, scale of unit i onto unit j:"); [print("  ", [round(float(1 - ((e(A[i], A[j]) - A[i]) ** 2).sum() / ((A[i] - A[i].mean(0)) ** 2).sum()), 2) for j in range(8)]) for i in range(8)]
