"""1a: every block against the library at whole places of the grid, and the controls.   PY library.py WORK > library.txt ; writes library.tsv"""
from common import *; from scipy.signal import butter, sosfiltfilt
F = np.fromfile(W + "lib.dll", "u1").astype("f4"); T = F[:len(F) // 64 * 64].reshape(-1, 64)[:, ::-1].ravel(); n = 3900; so = butter(6, 2250, "low", fs=R, output="sos")
SH = np.arange(-2, 2.01, .25); lo, hi = -int(C0 // c) + 1, int((len(F) - C0) // c) - 2; ms = np.arange(lo, hi)
# block at output k holds source m: byte p = C0 + 5000 (P0 + m B) at its first moment (forwards), or p = C0 + 5000 (P0 + (m + 1) B) at its first moment, running down (turned)
def bank(G, off):
    p = np.round(C0 + 5000 * P0 + (ms + off) * c).astype(int); fr = C0 + 5000 * P0 + (ms + off) * c - p; i = p[:, None] + 8 + np.arange(n + 1)[None]; D = np.diff(G[np.clip(i, 0, len(G) - 1)], axis=1).astype("f4"); D /= np.sqrt(np.maximum((D ** 2).sum(1), n * 100.))[:, None]; return D, fr
def pieces(side):
    x = sosfiltfilt(so, np.array(A[:, side], float)); out = []
    for s in SH:
        t = P0 + np.arange(NB)[:, None] * B + (8 + s + np.arange(n + 1)[None]) / 5000; v = np.diff(np.interp(t.ravel() * R, np.arange(len(x)), x).reshape(NB, n + 1), axis=1)
        t = P0 + (np.arange(NB)[:, None] + 1) * B - (8 + s + np.arange(n + 1)[None]) / 5000; w = np.diff(np.interp(t.ravel() * R, np.arange(len(x)), x).reshape(NB, n + 1), axis=1)
        out.append([(q / np.sqrt((q ** 2).sum(1) + 1e-12)[:, None]).astype("f4") for q in (v, w)])
    return out
banks = {"whole": bank(F, 0)[0], "+0.9104": bank(F, .9104)[0], "+1/3": bank(F, 1 / 3)[0], "+2/3": bank(F, 2 / 3)[0], "64 turned": bank(T, 0)[0]}
res = {}
for side in (0, 1):
    X = pieces(side)
    for nm, D in banks.items():
        best = np.zeros(NB); bm = np.zeros(NB, int); bd = np.zeros(NB, int); bs = np.zeros(NB)
        for s, vw in zip(SH, X):
            for d, q in zip((1, -1), vw):
                for a in range(0, NB, 200):
                    S = q[a:a + 200] @ D.T; j = S.argmax(1); z = S[np.arange(len(j)), j]; u = np.arange(a, a + len(j)); g = z > best[u]; best[u[g]] = z[g]; bm[u[g]] = ms[j[g]]; bd[u[g]] = d; bs[u[g]] = s
        res[side, nm] = best, bm, bd, bs
with open(H + "/library.tsv", "w") as f:
    print("k side " + " ".join(f"{n_}_score {n_}_m {n_}_dir {n_}_shift".replace("64 turned", "64turned") for n_ in banks), file=f)
    for side in (0, 1):
        for k in range(NB): print(k, "LR"[side], *[f"{res[side, n_][0][k]:.4f} {res[side, n_][1][k]} {res[side, n_][2][k]} {res[side, n_][3][k]:.2f}" for n_ in banks], file=f)
for side in (0, 1):
    con = [res[side, q][0] for q in ("+1/3", "+2/3", "64 turned")]
    for nm in ("whole", "+0.9104"): v = res[side, nm][0]; ok = v > 1.1 * np.max(con, 0); print("LR"[side], nm, "found", ok.sum(), "of", NB, "; after 20:00", ok[int((1200 - P0) / B):].sum(), "of", NB - int((1200 - P0) / B))
    for i, q in enumerate(("+1/3", "+2/3", "64 turned")): v = con[i]; o = np.max([con[j] for j in range(3) if j != i] + [res[side, "+0.9104"][0] * 0], 0); print("   control", q, "above 1.1 x the other two controls:", (v > 1.1 * o).sum())
