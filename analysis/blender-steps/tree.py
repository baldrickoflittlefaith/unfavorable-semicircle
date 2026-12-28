"""S13: Remesh's tree with a side of its own for every axis.   nice PYTHON -B analysis/blender-steps/tree.py WORK > analysis/blender-steps/tree.txt"""
import sys, itertools; sys.path[:0] = ["analysis/blender-steps", "analysis/remesh-order"]; from gain import *; import rule
def tree(q, L, lev, top=False):
    """sum of gains (nats, not divided by n) of the boxes below; q is counted from the middle of this box, L its sides"""
    if len(q) < 40 or lev == 0: return 0.
    v, e = path(q, SG); a = np.r_[0, np.cumsum(e)]; t = max(v, 0.) * len(q); o = []
    for b in range(8):
        if e[b] >= 40: s = np.array([b >> 2 & 1, b >> 1 & 1, b & 1]) * 2 - 1; o.append((b, tree(q[a[b]:a[b + 1]] - s * L / 4, L / 2, lev - 1), e[b]))
    return (o if top else t + sum(x[1] for x in o))
def halves(q, L, lev=5):
    o = tree(q, np.array(L, float), lev, True); f = lambda k: sum(x[1] for x in o if x[0] % 2 == k) / max(1, sum(x[2] for x in o if x[0] % 2 == k)); return f(0), f(1)
G = [4.5 * 2 ** (k / 3) for k in range(11)]
def run(q, t, Gx=G):
    T = {L: halves(q, L) for L in itertools.product(Gx, G, G)}; a = max(T, key=lambda L: T[L][0]); b = max(T, key=lambda L: T[L][1]); iso = max((T[(x, x, x)][1] for x in G[:5])); f = lambda L: tuple(round(x, 1) for x in L); print(f"{t}: even octants choose {f(a)} with {T[a][0]:.2f}, test on odd {T[a][1]:.2f}; odd choose {f(b)} with {T[b][1]:.2f}; best equal sides on odd {iso:.2f}", flush=True); return T
def made(sq, r, n=128, D=7, want=19000):
    """OURS: a ball with random inner sheets, squeezed by sq (three numbers) before Remesh, stretched back"""
    P = []; K = []; R0 = rule.remesh(D); g = np.stack(np.meshgrid(*[np.arange(n + 1.)] * 3, indexing="ij"), -1) - n / 2; from scipy.ndimage import zoom, gaussian_filter; f = gaussian_filter(r.normal(size=(n + 1,) * 3).astype(np.float32), 1.5 if min(sq) == 1 else 1.); rad = np.sqrt((g / np.array(sq)) ** 2 @ np.ones(3)); s = (rad < n * .45) & (f > 0)
    for d in range(3): A = [slice(0, n)] * 3; B = list(A); B[d] = slice(1, n + 1); w = np.argwhere((s[tuple(A)] != s[tuple(B)]) & (R0[d] >= 0)); P.append(w + .5 * np.eye(3)[d] - n / 2); K.append(R0[d][tuple(w.T)])
    P = np.concatenate(P)[np.argsort(np.concatenate(K))]; P = P[np.sort(r.choice(len(P), min(want, len(P)), False))] / np.array(sq); return P / P.std() * 1.18 + r.normal(0, .35, P.shape)
if __name__ == "__main__":
    S = sys.argv[1]; Z = np.load(S + "/parts.npz"); r = np.random.default_rng(5); F = np.load(S + "/gain.npz"); np.set_printoptions(precision=2, suppress=True)
    run((Z["rest"].mean((0, 2)) - F["restc"]) @ F["restR"], "STEM's ball")
    run((Z["lump"].mean((0, 2)) - F["lumpc"]) @ F["lumpR"], "STEM's lump")
    run(made((1, 1, 1), r), "OURS, equal sides"); run(made((1, .25, .25), r), "OURS, squeezed 4 to 1 in y and z")
