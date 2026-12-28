"""Why M1 fails on the made bodies (addition, after the gate).   WORK=... PYTHON -B why.py NAME...     from the project folder"""
from judge import *
def every(X, F, o, H): return np.mean([bool((meet(X[f], R[:, [1, 2, 0]].reshape(-1, 3)) & meet(X[f][[1, 2, 0]], R.reshape(-1, 3))).any()) for f in H if o[f + 1] > o[f] for R in [X[F + o[f]:F + o[f + 1]]]])
for name in sys.argv[1:]:
    X = load(name); F = int(np.load(f"{W}/{name}-F.npy")); true = np.load(f"{W}/{name}-true.npy")[:len(X) - F]; s = starts(true, F); h = hidden(X, F); t, o = run(X, F, w, h); H = np.where(h)[0]; C = np.load(f"{W}/made-{name}.npy")[:len(X)]; from common import yuv
    C = yuv(C).astype(np.float32); face = name[0] in "PS"; rank = []
    for f in H:
        v = {g: max(link(X[f], X[F + j], w[0], w[1]) for j in range(o[g], o[g + 1])) for g in range(max(0, f - 10), min(F, f + 11)) if o[g + 1] > o[g]}
        if f in v and len(v) > 1: rank.append((v[f] == max(v.values()) and v[f] > w[1], len(v)))
    rank = np.array(rank, float); print(f"{name}: on the run found {share(X, F, o, h, 0)[0]:.3f}" + (f" | (a) on the true run {share(X, F, s, h, 0)[0]:.3f} | (b) the same before the video {share(C, F, s, h, 0)[0]:.3f} | (c) runs of hidden faces exactly right {((o[H] == s[H]) & (o[H + 1] == s[H + 1])).mean():.3f}" if face else "") + f" | (e) every side of the run: run found {every(X, F, o, H):.3f}" + (f", true run {every(X, F, s, H):.3f}, before the video {every(C, F, s, H):.3f}" if face else "") + f" | (d) own run has the heaviest side {rank[:, 0].mean():.3f} of {len(rank)}, by chance {(1 / rank[:, 1]).mean():.3f}", flush=True)
