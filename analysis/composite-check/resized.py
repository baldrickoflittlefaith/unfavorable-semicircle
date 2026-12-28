"""A picture that was resized, against another layout of the same colours (B1, C1): 8 turns x 6 orders x 2, and small shifts."""
import sys; sys.path.insert(0, "analysis/composite-check")
from lib import *
def fit(a, w, h): return np.asarray(Image.fromarray(np.clip(a, 0, 255).round().astype(np.uint8)).resize((w, h), Image.LANCZOS)).astype(np.float32)
def compare(P, R, shift=4, ok=None):
    """P: the resized picture. R: the reference at its own grid. Returns direction (best, next), and the colour order."""
    h, w = P.shape[:2]; y = bright(P); S = []
    for k in range(8):
        q = fit(turn(R, k).copy(), w, h); b = bright(q); m = None
        for dy in range(-shift, shift + 1):
            for dx in range(-shift, shift + 1):
                A = y[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)]; B = b[max(0, -dy):h + min(0, -dy), max(0, -dx):w + min(0, -dx)]; c = corr(A, B)
                if m is None or abs(c) > abs(m[0]): m = (c, dy, dx)
        S.append((m, q))
    s = sorted(range(8), key=lambda k: -abs(S[k][0][0])); k = s[0]; (c, dy, dx), q = S[k]; A = P[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)]; B = q[max(0, -dy):h + min(0, -dy), max(0, -dx):w + min(0, -dx)]
    if c < 0: A = 255 - A
    r = np.repeat(np.arange(A.shape[0]), A.shape[1]); v = verdict(A.reshape(-1, 3), B.reshape(-1, 3), r); t = v["table"]
    return dict(direction=TURNS[k], inverted=bool(c < 0), score=round(abs(c), 3), next=TURNS[s[1]], next_score=round(abs(S[s[1]][0][0]), 3), shift=[dx, dy], recognised=bool(abs(c) >= .7 and abs(c) - abs(S[s[1]][0][0]) >= .1), colours=v["verdict"], strength=v["colour"], best=v["best"], best_scores=t[v["best"]], second=v["second"], second_scores=t[v["second"]], asis=t["RGB"])
def layouts(P, V, W):
    a = _layouts(P, V, W, [0.])                     # the plain row length first; others only if that is not recognised
    return a if a["recognised"] else max((a, _layouts(P, V, W, np.arange(-.03, .0301, 1 / 20 / P.shape[1]))), key=lambda q: q["score"])
def _layouts(P, V, W, steps, turns=range(8)):
    """F4: the resized picture on layouts of the colours V with a row of W pixels, row steps 3% either way, and every shift. The best place for each turn; then the colour order there."""
    from scipy.fft import rfft2, irfft2
    best = {}
    for k in turns:
        Q = turn(P, k); h, w = Q.shape[:2]; y = bright(Q); y = y - y.mean(); z = w / W; H = int(round(len(V) / W * z)); my, mx = h + H, 2 * w; fy = rfft2(y, (my, mx)); e = (y ** 2).sum()
        for L in np.unique(np.round(W * (1 + np.asarray(steps)), 4)):
            r = int((len(V) - W) // L) + 1; i = np.round(np.arange(r) * L).astype(int)[:, None] + np.arange(int(W)); R = V[np.minimum(i, len(V) - 1)]; b = bright(R); b = np.asarray(Image.fromarray(b).resize((w, max(8, round(r * z))), Image.BOX)); c = b - b.mean()
            q = irfft2(fy * np.conj(rfft2(c, (my, mx))), (my, mx)) / np.sqrt(e * (c ** 2).sum()); j = np.unravel_index(np.argmax(np.abs(q)), q.shape)
            if k not in best or abs(q[j]) > abs(best[k][0]): best[k] = (float(q[j]), float(L), int(j[0] if j[0] < h else j[0] - my), int(j[1] if j[1] < w else j[1] - mx))
    s = sorted(best, key=lambda k: -abs(best[k][0])); k = s[0]; c, L, dy, dx = best[k]; Q = turn(P, k); h, w = Q.shape[:2]; r = int((len(V) - W) // L) + 1
    R = fit(V[np.minimum(np.round(np.arange(r) * L).astype(int)[:, None] + np.arange(int(W)), len(V) - 1)], w, max(8, round(r * w / W))); H = len(R)
    A = Q[max(0, dy):min(h, H + dy), max(0, dx):w + min(0, dx)]; B = R[max(0, -dy):, max(0, -dx):w - max(0, dx)][:len(A)]; A = 255 - A if c < 0 else A; v = verdict(A.reshape(-1, 3), B.reshape(-1, 3), np.repeat(np.arange(len(A)), A.shape[1])); t = v["table"]
    m = abs(corr(bright(A), bright(B))); n = abs(best[s[1]][0]) if len(s) > 1 else 0
    return dict(direction=TURNS[k], inverted=c < 0, score=round(m, 3), next=TURNS[s[1]] if len(s) > 1 else None, next_score=round(n, 3), row_step=round(L, 2), shift=[dx, dy], rows_shown=[round(max(0, -dy) * W / w), round((max(0, -dy) + len(A)) * W / w), r], recognised=bool(m >= .7 and m - n >= .1), colours=v["verdict"], strength=v["colour"], best=v["best"], best_scores=t[v["best"]], second=v["second"], second_scores=t[v["second"]], asis=t["RGB"])
