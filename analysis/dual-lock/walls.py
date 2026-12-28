"""Second test in plan.txt: picture edges against the walls of a shape, seen along its blue axis (and, for comparison, along red and green).
python3 analysis/dual-lock/walls.py OUT.tsv"""
import sys
from search import *
import pics
D2, N2, S2 = 100, 256, 40; SZ = .6 * 3 ** (np.arange(24) / 23); TN = np.arange(120) * 3.; W2 = np.r_[0:S2 + 1, N2 - S2:N2]; WAYS = ["plain", "root", "log"]


def wallmap(P, ax=2, d=D2, n=N2, sm=.8):
    a, b = [c for c in range(3) if c != ax]; w = max(np.ptp(np.percentile(P[:, c], [.1, 99.9])) for c in (a, b)); u, v = (P[:, c] - (P[:, c].min() + P[:, c].max()) / 2 for c in (a, b))
    k = np.unique(np.stack([(n / 2 - v * d / w).astype(int), (n / 2 + u * d / w).astype(int), P[:, ax].astype(int)], 1).clip(0, n - 1), axis=0); m = np.bincount(k[:, 0] * n + k[:, 1], minlength=n * n).reshape(n, n) * 1.
    return blur(np.sqrt(m), sm)


def edgeset(im, s=2.5): g = blur(im.mean(2), s); return [edges(f(g)) for f in (lambda x: x, np.sqrt, lambda x: np.log(x + 4))]


def turn(E, side, ang, mir, n, dx=0, dy=0, stretch=1., sk=0.):
    y, x = np.mgrid[:n, :n] + .5; x, y = (x - n / 2 - dx) * 250 / side, (y - n / 2 - dy) * 250 / side; a = np.radians(ang); u, v = x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a); u, v = u * stretch + sk * v, v / stretch
    if mir: u = -u
    u, v = u + 125, v + 125; M = (u >= 0) & (u < 249) & (v >= 0) & (v < 249); T = np.zeros((n, n), np.float32); i, j = v[M].astype(int), u[M].astype(int); fi, fj = v[M] - i, u[M] - j
    T[M] = (E[i, j] * (1 - fj) + E[i, j + 1] * fj) * (1 - fi) + (E[i + 1, j] * (1 - fj) + E[i + 1, j + 1] * fj) * fi; return T, M


def look(E, V, pool):
    F, F2 = np.fft.rfft2(V.astype(np.float32)), np.fft.rfft2((V * V).astype(np.float32)); full = (V ** 2).sum() - V.sum() ** 2 / N2 ** 2
    def one(j):
        s, t, m = j; T, M = turn(E, s * D2, t, m, N2); k = M.sum(); T = np.where(M, T - T[M].mean(), 0); T /= np.sqrt((T ** 2).sum()) + 1e-9; w = lambda X: np.fft.irfft(np.fft.ifft(X, axis=0)[W2], n=N2, axis=1)[:, W2]
        c = np.conj(np.fft.rfft2(M.astype(np.float32))); m1 = w(F * c); sd = np.sqrt(np.maximum(w(F2 * c) - m1 ** 2 / k, .15 * full)); r = w(F * np.conj(np.fft.rfft2(T))) / sd; i = r.argmax(); y, x = np.unravel_index(i, r.shape); g = lambda a: W2[a] if W2[a] <= S2 else W2[a] - N2
        return float(r.ravel()[i]), s, t, m, int(g(x)), int(g(y))
    return sorted(pool.map(one, [(s, t, m) for s in SZ for t in TN for m in (0, 1)]), reverse=True)


if __name__ == "__main__":
    out = sys.argv[1]; P = pics.pictures(); pool = ThreadPoolExecutor(5); S = pics.shapes(); fh = open(out, "w"); fh.write("picture\tshape\taxis\tedges\tscore\tsize\tturn\tmirror\tdx\tdy\n")
    jobs = [(p, "DUAL", 2) for p in P] + [("LOCK", s, 2) for s in S if s != "DUAL"] + [("LOCK", s, a) for s in S if "rings" not in s for a in (0, 1)]
    for p, s, a in jobs:
        V = wallmap(S[s], a); R = []
        for q, E in enumerate(edgeset(P[p])): r = look(E, V, pool)[0]; R.append(r[0]); fh.write(f"{p}\t{s}\t{'RGB'[a]}\t{WAYS[q]}\t" + "\t".join(f"{x:.4g}" for x in r) + "\n")
        fh.flush(); print(f"{p:22s} {s:16s} {'RGB'[a]}", *("%.3f" % x for x in R), flush=True)
