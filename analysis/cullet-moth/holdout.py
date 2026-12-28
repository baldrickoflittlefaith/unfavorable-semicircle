"""The second and third conditions of a match, on what search.py saved. nice python -B analysis/cullet-moth/holdout.py TARGET ... (TARGET+curved for the curved search) > analysis/cullet-moth/holdout.txt
For every window: its best place and speed and its colour change, carried to the window before and after with nothing refitted.
Explained share there = 1 - misfit / spread about that window's own mean (below 0: worse than a flat colour). Then: do windows lie on one line a + b*i?"""
from search import *
U0 = moth_uv()[::3]; n = len(U0)
for t in sys.argv[1:]:
    cv = t.endswith("+curved"); t = t.split("+")[0]; U = np.c_[U0, U0[:, 0] ** 2, U0[:, 1] ** 2, U0[:, 0] * U0[:, 1]] if cv else U0
    X = steps(t); R = np.load(TMP + f"/s_{t}_MOTH{'_cv' if cv else ''}.npy")
    for L, q in ((5430, 12), (820, 4)):
        L0, L = L, L // q * q
        Q = R[R[:, 0] == L0]
        if not len(Q): continue
        w0 = np.linspace(0, len(X) // q - L // q, 16).astype(int) * q; out = []
        for w in range(16):
            z = Q[Q[:, 1] == w]
            if not len(z): continue
            _, _, b, a, r = z[z[:, 4].argmax()]; at = lambda i: U[np.clip(np.floor((a + b * (i - w0[w]) if b > 0 else a + abs(b) * (L - 1 - (i - w0[w])))), -1e9, 1e9).astype(int) % n]
            i = np.arange(w0[w], w0[w] + L); A = np.c_[at(i), np.ones(L)]; k = np.linalg.lstsq(A, X[i], rcond=None)[0]; e = []
            for j in (i - L, i + L):
                j = j[(j >= 0) & (j < len(X))]
                if len(j) < L // 2: continue
                y = X[j]; e.append(1 - ((np.c_[at(j), np.ones(len(j))] @ k - y) ** 2).sum() / max(((y - y.mean(0)) ** 2).sum(), 1e-6))
            in_ = 1 - ((A @ k - X[i]) ** 2).sum() / ((X[i] - X[i].mean(0)) ** 2).sum(); out.append((w, r, in_, max(e), min(e), b, (a - b * w0[w] if b > 0 else a - b * (w0[w] + L - 1)) % n))
        O = np.array(out); lines = [max(sum(abs(o[5] / p[5] - 1) < .031 and min((o[6] - p[6]) % n, (p[6] - o[6]) % n) < 200 + .031 * abs(p[5]) * abs(w0[int(o[0])] - w0[int(p[0])]) for o in out) for p in out)]
        print(("curved, " if cv else "") + "%s, windows of %d: R2 where found, best %.2f | neighbour explained, best %.2f, middle %.2f; windows with a neighbour at .70 or more: %d of %d | most windows on one line: %d" % (t, L, O[:, 2].max(), O[:, 3].max(), np.median(O[:, 3:5]), (O[:, 3] >= .7).sum(), len(O), lines[0]))
        print("    window, found R2, neighbours: " + "  ".join("%d %.2f (%.1f, %.1f)" % (o[0], o[2], o[3], o[4]) for o in out))
