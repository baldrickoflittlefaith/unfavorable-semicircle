"""closed.py with the count in logarithms, so that no chain is lost for want of small numbers. Used for the shuffled list, on which closed.py breaks off. Run: python3 shuffled.py WORK/NAME FIRST LAST"""
import closed as cl
from closed import *
@nb.njit
def add(a, b):
    if a < b: a, b = b, a
    return a if a - b > 40 else a + np.log1p(np.exp(b - a))
@nb.njit
def count_log(P, mid, BOX, WIND, cor, V, N, own, O, n, H, sk, sf, wild, E, r2, ray, dev, no):
    K = len(P); T = len(cor); B = 2 * H + 1; X = -1e18; F = np.full((K + 1, B), X); post = np.zeros((K, 2)); num = np.full(K, -1, np.int32); sure = np.zeros(K, np.float32); L = np.empty(2); lo = mid - H; F[0, -lo[0]] = 0.; ln = np.log(no)
    for back in range(2):
        G = np.full(B, X)
        if back:
            if F[K, T - lo[K]] < -1e17: return post, num, sure, -2
            G[T - lo[K]] = 0.
        for q in range(K):
            k = K - 1 - q if back else q; d = lo[k + 1] - lo[k]; l0 = np.log(1 - P[k, 0] - P[k, 1]); la, lb = np.log(P[k, 0]), np.log(P[k, 1]); lab = np.log(P[k, 0] + P[k, 1]); Q = np.full(B, X); o0 = o1 = tot = best = X
            for b in range(B):
                a = F[k, b]
                if a < -1e17: continue
                i = lo[k] + b; c = b - d; stay = 0 <= c < B; go = i < T and 0 <= c + 1 < B
                if back:
                    if stay and G[c] > -1e17: Q[b] = l0 + G[c]; tot = add(tot, a + Q[b])
                    if not go or G[c + 1] < -1e17: continue
                elif stay: F[k + 1, c] = add(F[k + 1, c], a + l0)
                if not go: continue
                if far(E[k], r2[k], ray[i], dev[i]): x, y = la + ln[i], lb + ln[i]
                else: like(k, i, BOX, WIND, cor, V, N, own, O, n, sk, sf, wild, L); x, y = la + L[0], lb + L[1]
                if back: x += G[c + 1]; y += G[c + 1]; xy = add(x, y); Q[b] = add(Q[b], xy); o0 = add(o0, a + x); o1 = add(o1, a + y); \
                    num[k], best = (i, a + xy) if a + xy > best else (num[k], best)
                else: F[k + 1, c + 1] = add(F[k + 1, c + 1], a + add(x, y))
            if back:
                z = add(tot, add(o0, o1)); post[k, 0] = np.exp(o0 - z); post[k, 1] = np.exp(o1 - z); sure[k] = np.exp(best - z); G = Q
                m = G.max(); 
                for b in range(B): G[b] = G[b] - m if G[b] > -1e17 else X
            else:
                m = F[k + 1].max()
                for b in range(B): F[k + 1, b] = F[k + 1, b] - m if F[k + 1, b] > -1e17 else X
    return post, num, sure, -1
cl.count = count_log
if __name__ == "__main__":
    W = pathlib.Path(sys.argv[1]); l = np.load(W / "list.npz")
    for s in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
        own, wd, ins = cl.solve(l["c"], *start(W), s); np.savez_compressed(W / f"run-{s}.npz", own=own, wd=wd, inside=np.packbits(ins))
