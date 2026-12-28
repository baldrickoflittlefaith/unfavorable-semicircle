"""One list judged with the settings; keeps the answers.  PYTHON -B judge.py WORK NAME...    FEND: the real second list (refused unless WORK/gate-met exists)"""
from colors import *; W = sys.argv[1]; s = np.load(f"{W}/settings.npz")
for name in sys.argv[2:]:
    if name == "FEND": assert pathlib.Path(f"{W}/gate-met").exists(); C = Calc(W, "P1t"); m = fend()[1].mean(1); t = np.full(C.n, np.nan)
    else: C = Calc(W, name); m, Z = listed(W, name, s["factor"]); t = decide.truth(C, Z)
    n, h = scores(C, m)[int(s["score"])]; r, sh = decide.pairs(C, m); D, M, A, _ = decide.groups(C, r); x, se, *_ = decide.numbers(D, M, A, s["v"], s["a"]); b = lambda q: ((q > MID) * [4, 2, 1]).sum(1); w = ~C.kept
    np.savez(f"{W}/{name}-result.npz", n=n, h=h, a=answer(n, h, s["lo"], s["hi"]), t=t, x=x, p=pieces(C), size=C.size, mid=np.stack([np.bincount(C.piece[w], C.X[w][:, k], C.n) for k in range(3)], 1) / np.maximum(C.size, 1)[:, None], box=np.bincount(C.piece[w] * 8 + b(C.X[w]), minlength=8 * C.n).reshape(-1, 8), main=np.bincount(b(C.X[C.kept]), minlength=8), sent=np.bincount(b(m), minlength=8)); print(name, "judged; %.3f of the squares paired" % (r >= 0).mean(), flush=True)
