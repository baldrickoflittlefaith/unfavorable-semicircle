"""A1: every mixed band gets its calculated edge.   nice PYTHON -B analysis/breadth-mixed/align.py WORK > analysis/breadth-mixed/align.txt   Leaves WORK/align.npz"""
import sys; sys.path.insert(0, "analysis/breadth-mixed"); from common import *
BD = 40
def scores(X, bands, off):
    """X: frames as sent -> share within 3 levels of the nearest number, (bands, 2 * BD + 1 places, 2 ways round); place = band + off - BD ..."""
    S = np.zeros((len(bands), 2 * BD + 1, 2))
    for i, b in enumerate(bands):
        ed = b + off + np.arange(-BD, BD + 1); ok = (ed >= 0) & (ed < len(C)); x = X[LIM[b]:LIM[b + 1]]
        for f in (0, 1): S[i, ok, f] = (np.abs(x[None, :, :, None] - pred(b, ed[ok], f)[:, :, None]).min(-1) < 3).mean((1, 2))
    return S
def path(S, base=.55):
    """rising path of greatest sum of (score - base) -> place index of every band, -1 = left out"""
    G = S.max(2) - base; n, w = G.shape; V = np.zeros((n + 1, w + 1)); how = np.zeros((n, w), int)   # V[i][j]: best with bands < i and edges < i + j (band-relative)
    for i in range(n):
        a = np.r_[V[i, 1:], V[i, -1]][:w]; b = V[i, :w] + G[i]; best = np.maximum(a, b); how[i] = np.where(b >= a, 1, 0); r = best.copy()
        for j in range(1, w):
            if r[j - 1] > r[j]: r[j] = r[j - 1]; how[i, j] = 2
        V[i + 1, :w] = r; V[i + 1, w] = r[-1]
    out = np.full(n, -1); i, j = n - 1, w - 1
    while i >= 0:
        if how[i, j] == 2: j -= 1; continue
        if how[i, j] == 1: out[i] = j; i -= 1
        else: i -= 1; j = min(j + 1, w - 1)
        if j < 0: break
    return out
if __name__ == "__main__":
    W = sys.argv[1]; rng = np.random.default_rng(0)
    B = np.arange(4000, 5500); X = P.copy(); per = np.array([[a, b, d] for a in range(3) for b in range(3) for d in range(3)]); w = per[rng.integers(0, 27, len(X))]; same = np.r_[False, (np.diff(P, axis=0) == 0).all(1)]
    for i in np.flatnonzero(same): w[i] = w[i - 1]
    X = np.take_along_axis(P, w, 1); true = path(scores(P, B, 5)); S = scores(X, B, 5); got = path(S); print(f"KNOWN: clean bands 4,000-5,499 mixed by us at random: with an edge {np.mean(got >= 0):.4f}; same edge as the unmixed bands {np.mean(got[true >= 0] == true[true >= 0]):.4f}; middle score {np.median(S[got >= 0, got[got >= 0]].max(1)):.3f}", flush=True)
    d = np.array([np.abs(P[LIM[b]:LIM[b+1]] - pred(b, [b + 5 - BD + j], f)[0]).max(1).mean() if j >= 0 else np.nan for b, j, f in zip(B, true, scores(P, B, 5)[np.arange(len(B)), true].argmax(1))]); print("   unmixed bands on their edge, middle miss in the worst colour %.2f" % np.nanmedian(d))
    B = np.arange(0, 3053); S = scores(P, B, 2); got = path(S); ok = got >= 0; edge = np.where(ok, B + 2 - BD + got, -1); q = S[B[ok], got[ok]]; flip = np.zeros(len(B), int); flip[ok] = q.argmax(1)
    print(f"MIXED: bands with an edge {ok.mean():.4f}; middle score {np.median(q.max(1)):.3f}; share under 0.7: {np.mean(q.max(1) < .7):.3f}")
    for m in (-5, 5): j = got[ok] + m; z = (j >= 0) & (j < 2 * BD + 1); print(f"   path moved by {m}: middle score {np.median(S[B[ok][z], j[z]].max(1)):.3f}")
    ch = np.flatnonzero(np.diff(edge[ok] - B[ok])); print("   edge minus band changes at:", [(int(B[ok][i + 1]), int((edge[ok] - B[ok])[i + 1])) for i in ch]); print("   bands without:", B[~ok].tolist()); print("   ways round:", np.bincount(flip[ok])); np.savez(W + "/align.npz", edge=edge, flip=flip, score=np.where(ok, S[B, np.maximum(got, 0)].max(1), np.nan))
