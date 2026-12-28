"""J2: do BROTHER's ten recordings follow each other?   PY order.py PCM > order.txt
Distance = mean absolute difference of 24 bands (dB) of both sides, last 2 s of A against first 2 s of B. 60 ms at the edges are left out (codec)."""
from common import *; N = (0, 1, 2, 3, 5, 6, 9, 10, 13, 17); g = np.random.default_rng(1); X = {n: np.stack([sound(f"b{n}", 2, c) for c in (0, 1)]) for n in N}; n0 = int(.06 * R)
def band(y):
    out = []
    for c in y:
        k = 4096; f = np.lib.stride_tricks.sliding_window_view(c, k)[::1024] * np.hanning(k); P = (np.abs(np.fft.rfft(f)) ** 2).mean(0); e = np.unique(np.round(np.geomspace(1, 1500, 25)).astype(int)); out.append(10 * np.log10(np.add.reduceat(P[:1500], e[:-1]) / np.diff(e) + 1e-6))
    return np.concatenate(out)
for sec in (2, 5):
    w = sec * R; first = {n: band(X[n][:, n0 + (2048 if n == 17 else 0):][:, :w]) for n in N}; last = {n: band(X[n][:, -n0 - w:-n0]) for n in N}
    M = np.array([[np.abs(last[a] - first[b]).mean() if a != b else np.nan for b in N] for a in N])
    go = [np.abs(band(X[n][:, i - n0 - w:i - n0]) - band(X[n][:, i + n0:i + n0 + w])).mean() for n in N for i in g.integers(w + 2 * n0, X[n].shape[1] - w - 2 * n0, 20)]; lim = np.quantile(go, .95)
    print(f"{sec} s. Distance across 200 cuts inside a soundtrack: middle {np.median(go):.2f}, 95% below {lim:.2f} dB. Rows: end of; columns: beginning of"); print("      " + " ".join(f"{b:5d}" for b in N))
    for i, a in enumerate(N): print(f"{a:5d} " + " ".join(f"{v:5.2f}" for v in M[i]))
    for i, a in enumerate(N):
        j = int(np.nanargmin(M[i])); print(f"after {a}: {N[j]} ({M[i, j]:.2f}; next {np.sort(M[i])[1]:.2f}){'  both best' if int(np.nanargmin(M[:, j])) == i else ''}{'  under the limit' if M[i, j] < lim else ''}")
