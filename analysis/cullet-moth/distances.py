"""Check 4: distances between colours k apart, which a turn in colour space keeps. nice python -B analysis/cullet-moth/distances.py > analysis/cullet-moth/distances.txt
Score: correlation of a window's distances with the source's at every place, averaged over k = 1, 4, 16, 64."""
from search import *
C = np.load(TMP + "/chart.npy").reshape(99, 99, 3)
def full(n):
    if n != "MOTH": return steps(n).astype(np.float32)
    p, _ = place(np.arange(0, PERIOD, 3)); return C[p // 99, p % 99].astype(np.float32)
def dist(X, k): return np.linalg.norm(X[k:] - X[:-k], axis=1).astype(np.float32)
def slide(X, S, L, b):
    """Best mean correlation for 16 windows of L colours; b source steps a colour, minus for backwards."""
    if abs(b) != 1: t = np.arange(0, len(S) - 1, abs(b)); S = S[np.minimum((t + .5).astype(int), len(S) - 1)]
    if b < 0: S = S[::-1]
    r = 0; w0 = np.linspace(0, len(X) - L - 64, 16).astype(int); n = len(S) - 64; N = F.next_fast_len(n + L, real=True)
    for k in (1, 4, 16, 64):
        d = dist(S, k)[:n]; d = d - d.mean(); c1 = np.r_[0, np.cumsum(d, dtype="f8")]; c2 = np.r_[0, np.cumsum(d.astype("f8") ** 2)]; sd = np.sqrt(np.maximum((c2[L:] - c2[:-L]) / L - ((c1[L:] - c1[:-L]) / L) ** 2, .01))
        y = np.stack([dist(X[a:a + L + 64], k)[:L] for a in w0]); y = y - y.mean(1, keepdims=True); y /= np.maximum(y.std(1, keepdims=True), .1); FS = F.rfft(d, N, workers=2)
        r = r + np.stack([F.irfft(FS * np.conj(F.rfft(q, N)), N, workers=2)[: len(sd)] / L / sd for q in y]) / 4
    return r.max(1), r.argmax(1), w0
if __name__ == "__main__":
    M = full("MOTH")
    for L in (820, 5430):
        for t in ("CULLET", "STEM", "DUAL", "LOCUS", "HARVEST"):
            X = full(t); R = [(b, *slide(X, M, L, b)) for b in (1, -1, 5 / 6, -5 / 6, 2, -2, 3, -3)]; Z = np.stack([r[1] for r in R]); j = np.unravel_index(Z.argmax(), Z.shape)
            print("windows of %d, %s in MOTH: best %.3f (window %d, b %.3f, step %d), median window %.3f" % (L, t, Z.max(), j[1], R[j[0]][0], R[j[0]][2][j[1]], np.median(Z.max(0))), flush=True)
    X = full("STEM"); k = 49032
    for L in (820, 5430):
        r, a, w0 = slide(X[700:k - 700], X[k - 700:], L, 1.); hit = np.abs((a + k - 700 - 700 - w0) % k - 0); hit = np.minimum(hit, k - hit); print("real positive, windows of %d of STEM's first round in its later rounds: best %.3f, median %.3f, at the right place (within 3) %d of 16" % (L, r.max(), np.median(r), (hit <= 3).sum()))
