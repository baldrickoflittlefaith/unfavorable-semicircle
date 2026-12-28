"""Check 1: one free rule between a triangle and the one k later.   lags.py NAME T KMAX [chance lists of each kind]   Works on the middles of the triangles."""
import sys, numpy as np, numba as nb; from data import *
@nb.njit
def solve4(A, B):
    n = 4; A = A.copy(); B = B.copy()
    for i in range(n): A[i, i] += 1e-6
    for i in range(n):
        for j in range(i + 1, n):
            f = A[j, i] / A[i, i]
            for c in range(i, n): A[j, c] -= f * A[i, c]
            for c in range(3): B[j, c] -= f * B[i, c]
    X = np.zeros((4, 3))
    for i in range(n - 1, -1, -1):
        for c in range(3):
            s = B[i, c]
            for j in range(i + 1, n): s -= A[i, j] * X[j, c]
            X[i, c] = s / A[i, i]
    return X
@nb.njit
def one(P, k, t, half, lo, hi):
    """half 0: first / second half of the pairs; 1: odd / even blocks of 64. -> share within t on the pairs not learned, the same with no change, M"""
    n = hi - lo - k; w = np.ones(n, nb.boolean); learn = np.empty(n, nb.boolean); M = np.zeros((4, 3))
    for i in range(n): learn[i] = (i < n // 2) if half == 0 else ((i // 64) % 2 == 0)
    cuts = (40., 25., 15., 10., 3 * t, 2 * t, 2 * t, 0.); q = np.empty(4); q[3] = 1; R = N = m = 0
    for cut in cuts:
        A = np.zeros((4, 4)); B = np.zeros((4, 3)); u = 0
        for i in range(n):
            if learn[i] and w[i]:
                q[0] = P[lo + i, 0]; q[1] = P[lo + i, 1]; q[2] = P[lo + i, 2]; u += 1
                for a in range(4):
                    for b in range(4): A[a, b] += q[a] * q[b]
                    for b in range(3): B[a, b] += q[a] * P[lo + i + k, b]
        if u >= 12: M = solve4(A, B)
        for i in range(n):
            d = e = 0.
            for b in range(3): z = P[lo + i, 0] * M[0, b] + P[lo + i, 1] * M[1, b] + P[lo + i, 2] * M[2, b] + M[3, b] - P[lo + i + k, b]; d += z * z; z = P[lo + i, b] - P[lo + i + k, b]; e += z * z
            w[i] = d < cut * cut
            if cut == 0 and not learn[i]: m += 1; R += d < t * t; N += e < t * t
    return R / max(m, 1), N / max(m, 1), M
@nb.njit
def sweep(P, K, t, half, lo, hi):
    o = np.zeros((K + 1, 2))
    for k in range(1, K + 1): r = one(P, k, t, half, lo, hi); o[k, 0] = r[0]; o[k, 1] = r[1]
    return o
def peaks(s, w): K = len(s); k = np.arange(1, K); lo = np.where(k - w >= 1, s[np.maximum(k - w, 1)], s[np.minimum(k + w, K - 1)]); hi = np.where(k + w < K, s[np.minimum(k + w, K - 1)], lo); return np.r_[0, s[k] - np.maximum(lo, hi)]
def best(o): return [x for w in (1, 12) for x in (peaks(o[:, 0], w).max(), peaks(o[:, 1], w).max())]        # E1 rule, E1 no change, E12 rule, E12 no change
def parts(n, K, q): e = np.linspace(0, n, q + 1).astype(int); return [(int(a), int(b), min(K, int(b - a) // 2 - 1)) for a, b in zip(e[:-1], e[1:])]
if __name__ == "__main__":
    name, t, K = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); C = int(sys.argv[4]) if len(sys.argv) > 4 else 0; T = load(name); P = T.mean(1) - T.mean((0, 1)); r = np.random.default_rng(3); K = min(K, len(P) - (1000 if name != "locus" else 14000))
    print(f"== {name}: {len(P)} triangles, spread {P.std(0).round(1)}, t {t}, lags 1 to {K}", flush=True); setups = [("first/second half", 0, [(0, len(P), K)]), ("odd/even blocks", 1, [(0, len(P), K)]), ("quarters, odd/even", 1, parts(len(P), K, 4))]
    lim = {}
    if C:
        for nm, h, ps in setups:
            b = np.array([best(sweep(runs(P, m, r), k, t, h, a, z)) for m in (64, 16) for _ in range(C) for a, z, k in ps]); lim[nm] = b.max(0); print(f"  chance, {nm}: {len(b)} sweeps, best E1 rule, E1 none, E12 rule, E12 none: highest {b.max(0).round(3)}, middle {np.median(b, 0).round(3)}", flush=True)
    for nm, h, ps in setups:
        for a, z, k in ps:
            o = sweep(P, k, t, h, a, z); E = [peaks(o[:, c], w) for w in (1, 12) for c in (0, 1)]; print(f"  {nm}, triangles {a}-{z}: R at 1-4 {o[1:5,0].round(2)}, N {o[1:5,1].round(2)}; middle R {np.median(o[1:,0]):.3f} N {np.median(o[1:,1]):.3f}")
            for e, c in zip(E, ("E1 rule", "E1 none", "E12 rule", "E12 none")): j = np.argsort(-e)[:5]; print(f"     {c:9s}", "  ".join(f"k {i}: {e[i]:.3f} (R {o[i,0]:.2f} N {o[i,1]:.2f})" for i in j))
            j = int(np.argmax(np.where(o[:, 0] - o[:, 1] >= .1, np.maximum(E[0], E[2]), -1))); M = one(P, j, t, h, a, z)[2][:3].T; g = np.linalg.svd(M)[1]; print(f"     best with R - N at least 0.10: k {j}, E1 {E[0][j]:.3f} E12 {E[2][j]:.3f}, R {o[j,0]:.2f} N {o[j,1]:.2f}; sizes {g.round(3)}, turned over {np.linalg.det(M)<0}, turn {np.degrees(np.arccos(np.clip((np.trace(M/np.cbrt(abs(np.linalg.det(M))+1e-9)*np.sign(np.linalg.det(M)))-1)/2,-1,1))):.1f}", flush=True)
