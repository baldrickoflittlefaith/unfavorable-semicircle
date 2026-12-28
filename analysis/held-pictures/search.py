"""python -B search.py > search.txt : change 12, second part. DELOCK's picture of cells against every flat picture of the project, one cell to one pixel, 8 forms."""
from lib import *
Z = np.load(S / "one.npz"); P = (Z["P"] / Z["P"][Z["ok"]].mean(0) + Z["P2"] / Z["P2"][Z["ok"]].mean(0)) / 2; ok = Z["ok"]; B = np.load(P_ := Path(__file__).resolve().parents[1] / "shared-sources/set.npz")
def ncc(T, tm, I, im):                                         # masked likeness at every place, by FFT; mean of three colours
    H_, W_ = I.shape[0] + T.shape[0], I.shape[1] + T.shape[1]; F = lambda x: np.fft.rfft2(x, (H_, W_)); G = lambda a, b: np.fft.irfft2(a * np.conj(b), (H_, W_)); fm, ft = F(im.astype(float)), F(tm.astype(float)); n = G(fm, ft); out = 0
    for c in range(3):
        t = np.where(tm, T[..., c], 0); i = np.where(im, I[..., c], 0); a, b = F(i), F(t); st, si = G(fm, b), G(a, ft); cov = G(a, b) - st * si / np.maximum(n, 1); vt = G(fm, F(t * t)) - st ** 2 / np.maximum(n, 1); vi = G(F(i * i), ft) - si ** 2 / np.maximum(n, 1); out = out + cov / np.sqrt(np.maximum(vt * vi, 1e-3 * n * n * 1e-3 + 1e-9))
    out = out / 3; out[n < 1000] = -1; out[~np.isfinite(out)] = -1; return out
T = np.log(np.maximum(P, .05)); rng = np.random.default_rng(1)
def forms(T, m):
    for t in range(8): a, b = (T.transpose(1, 0, 2), m.T) if t & 4 else (T, m); a, b = (a[::-1], b[::-1]) if t & 1 else (a, b); a, b = (a[:, ::-1], b[:, ::-1]) if t & 2 else (a, b); yield t, a, b
def look(name, I, im):
    r = [];
    for t, a, b in forms(T, ok): s = ncc(a, b, I, im); j = np.unravel_index(s.argmax(), s.shape); r.append((float(s[j]), t, int(j[0]), int(j[1])))
    r.sort(reverse=True); flag = "FOUND" if r[0][0] >= .3 and r[0][0] >= 1.5 * r[1][0] else ""; print(f"{name:28s} best {r[0][0]:.3f} (form {r[0][1]}, row {r[0][2]}, column {r[0][3]}), next form {r[1][0]:.3f} {flag}", flush=True)
I = rng.normal(size=(300, 300, 3)); I[100:100 + T.shape[0], 50:50 + T.shape[1]] = T + rng.normal(size=T.shape) * T[ok].std(); look("planted, noise as strong", I, np.ones(I.shape[:2], bool))
for k in B.files:
    I = B[k].astype(float); im = (I >= 0).all(2)
    if im.sum() < 1000: print(f"{k:28s} smaller than 1,000 pixels"); continue
    look(k, np.log(I.clip(0) + 8), im)
