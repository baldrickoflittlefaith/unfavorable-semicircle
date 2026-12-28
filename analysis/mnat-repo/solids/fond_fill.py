"""Second stage after fond_place.py: squares that do not join are taken out, then every free place of the list is filled with a square that lies between its neighbours in Remesh's order,
touches at least two boxes of the surface, and whose colours agree with the corners already known there. Colours with two of three numbers count as well. Run: python3 fond_fill.py WORK"""
from fond_place import *
z = np.load(sys.argv[1] + "/fond-place.npz"); inv = np.full(R.max() + 1, -1, np.int64); q = np.where(R.ravel() >= 0)[0]; inv[R.ravel()[q]] = q       # rank -> number of the edge, counted by its corner
def low(e):                                                # number by corner -> axis and low box, as in fond_order.py
    ax, x, y, w = np.unravel_index(e, R.shape); lo = np.stack([x, y, w], 1) - 1; lo[np.arange(len(lo)), ax] += 1; return ax, lo
AX, LO = low(inv); C6 = c.reshape(-1, 6, 3); LIT = C6 >= 12; CO = np.array([0, 1, 2, 2, 3, 0])
@nb.njit
def candidates(k0, k1, AX, LO, C6, LIT, CO, RING, WIND, two, V, N, O, n, M):
    F = len(k0); K = np.full((F, M), -1, np.int64); W = np.full((F, M), -1, np.int64); S = np.zeros((F, M)); L = np.zeros(F, np.int64)
    for i in range(F):
        for k in range(k0[i] + 1, k1[i]):
            ax = AX[k]; fs = np.empty(4, np.int64); kn = 0
            for j in range(4): b = LO[k] + RING[ax, j]; fs[j] = (b[0] * n + b[1]) * n + b[2]; kn += N[fs[j]] > 0
            if kn < 2: continue
            for w in two:
                t = 0.; m = 0.; bad = 0
                for j in range(6):
                    if LIT[i, j].sum() < 2: continue
                    f = fs[WIND[w, CO[j]]]; P = np.array([f // n**2 + .5, f // n % n + .5, f % n + .5]) - O; r2 = 0.; known = N[f] > 0; u = V[f] if known else P
                    a2 = 0.; b2 = 0.; 
                    for x in range(3):
                        if LIT[i, j, x]: a2 += C6[i, j, x] ** 2; b2 += u[x] ** 2; r2 += P[x] ** 2
                    e = 0.
                    for x in range(3):
                        if LIT[i, j, x]: e += (C6[i, j, x] / np.sqrt(a2) - u[x] / np.sqrt(b2)) ** 2
                    e = np.sqrt(e * r2) / (.3 if known else .7); t += min(e * e, 9.); m += 1; bad += e > 2.
                if m < 2 or bad > 1: continue
                s = 2. - t / m + .25 * kn
                if s > 0 and L[i] < M: K[i, L[i]] = k; W[i, L[i]] = w; S[i, L[i]] = s; L[i] += 1
        o = np.argsort(-K[i, :L[i]], kind="mergesort"); K[i, :L[i]] = K[i, :L[i]][o]; W[i, :L[i]] = W[i, :L[i]][o]; S[i, :L[i]] = S[i, :L[i]][o]
    return K, W, S, L
cor = np.stack([a, g[:, 1], d, g[:, 4]], 1); cor = cor / np.linalg.norm(cor, axis=2, keepdims=True)
rank = np.full(7600, -1); wind = np.full(7600, -1); lo = z["lo"]; k = lo.copy() + 1; k[np.arange(len(k)), z["ax"]] -= 1; rank[z["face"]] = R[z["ax"], k[:, 0], k[:, 1], k[:, 2]]; wind[z["face"]] = z["wd"]; two = np.unique(z["wd"])
def boxes(i): b = LO[rank[i]][:, None] + RING[AX[rank[i]][:, None], WIND[wind[i]]]; return (b[..., 0] * n + b[..., 1]) * n + b[..., 2]
def surface(i):
    f = boxes(i); V = np.zeros((n**3, 3)); N = np.zeros(n**3); ok_ = np.isfinite(cor[i][:, :, 0]); np.add.at(V, f[ok_], cor[i][ok_]); np.add.at(N, f[ok_], 1); q = N > 0; V[q] /= np.linalg.norm(V[q], axis=1, keepdims=True); return f, V, N
def misfit(f, V):                                          # distance of each known corner from the ray through its box, in boxes
    P = np.stack([f // n**2, f // n % n, f % n], -1) + .5 - O; t = (P * V[f]).sum(-1, keepdims=True); return np.linalg.norm(P - t * V[f], axis=-1)
def clean(need=1, main=False):
    for _ in range(6):
        i = np.where(rank >= 0)[0]; f, V, N = surface(i); e = np.sort(np.stack([f, np.roll(f, -1, 1)], 2).reshape(-1, 2), 1); kk = e[:, 0] * n**3 + e[:, 1]; u, iv, ct = np.unique(kk, return_inverse=True, return_counts=True)
        s = (ct[iv] >= 2).reshape(-1, 4).sum(1); m = np.where(N[f] > 0, misfit(f, V), 0).max(1); bad = (s < need) | (m > 1.0); rank[i[bad]] = -1
        if main:
            i = np.where(rank >= 0)[0]; f, V, N = surface(i); from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
            m_, lab = connected_components(coo_matrix((np.ones(3 * len(f)), (np.repeat(f[:, 0], 3), f[:, 1:].ravel())), (n**3,) * 2), False); l = lab[f[:, 0]]; rank[i[np.bincount(l)[l] < 30]] = -1
def report(t):
    i = np.where(rank >= 0)[0]; f, V, N = surface(i); e = np.sort(np.stack([f, np.roll(f, -1, 1)], 2).reshape(-1, 2), 1); u, ct = np.unique(e[:, 0] * n**3 + e[:, 1], return_counts=True); print(f"  {t}: squares {len(i)}, sides used once {(ct == 1).sum()}, twice {(ct == 2).sum()}, more often {(ct > 2).sum()}", flush=True)
clean(2, True); report("cleaned"); 
for t in range(16):
    have = np.where(rank >= 0)[0]; assert (np.diff(rank[have]) > 0).all(); free = np.where(rank < 0)[0]; pos = np.searchsorted(have, free); k0 = np.where(pos > 0, rank[have[np.maximum(pos - 1, 0)]], -1); k1 = np.where(pos < len(have), rank[have[np.minimum(pos, len(have) - 1)]], R.max() + 1)
    f, V, N = surface(have); K, W, S_, L = candidates(k0, k1, AX, LO, C6[free], LIT[free], CO, RING, WIND, two, V, N, O, n, 400); out = wchain(K, L, S_, R.max() + 2); w = np.where(out >= 0)[0]; rank[free[w]] = K[w, out[w]]; wind[free[w]] = W[w, out[w]]
    if t % 3 == 2: clean(2, True)
    report("round %d, %d added" % (t, len(w)))
clean(2, True); report("end"); i = np.where(rank >= 0)[0]; f, V, N = surface(i); np.savez(sys.argv[1] + "/fond-fill.npz", face=i, box=f, V=V, N=N, wd=wind[i], rank=rank[i])
print("placed by video:", np.bincount(i // 950, minlength=8), "of 950 each")
