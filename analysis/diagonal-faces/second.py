"""Second test: is the lead's own run the best fit among the 21 nearest?   WORK=... PYTHON -B second.py NAME...     from the project folder. The path and the weights are those of the first test."""
from judge import *
D = range(-10, 11)
def count(X, F, seed=11):
    """-> sum of the path, how often each of the places f-10 ... f+10 is the best (only one), leads counted, chance"""
    h = hidden(X, F, seed); t, o = run(X, F, w, h); win = np.zeros(21, int); n = 0; c = 0.
    for f in np.where(h)[0]:
        v = {d: max(link(X[f], X[F + j], w[0], w[1]) for j in range(o[f + d], o[f + d + 1])) for d in D if 0 <= f + d < F and o[f + d + 1] > o[f + d]}
        if 0 not in v or len(v) < 2: continue
        n += 1; c += 1 / len(v); m = max(v.values()); b = [d for d in v if v[d] == m]
        if m > w[1] and len(b) == 1: win[b[0] + 10] += 1
    return t, win, n, c / max(n, 1)
if __name__ == "__main__":
    for name in sys.argv[1:]:
        X = load(name); made = name != "diagonal"; F0 = int(np.load(f"{W}/{name}-F.npy")) if made else None; t = {F: run(X, F, w) for F in (range(F0 - 8, F0 + 9) if made else range(2602, 2619))}; F = max(t, key=lambda k: t[k][0]); o = t[F][1]; extra = ""
        if name[0] in "NHXC": s = starts(np.load(f"{W}/{name}-true.npy")[:len(X) - F0], F0) + F0; a = o + F; k = min(F, F0); extra = f" (true {F0}); faces right {np.mean((a[:k] == s[:k]) & (a[1:k + 1] == s[1:k + 1])):.3f}"
        S, win, n, c = count(X, F); q = win[10] / n; other = np.delete(win, 10).max() / n; r = np.random.default_rng(9); m = len(X) - F; p = np.array_split(np.arange(m), m // 64); con = [count(np.concatenate([X[:F], X[F:][i]]), F) for i in [np.arange(m)[::-1]] + [np.concatenate([p[i] for i in r.permutation(len(p))]) for _ in range(3)]]
        cn = sum(x[2] for x in con); cs = sum(x[1][10] for x in con) / max(cn, 1); low = max(x[0] for x in con) / S; Q = [q >= .5 and n >= 150, q >= 4 * c and q >= 3 * other, (cs <= .2 and cs <= q / 3) if cn >= 30 else low < .5]
        print(f"{name}: F {F}{extra} | sums at the lowest, best and highest F {t[min(t)][0]:.0f} {t[F][0]:.0f} {t[max(t)][0]:.0f}\n   own run the best fit {q:.3f} ({win[10]} of {n}), by chance {c:.3f}; best other place {other:.3f}; by place -10 ... +10 {win.tolist()}\n   second pass backward and shuffled: {cs:.3f} ({sum(x[1][10] for x in con)} of {cn}), their sums {[round(x[0] / S, 2) for x in con]} of the true one\n   Q1 to Q3: {['met' if x else 'MISSED' for x in Q]} | other seeds {[round(float(z[1][10] / z[2]), 3) for z in (count(X, F, 12), count(X, F, 13))]}", flush=True)
