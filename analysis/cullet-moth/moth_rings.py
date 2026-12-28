"""Check 7. nice python -B analysis/cullet-moth/moth_rings.py > analysis/cullet-moth/moth_rings.txt"""
from base import *
A = {}; B = {}
for k in [k for k in range(56) if os.path.exists(f"{SERIES}/moth-{k}.rgb")]:
    X = load([f"{SERIES}/moth-{k}.rgb"]); f = np.arange(min(len(X), 1000000)); X = X[: len(f)]; t = start(k) + f // 2; p, h = place(t); lit = X.max(1) > 8
    e = np.flatnonzero(np.r_[True, np.diff(p) != 0]); i = np.searchsorted(e, f, "right") - 1; sub = f - e[i]; full = np.diff(np.r_[e, len(f)]) == 2 * h[e]
    ok = full[i] & lit; n = np.bincount(i[ok], minlength=len(e)); mean = np.stack([np.bincount(i[ok], X[ok, c], len(e)) for c in range(3)], 1) / np.maximum(n, 1)[:, None]; D = X - mean[i]; ok &= np.abs(D).max(1) < 8
    for hh in np.unique(h):
        m = ok & (h == hh)
        for S, z in ((A, sub[m] * 6 // (2 * hh)), (B, sub[m] % 6)):
            a = S.setdefault(int(hh), np.zeros((6, 4))); a[:, 3] += np.bincount(z, minlength=6)
            for c in range(3): a[:, c] += np.bincount(z, D[m, c], 6)
for n, S in (("ring slowed with the hold (place = sixth of the hold)", A), ("ring repeated every six frames", B)):
    print(n)
    for h in sorted(S): m = S[h][:, :3] / S[h][:, 3:]; print("  held %4d frames, %8d frames used: mean r,g,b at each place %s | farthest from middle %.3f levels" % (2 * h, S[h][:, 3].sum(), m.round(2).tolist(), np.linalg.norm(m, axis=1).max()))
