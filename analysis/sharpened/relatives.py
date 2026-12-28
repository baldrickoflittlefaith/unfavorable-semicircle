"""C: is one picture a filtered copy of another?   nice PY -B analysis/sharpened/relatives.py FOLDERS_WITH_PHOTOGRAPHS > analysis/sharpened/relatives.txt"""
from lib import *
S5 = [(y, x) for y in range(-2, 3) for x in range(-2, 3)]
def fit(a, ma, b, mb, off=None):
    "b from 5 x 5 of a. off: b is the grid of every second pixel at (2i+off[0], 2j+off[1]) of a. Same number of pixels each otherwise"
    if off is not None: yy, xx = np.mgrid[:b.shape[0], :b.shape[1]]; Y, X = 2 * yy + off[0], 2 * xx + off[1]
    else: h = min(a.shape[0], b.shape[0]); w = min(a.shape[1], b.shape[1]); b, mb = b[:h, :w], mb[:h, :w]; Y, X = np.mgrid[:h, :w]
    best = []; ok = (Y >= 2) & (X >= 2) & (Y < a.shape[0] - 2) & (X < a.shape[1] - 2) & mb; Yk, Xk, iy, ix = Y[ok], X[ok], *np.nonzero(ok); V = np.stack([ma[Yk + y, Xk + x] for y, x in S5], 1); use = V.mean(0) > .5
    if use.sum() < 2: return None
    r = []
    for c in range(3):
        t = b[iy, ix, c]; A = np.stack([a[Yk + y, Xk + x, c] for y, x in S5], 1)[:, use]; k = V[:, use].all(1) & (t > 2) & (t < 253); tr = ((iy // 16 + ix // 16) % 2 == 0)
        if (k & tr).sum() < 300 or (k & ~tr).sum() < 300 or t[k].std() < 4: continue
        A1 = np.c_[A[k], np.ones(k.sum())]; q = t[k]; s = tr[k]; co = np.linalg.lstsq(A1[s], q[s], rcond=None)[0]; R = lambda p: 1 - ((q[~s] - p) ** 2).sum() / ((q[~s] - q[~s].mean()) ** 2).sum()
        one = []
        for j in range(A.shape[1]): e = np.linalg.lstsq(A1[s][:, [j, -1]], q[s], rcond=None)[0]; one.append(R(A1[~s][:, [j, -1]] @ e))
        i = np.array(one).argmax(); r.append((R(A1[~s] @ co), max(one), np.abs(np.delete(co[:-1], i)).sum(), k.sum()))
    return np.mean(r, 0) if r else None
def show(n, r): print(n, "|", "too few uncut pixels" if r is None else f"5 x 5 pixels {r[0]:.3f} | best single pixel {r[1]:.3f} | weights beside it {r[2]:.2f} | pixels {r[3]:.0f} | " + ("FILTERED COPY" if r[0] >= .9 and r[0] - r[1] >= .05 and r[2] >= .2 else "no"), flush=True)
if __name__ == "__main__":
    for n in (1, 6):
        S = []
        for a in photos(sys.argv[1:]).values(): x = np.rint(128 + (a - 128) * (.4 if n == 1 else 1)); m = np.ones(x.shape[:2], bool); S.append(fit(x, m, video(times(x, I3 + o8, n)), m))
        S = [s for s in S if s is not None]; print(f"CONTROL 9/-1 x{n}: passes {sum(s[0] >= .9 and s[0] - s[1] >= .05 and s[2] >= .2 for s in S)} of {len(S)}, middle", np.median(S, 0).round(3).tolist())
    R = real(); K = list(R)
    for i, p in enumerate(K):
        for q in K[i + 1:]:
            (a, ma), (b, mb) = R[p], R[q]
            if a.shape[1] == b.shape[1] and min(a.shape[0], b.shape[0]) >= 20 and "rough" not in p: show(f"{p} -> {q}", fit(a, ma, b, mb)); show(f"{q} -> {p}", fit(b, mb, a, ma))
    for k in K:
        if k.endswith(", first") and k[:-5] + "second" in K:
            (a, ma), (b, mb) = R[k], R[k[:-5] + "second"]; y, x = np.argwhere(~ma)[0]; show(f"{k} -> second", fit(a, ma, b, mb, (y, x)))
    for p, q in (("FOND bands", "FOND lines"),): (a, ma), (b, mb) = R[p], R[q]; show(f"{p} -> {q}", fit(a, ma, b, mb)); show(f"{q} -> {p}", fit(b, mb, a, ma))
