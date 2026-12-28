"""UPRIGHT frame by frame: DELOCK's still made smaller, sharpened and cut off at black and white. python -B cut.py RAR WORK still ; marks: CHECKS.txt, test 1e."""
from sampling import *; from scipy.ndimage import correlate
LIM = (4, 251)


def cutfit(x, y, t, lam=3., rounds=12):
    "filter fitted on the pixels t; targets at a limit are moved out to the prediction when it lies beyond"
    Z = x[t]; m = Z.mean(0); Z = Z - m; G = np.linalg.solve(Z.T @ Z + lam * t.sum() * np.eye(x.shape[1]), Z.T); g = y[t].astype(float); hi, lo = g >= LIM[1], g <= LIM[0]
    for _ in range(rounds): b = g.mean(); q = Z @ (G @ (g - b)) + b; g = np.where(hi, np.maximum(255, q), np.where(lo, np.minimum(0, q), y[t]))
    return (x - m) @ (G @ (g - g.mean())) + g.mean()


def one_frame(f, w, whole, top=10):
    c = []
    for sy, sx in whole:
        F = np.roll(f, (sy, sx), (0, 1)); v = np.zeros((50, 50), bool); v[max(0, sy):50 + min(0, sy), max(0, sx):50 + min(0, sx)] = 1; v = v.ravel(); y = F.ravel(); ss = ((y[v] - y[v].mean()) ** 2).sum()
        for k in PRE[w]:
            o = np.zeros(2500)
            for h, (M, m) in enumerate(PRE[w][k]): t = gr != h; b = y[t].mean(); o[~t] = (X[w][k][~t] - m) @ (M @ (y[t] - b)) + b
            c.append((1 - ((y - o)[v] ** 2).sum() / ss, k, sy, sx, y, v, ss))
    c.sort(key=lambda q: -q[0]); best = (-9,)
    for e, k, sy, sx, y, v, ss in c[:top]:
        o = np.zeros(2500)
        for h in range(4): t = gr != h; o[~t] = cutfit(X[w][k], y, t & v)[~t]
        o = np.clip(o, 0, 255); q = 1 - ((y - o)[v] ** 2).sum() / ss
        if q > best[0]: best = (q, c[0][0], sy + ph[k[0]], sx + ph[k[1]], o.reshape(50, 50), y.reshape(50, 50), v.reshape(50, 50), k)
    return best


def go(V, s, name, st):
    R = {w: [] for w in WAYS}; r = []
    for f, q in zip(V[::st], s[::st]):
        a, b = np.round(q).astype(int); wh = [(a + i, b + j) for i in (-1, 0, 1) for j in (-1, 0, 1) if max(abs(a + i), abs(b + j)) <= 4]; r.append(r39(f.astype(float)))
        for w in WAYS: R[w].append(one_frame(f.astype(float), w, wh))
    r = np.array(r); print(f"{name} | itself 39 away {np.median(r):.3f}; at a limit {np.mean((V <= LIM[0]) | (V >= LIM[1])):.3f} of the pixels")
    for w in WAYS: e, l = [np.array([x[i] for x in R[w]]) for i in (0, 1)]; print(f"   {w}: explained with the cut {np.median(e):.3f}, without {np.median(l):.3f}; share of what 39 away allows {np.median(e / r):.3f}", flush=True)
    return R
if __name__ == "__main__":
    import pickle; R = {}
    for c, f in FS.items(): R[c] = go(frames(f)[ix], z["WebM_s"], c, 6)
    pickle.dump(R, open(W + "/cut.pkl", "wb")); full = np.zeros((362, 2)); full[ix] = z["WebM_s"]; full[ix[:-1] + 1] = z["WebM_s"][:-1]
    b = R["WebM"]["two neighbours"][0]; x = X["two neighbours"][b[7]]; y = b[5].ravel(); H = None
    A = z["WebM_A"].ravel(); h0, c0 = ridge(x, y); H = h0.reshape(7, 7) * 1.5; c1 = y.mean() - x.mean(0) @ (h0 * 1.5)
    V = np.array([np.clip(correlate(small("two neighbours", -a, -b_), H)[3:53, 3:53] + c1, 0, 255) for a, b_ in full]); V[132:165] = 130; go(packed(V, 36535, "p3")[ix], z["WebM_s"], "plant, two neighbours", 12)
