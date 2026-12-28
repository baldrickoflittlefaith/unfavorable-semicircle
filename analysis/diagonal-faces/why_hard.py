"""Why the second gate fails on compact lists (addition, after the gate): the sum of the true path against that of the path found.   WORK=... PYTHON -B why_hard.py NAME...     from the project folder"""
from judge import *
def tree(X, f, F, a, b):
    """heaviest tree of lead f and the runs a to b-1 of the second pass (Prim, as path.py: a gap costs w[1])"""
    I = [f] + list(range(F + a, F + b)); key = np.full(len(I), -1e18); inn = np.zeros(len(I), bool); inn[0] = True; last = 0; s = 0.
    for _ in range(len(I) - 1):
        for u in range(len(I)):
            if not inn[u]: key[u] = max(key[u], link(X[min(I[u], I[last])], X[max(I[u], I[last])], w[0], w[1]))
        last = int(np.argmax(np.where(inn, -1e19, key))); inn[last] = True; s += key[last]
    return s
for name in sys.argv[1:]:
    X = load(name); F = int(np.load(f"{W}/{name}-F.npy")); s = starts(np.load(f"{W}/{name}-true.npy")[:len(X) - F], F); t, o = run(X, F, w); st = coarse(X / T4, F, np.zeros(F, bool)); S = lambda q: sum(tree(X, f, F, q[f], q[f + 1]) for f in range(F))
    print(f"{name}: sum of the path found {S(o):.0f} (by path.py {t:.0f}), of the true path {S(s):.0f} | true starts further than 60 places from the rough path {(np.abs(st - s) > 60).mean():.3f} | runs of 0, 1-3, 4-15, 16-40, over 40 triangles: found {np.histogram(np.diff(o), [0, 1, 4, 16, 41, 999])[0].tolist()}, true {np.histogram(np.diff(s), [0, 1, 4, 16, 41, 999])[0].tolist()}", flush=True)
