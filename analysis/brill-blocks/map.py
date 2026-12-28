"""The map: most likely source place of every block from the library alone; then the test on equal blocks.   PY map.py WORK > map.txt ; map.tsv"""
from common import *
ms = np.load(W + "ms.npy"); NM = len(ms); JUMP = 25.
def evidence(side):
    E = []
    for nm in "ab": E.append(np.load(W + f"S{nm}{side}.npy").astype("f4"))
    E = np.stack(E)                                    # class, direction, block, place
    s = np.sqrt((E ** 2).mean((0, 1, 3)))[None, None, :, None]; return np.minimum(np.where(E > 0, E ** 2 / (2 * s ** 2), 0), 12) - .5, E
def way(V):
    """V[class, direction, k, m]; states: (class, direction, m) and unknown. returns list of (class, dir, m) or None"""
    n = V.shape[2]; S = V[:, :, 0].copy(); U = 0.; back = []
    for k in range(1, n):
        best = S.max(); at = int(S.argmax()); src, arg = (best, at) if best >= U else (U, -1)
        T = np.full_like(S, -1e9); T[:, 0, 1:] = S[:, 0, :-1]; T[:, 1, :-1] = S[:, 1, 1:]; j = src - JUMP; stay = T >= j
        back.append((stay, arg, src if False else (arg if src - 0 > U else -1))); U2 = max(U, best); S = np.where(stay, T, j) + V[:, :, k]; U = U2
    cur = int(S.argmax()) if S.max() > U else -1; out = [cur]
    for k in range(n - 1, 0, -1):
        stay, arg, ua = back[k - 1]
        if cur < 0: cur = ua
        else:
            c_, d, m = np.unravel_index(cur, S.shape)
            cur = int(np.ravel_multi_index((c_, d, m - 1 if d == 0 else m + 1), S.shape)) if stay[c_, d, m] else arg
        out.append(cur)
    return [None if q < 0 else tuple(int(v) for v in np.unravel_index(q, S.shape)) for q in out[::-1]]
if __name__ == "__main__":
    M = {}
    for side in (1, 0):
        V, E = evidence(side); w = way(V); M[side] = w, V, E
        run = []; 
        for k, q in enumerate(w):
            if q is None: continue
            line = (q[0], q[1], ms[q[2]] - (k if q[1] == 0 else -k)); 
            if run and run[-1][0] == line and run[-1][2] == k - 1: run[-1][2] = k
            else: run.append([line, k, k])
        print("RL"[1 - side] if side else "L", "placed", sum(q is not None for q in w), "in", len(run), "runs")
        for l, a, b in run:
            z = [E[w[k][0], w[k][1], k, w[k][2]] for k in range(a, b + 1)]; e = [V[w[k][0], w[k][1], k, w[k][2]] for k in range(a, b + 1)]
            print(f"   {a}-{b} ({b - a + 1}) {'+-'[l[1]]} source {ms[w[a][2]] + .9104 * l[0]:.2f} to {ms[w[b][2]] + .9104 * l[0]:.2f}, evidence {sum(e):.0f}, likeness {np.mean(z):.2f}, blocks with evidence over 3: {np.mean(np.array(e) > 3):.0%}")
    with open(H + "/map.tsv", "w") as f:
        print("k R_source R_dir R_likeness R_evidence L_source L_dir L_likeness L_evidence", file=f)
        for k in range(NB):
            r = []
            for side in (1, 0):
                w, V, E = M[side]; q = w[k]; r += ["-", "-", "-", "-"] if q is None else [f"{ms[q[2]] + .9104 * q[0]:.4f}", "+-"[q[1]], f"{E[q[0], q[1], k, q[2]]:.3f}", f"{V[q[0], q[1], k, q[2]]:.1f}"]
            print(k, *r, file=f)
