"Is JALVINSACH's own list of shifts in another picture?   PY -B analysis/moved-rows/list.py > .../list.txt"
import sys; sys.path.insert(0, "analysis/moved-rows")
from engine import *; from pictures import load
T = np.array([18,6,15,-15,-8,10,15,-12,5,9,-6,-9,12,24,17,4,22,-18,22,10,-15,-7,-20,1,11,-5,-8,-9,-12,-8,3,2,-12,-8,-17,-16,6,-19,0,-4,7,7,13])
def table(a, dots, L):
    "gain of every order of the list at every starting row: ways x orders x starts"
    z, m = onoff(a) if dots else prepare(a); R, W = m.shape; g0 = np.zeros((4, len(L), R - 42))
    for t in range(0, R - 42):
        y0, y1 = max(0, t - 1), min(R, t + 44); A = Side(z[:, y0:y1], m[y0:y1], m[0] * 0 + 1, 4., 1.5, 24, dots); b = gain(A.judge(np.zeros(y1 - y0, int)), dots).sum()
        for w in range(4):
            for i, l in enumerate(L): d = np.zeros(y1 - y0, int); d[t - y0:t - y0 + 43] = (l[::-1] if w & 1 else l) * (-1 if w & 2 else 1); g0[w, i, t] = gain(A.judge(d), dots).sum() - b
    return g0
g = np.random.default_rng(8); LS = [T] + [g.permutation(T) for _ in range(400 if 'check' in sys.argv else 40)]
def score(G):
    O = G[:, 1:]; n = O.shape[1]; A, B = O.sum(1, keepdims=True), (O * O).sum(1, keepdims=True); own = np.ones((1, G.shape[1], 1)); own[0, 0] = 0; k = n - own; m = (A - own * G) / k; v = (B - own * G * G) / k - m * m; s = (G - m) / np.sqrt(np.maximum(v, 1e-9)); return s.max((0, 2)), s
for n, a in load().items():
    if 'check' in sys.argv and n not in ('CLEAN', 'GOLDEN bottom left, first', 'RAPID', 'DEPTH'): continue
    if a.shape[1] < 100 or a.shape[0] < 45: continue
    if a.shape[0] > 260: a = a[::1][:260] if a.shape[0] <= 520 else a[200:460]
    dark = 1 - onoff(a)[0][0].sum() / max(onoff(a)[1].sum(), 1); dots = .4 <= dark <= .99; s, q = score(table(a, dots, LS)); w, t = np.unravel_index(q[:, 0].argmax(), q[:, 0].shape); u = int(g.integers(0, len(a) - 43)); d = np.zeros(len(a), int); d[u:u + 43] = T; ps, pq = score(table(move(a, d), dots, LS)); pw, pt = np.unravel_index(pq[:, 0].argmax(), pq[:, 0].shape)
    print(f"{n} ({'dots' if dots else 'colours'}, {len(a)} rows): list {s[0]:.1f} (way {w}, row {t + 1}), other orders at most {s[1:].max():.1f}", "THE LIST" if s[0] > 1.2 * s[1:].max() else "", f"| planted at row {u + 1}: {ps[0]:.1f} at row {pt + 1} way {pw}, others {ps[1:].max():.1f}", "found" if ps[0] > 1.2 * ps[1:].max() and pt == u else "NOT found", flush=True)
