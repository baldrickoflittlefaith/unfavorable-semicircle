"""Check 2: does TARGET follow SOURCE's order, at any place, speed and direction, after one linear colour change per window?
nice python -B analysis/cullet-moth/search.py TARGET SOURCE [curved]   (needs CM_WORK)
Prints the best windows and saves all of them to CM_WORK/s_TARGET_SOURCE.npy: length, window, b, a, R2."""
from base import *; from scipy import fft as F; import time
def steps(n):
    """One colour per held colour."""
    if n == "MOTH": return moth_uv()[::3]
    X = target(n)
    if n == "CULLET": return hold(load([ONE + "/cullet.rgb"]), 6)
    if n == "STEM": return hold(load([ONE + "/stem.rgb"]), 6)
    if n == "DUAL": return hold(target(n), 6)
    if n == "LOCUS": return X[:2500000]
    if n == "MOTH20": return X[: len(X) // 3 * 3].reshape(-1, 3, 3).mean(1)
    return X
def hold(P, q):
    """Average each group of q frames; the group starts where the big steps fall."""
    d = np.abs(np.diff(P, axis=0)).max(1); k = np.bincount(np.flatnonzero(d > 15) % q, minlength=q).argmax() + 1; k %= q; m = (len(P) - k) // q
    return P[k:k + m * q].reshape(m, q, 3).mean(1)
def shrink(X, q): return X[: len(X) // q * q].reshape(-1, q, X.shape[1]).mean(1).astype(np.float32)
def scan(S, X, grid, L, q, curved=False):
    """S source (n, 2), X target colours; 16 windows of L colours; both averaged over q first. R2 of a least-squares fit of the window's
    red, green, blue on the source's columns and a constant, at every place, by FFT."""
    s, x = shrink(S, q), shrink(X, q); l = L // q; w0 = np.linspace(0, len(x) - l, 16).astype(int)
    if curved: s = np.c_[s, s[:, 0] ** 2, s[:, 1] ** 2, s[:, 0] * s[:, 1]]
    s = s - s.mean(0); p = s.shape[1]; n = len(s); N = F.next_fast_len(n + 8 * l + 8, real=True); FS = F.rfft(s.T, N, workers=2)
    c1 = np.r_[np.zeros((1, p)), np.cumsum(s, 0, dtype="f8")]; PQ = [(i, j) for i in range(p) for j in range(i, p)]; c2 = np.r_[np.zeros((1, len(PQ))), np.cumsum(np.stack([s[:, i] * s[:, j] for i, j in PQ], 1), 0, dtype="f8")]; out = []
    for b in grid:
        m = int(round(l * abs(b)))
        if m < 12 or m >= n: continue
        mu = (c1[m:] - c1[:-m]) / m; G = (c2[m:] - c2[:-m]) / m; ok = len(mu); G = [G[:, g] - mu[:, i] * mu[:, j] + (1e-3 if i == j else 0) for g, (i, j) in enumerate(PQ)]
        if p == 2: det = G[0] * G[2] - G[1] ** 2; I = {(0, 0): G[2] / det, (0, 1): -2 * G[1] / det, (1, 1): G[0] / det}
        else:
            M = np.zeros((ok, p, p), np.float32)
            for g, (i, j) in enumerate(PQ): M[:, i, j] = M[:, j, i] = G[g]
            M = np.linalg.inv(M); I = {(i, j): M[:, i, j] * (1 if i == j else 2) for i, j in PQ}
        I = {k: v.astype(np.float32) for k, v in I.items()}; t = (np.arange(m) + .5) / m * l - .5
        for w, a0 in enumerate(w0):
            y = np.stack([np.interp(t, np.arange(l), x[a0:a0 + l, c]) for c in range(3)]); y = y - y.mean(1, keepdims=True); v = (y ** 2).mean(1).sum()
            if v < 1e-6: continue
            FT = np.conj(F.rfft(y[:, ::-1 if b < 0 else 1].astype(np.float32).copy(), N, workers=2)); K = F.irfft(FS[:, None] * FT[None], N, workers=2)[:, :, :ok] / m
            r = sum(I[i, j] * np.einsum("ca,ca->a", K[i], K[j]) for i, j in PQ) / v; a = int(r.argmax()); out.append((L, w, b, a * q, float(r[a])))
    return out
GRID = sorted(set(np.round(np.exp(np.arange(np.log(.25), np.log(8), .03)), 4)) | {1 / 3, .5, 5 / 6, 1., 1.2, 2., 3.}); EXACT = [1 / 3, .5, 5 / 6, 1., 1.2, 2., 3.]
if __name__ == "__main__":
    tn, sn = sys.argv[1:3]; cv = len(sys.argv) > 3; X = steps(tn); S = steps(sn); S = S if sn == "MOTH" else pca2(S); g = EXACT if cv else GRID; g = [*g, *[-b for b in g]]; t0 = time.time()
    R = ([] if cv else scan(S, X, g, 5430, 12)) + scan(S, X, g, 820, 4, cv); R = np.array(R); np.save(TMP + f"/s_{tn}_{sn}{'_cv' if cv else ''}.npy", R)
    print(f"{tn} in {sn}{' curved' if cv else ''}: {len(X)} colours, {len(S)} source steps, {time.time() - t0:.0f} s")
    for L in (5430, 820):
        Q = R[R[:, 0] == L]
        if not len(Q): continue
        B = np.array([Q[Q[:, 1] == w][Q[Q[:, 1] == w][:, 4].argmax()] for w in range(16) if (Q[:, 1] == w).any()])
        print("  windows of %d: best R2 %.3f, median window %.3f | (window, b, a, R2) %s" % (L, B[:, 4].max(), np.median(B[:, 4]), [(int(w), round(b, 3), int(a), round(r, 3)) for _, w, b, a, r in B]), flush=True)
