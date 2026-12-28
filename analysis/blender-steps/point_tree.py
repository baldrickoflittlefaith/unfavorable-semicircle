"""P1 and P2 for POINT.   nice PYTHON -B analysis/blender-steps/point_tree.py > analysis/blender-steps/point_tree.txt"""
import sys; sys.path[:0] = ["analysis/blender-steps", "analysis/remesh-order"]; import gain; from PIL import Image
import numpy as np; K = 77 / 1.2; gain.SG = 3 / K; from tree import *; import tree as tr, treefit as tf; tr.SG = tf.SG = 3 / K
# places are divided by K so that the programs for STEM's sizes can be used as they are
tr.path = tf.path = gain.path; r = np.random.default_rng(2); np.set_printoptions(precision=2, suppress=True, linewidth=170)
T = np.asarray(Image.open("sources/community-wiki/docs/POINT_composite.full.png").convert("RGBA")).reshape(-1, 4)[:5819 * 44].reshape(-1, 44, 4); ok = (T[..., 3] > 0).mean(1) > .5; P = np.median(T[..., :3], 1).astype(float)[ok]; X = P / K
def shell(n0=5804):
    n = 128; R0 = rule.remesh(7); g = np.stack(np.meshgrid(*[np.arange(n + 1.)] * 3, indexing="ij"), -1) - 64; from scipy.ndimage import gaussian_filter; f = gaussian_filter(r.normal(size=(n + 1,) * 3).astype(np.float32), 4); f /= f.std(); rad = np.linalg.norm(g, axis=-1); q = 22; s = (rad < q * (1 + .12 * f)) & (rad > q * .75) & (g[..., 2] > 0); Q = []; W = []
    for d in range(3): A = [slice(0, n)] * 3; B = list(A); B[d] = slice(1, n + 1); w = np.argwhere((s[tuple(A)] != s[tuple(B)]) & (R0[d] >= 0)); Q.append(w + .5 * np.eye(3)[d]); W.append(R0[d][tuple(w.T)])
    Q = np.concatenate(Q)[np.argsort(np.concatenate(W))]; print("   (Remesh list of ours:", len(Q), "faces)"); Q = (Q - Q.mean(0)) @ Ro.random(random_state=3).as_matrix().T; return Q / np.sqrt(Q.var(0).sum()) * 77 + r.normal(0, 1.7, Q.shape)
def walk():
    st = np.linalg.norm(np.diff(P, axis=0), axis=1) / 89; w = np.zeros((len(P), 3)); w[0] = (0, 0, 1); q = r.permutation(st); z = r.normal(size=w.shape)
    for i in range(1, len(P)): v = w[i - 1]; u = z[i] - (z[i] @ v) * v; v = v + u / np.sqrt(u @ u) * q[i - 1]; v = v / np.sqrt(v @ v); v[2] = abs(v[2]); w[i] = v
    return w * 89 * (1 + .1 * np.interp(np.arange(len(P)), np.arange(0, len(P) + 40, 40), r.normal(size=len(P) // 40 + 2)[:len(np.arange(0, len(P) + 40, 40))]))[:, None]
import numba as nb; sys.path.insert(0, "analysis/diagonal-order")
def lags(P, t=9.):
    n = len(P); H = np.c_[P, np.ones(n)]; o = []
    for k in range(1, n // 2):
        a, b = H[:-k], P[k:]; l = (np.arange(n - k) // 64) % 2 == 0; w = l.copy()
        for c in (60, 30, 20, 12, 9, 9):
            if w.sum() < 12: break
            M = np.linalg.lstsq(a[w], b[w], rcond=None)[0]; d = np.linalg.norm(a @ M - b, axis=1); w = l & (d < c)
        o.append((d[~l] < t).mean())
    o = np.array(o); i = np.argsort(-o)[:6]; return [(int(j) + 1, round(float(o[j]), 3)) for j in i], round(float(np.median(o)), 3)
if __name__ == "__main__":
    st = np.linalg.norm(np.diff(P, axis=0), axis=1); print("POINT: spread", P.std(0).round(1), "steps, middle", np.median(st).round(1))
    for nm, x in (("POINT", X), ("POINT backwards", X[::-1]), ("YES-control, OURS", shell() / K)): print(nm); tf.say(nm, x, tf.whole(x, r, 6000, 6, 200, 400))
    for k in range(10): x = walk() / K; tf.say(f"   walk {k}, OURS", x, tf.whole(x, r, 2000, 6, 100, 200))
    print("P2, share within 9 levels by the best rule, six best k, middle over all k:"); print("POINT", lags(P), flush=True)
    a = np.repeat(np.cumsum(r.normal(size=(2902, 3)), 0), 1, 0); a = a / a.std(0) * 40; print("OURS, second layer at 2,902 - 100", lags(np.r_[a[:2802] , a[:2802] * .75 + 5][:5804] + r.normal(0, 1.7, (5604, 3))))
