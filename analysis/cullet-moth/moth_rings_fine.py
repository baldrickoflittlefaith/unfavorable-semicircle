"""After check 7 (added after seeing its sixths come out at 0.5 levels, neither a clear yes nor no): the same average in 27 places a hold,
forwards and backwards readings apart. nice python -B analysis/cullet-moth/moth_rings_fine.py > analysis/cullet-moth/moth_rings_fine.txt"""
from base import *
SG = np.array([[h, np.sign(b - a)] for h, a, b in __import__("model").SEG]); A = {}
from model import END
for k in [k for k in range(56) if os.path.exists(f"{SERIES}/moth-{k}.rgb")]:
    X = load([f"{SERIES}/moth-{k}.rgb"])[:1000000]; f = np.arange(len(X)); t = (start(k) + f // 2); p, h = place(t); dr = SG[np.searchsorted(END, t % PERIOD, "right"), 1]
    e = np.flatnonzero(np.r_[True, np.diff(p) != 0]); i = np.searchsorted(e, f, "right") - 1; sub = f - e[i]; ok = (np.diff(np.r_[e, len(f)]) == 2 * h[e])[i] & (X.max(1) > 8)
    n = np.bincount(i[ok], minlength=len(e)); mean = np.stack([np.bincount(i[ok], X[ok, c], len(e)) for c in range(3)], 1) / np.maximum(n, 1)[:, None]; D = X - mean[i]; ok &= np.abs(D).max(1) < 8
    for hh in (27, 81, 243):
        for d in (1, -1):
            m = ok & (h == hh) & (dr == d); z = sub[m] * 27 // (2 * hh); a = A.setdefault((hh, d), np.zeros((27, 4))); a[:, 3] += np.bincount(z, minlength=27)
            for c in range(3): a[:, c] += np.bincount(z, D[m, c], 27)
C = [np.array(v) for v in ([], [])]
for (h, d), a in sorted(A.items()):
    print("held %d frames, %s, %d frames: red, green, blue by 27ths of the hold" % (2 * h, "forwards" if d > 0 else "backwards", a[:, 3].sum()))
    m = a[:, :3] / a[:, 3:]
    for c in range(3): print("   ", " ".join("%5.2f" % v for v in m[:, c]))
