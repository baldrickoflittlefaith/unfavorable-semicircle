"""LANYARD: the course of the pictures. Later addition 7 of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lanyard-page/course.py MP4 > analysis/lanyard-page/course.txt"""
import sys; sys.path.insert(0, "analysis/lanyard-page")
from tens import *
def excess(P):
    n = len(P); M = np.abs(P[:, None] - P[None]).mean((2, 3)); far = np.abs(np.subtract.outer(range(n), range(n))) >= 5; A = np.array([M[i][far[i]].mean() for i in range(n)]); return M - (A[:, None] + A[None]) / 2
def rows(E, W=10, L1=5):
    n = len(E); fw = {(i, L): E[np.arange(i, i + W), np.arange(i, i + W) + L].mean() for L in range(L1, n - W) for i in range(n - L - W + 1)}; rv = min(E[np.arange(i, i + W), j - np.arange(W)].mean() for i in range(n - W) for j in range(i + 2 * W + 5, n)); return fw, rv
if __name__ == "__main__":
    b, K = pictures(sys.argv[1]); a = frames(FILE).astype(np.float32).mean(3); P = b[K]
    lev = lambda Q: (Q - Q.mean((1, 2), keepdims=True)) / Q.std((1, 2), keepdims=True) * 60
    for n, Q in (("archive", P), ("archive, every picture levelled", lev(P)), ("here", a[K])):
        E = excess(Q); fw, rv = rows(E); hit = [(i, L) for (i, L), v in fw.items() if v < rv]; print(f"{n}: lowest forwards {min(fw.values()):.2f}, reversed {rv:.2f}; places under every reversed one {len(hit)}; distances {[L for L, c in Counter(L for i, L in hit).most_common(8)]}")
        if n == "archive": keep = E, fw, rv
    E, fw, rv = keep; print("\nLONG PASSAGES: runs of places under every reversed one at one distance, 20 or more pictures long (pictures counted from 0 at 0.9 s)")
    for L in range(5, 260):
        g = np.array([fw.get((i, L), 0) < rv for i in range(291)]).astype(int); e = np.flatnonzero(np.diff(np.r_[0, g, 0])).reshape(-1, 2)
        for s, t in e:
            if t - s + 9 >= 20: i = np.arange(s, t + 9); print(f"  distance {L}: pictures {s} to {t + 8} return as {s + L} to {t + 8 + L}, that is {(s + 9) / 10:.1f} to {(t + 18) / 10:.1f} s; {t + 9 - s} pictures; average under the expected {E[i, i + L].mean():.1f}; the raw difference {np.abs(P[i] - P[i + L]).mean():.1f}, the neighbouring pictures' {np.abs(np.diff(P[i], axis=0)).mean():.1f}")
    print("\nPERIOD in each part, from the average difference by distance"); 
    for s in (0, 97, 194):
        e = E[s:s + 97, s:s + 97]; h = np.arange(5, 80); c = np.array([np.diagonal(e, L).mean() for L in h]); c = c - np.polyval(np.polyfit(h, c, 2), h); q = np.arange(5, 40, .02); z = np.array([abs((c * np.exp(-2j * np.pi * h / v)).mean()) for v in q]); w = (q > 12); print(f"  pictures {s} to {s + 96}: strongest {q[z.argmax()]:.2f} ({z.max():.2f}); strongest over 12: {q[w][z[w].argmax()]:.2f} pictures")
    U, S, V = np.linalg.svd((P - P.mean(0)).reshape(len(P), -1), full_matrices=False); print("\nPATTERNS: share of the variation", (S[:8] ** 2 / (S ** 2).sum()).round(3))
    for c in range(6):
        o = []
        for s in (0, 97, 194): u = U[s:s + 97, c]; u = (u - u.mean()) * np.hanning(97); f = np.arange(.01, .5, .0005); z = np.abs(np.exp(-2j * np.pi * np.outer(f, np.arange(97))) @ u); o.append((round(float(1 / f[z.argmax()]), 2), round(float((z.max() ** 2) / (z ** 2).sum()) * 100, 1)))
        print(f"  pattern {c + 1}: strongest period in the three parts (pictures, % of the power at that point)", o, "| brightness of the pattern", round(float(V[c].mean() * 50), 2), "(1 = the whole picture alike)")
    np.savez(sys.argv[2], U=U[:, :8] * S[:8], V=V[:8]) if len(sys.argv) > 2 else None
