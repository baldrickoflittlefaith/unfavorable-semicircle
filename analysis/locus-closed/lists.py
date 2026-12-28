"""The lists of this test: LOCUS (averaged over eight copies, or over four), and closed bodies made here and sent through video as LOCUS was. Writes WORK/NAME.npz.
Run: python3 lists.py WORK locus        first; writes the averaged squares, the halves and the places of missing frames
     python3 lists.py WORK NAME ...     NAME: Q1 Q2 (practice), P1 P2 P3 (planted), N1 N2 (no closed surface), T3 T1 (P3 and N1 through the video twice), all in the first eighth of the cube      runs ffmpeg"""
import subprocess, resource; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import sys, os, pathlib, warnings, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; os.chdir(ROOT); W = pathlib.Path(sys.argv[1]); sys.path[:0] = [str(ROOT / "analysis/slim-order"), str(ROOT / "analysis/remesh-order")]
import locus as lo; from rule import remesh
lo.W = str(W); warnings.filterwarnings("ignore"); SIDE = 158.11; H = SIDE / 128; MIRRORED = (1, 2, 4, 7); BACK = [0, 4, 2, 3, 1, 5]
def read(f, n=None):
    """analysis/slim-order/locus.py, read(), in pieces, since a whole film does not fit into memory"""
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-i", f, "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL); out = []
    while b := p.stdout.read(7500 * 2000): out.append(np.frombuffer(b, np.uint8).reshape(-1, 2500, 3).mean(1).astype(np.float32))
    assert p.wait() == 0; return np.concatenate(out), 0.
lo.read = read
def frame():
    """axes of the cube (rows) in red, green, blue, and its corner: analysis/remesh-order/data.py; the directions are those of analysis/locus-grid, written out"""
    M = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]]) @ np.array([[0.372596, -0.927993, -0.000349], [0.146938, 0.058626, 0.987407], [-0.916287, -0.367955, 0.158202]]); return M, np.array([1, -1, 1]) * np.array([-97.69, 120.39, -103.33])[[0, 2, 1]] - SIDE / 2
def four(f): return np.stack([f[:, 0], f[:, 1], f[:, 2:4].mean(1), f[:, 4]], 1)
def average(S, M, o, name, **more):
    """S: copies x squares x 6 x 3, carried back and with the corners the same way round"""
    out = {}
    for key, k in (("P", range(8)), ("A", range(4)), ("B", range(4, 8))): out[key] = (four(np.nanmean(S[list(k)], 0)) @ M.T - o).astype(np.float32)
    np.savez(W / f"{name}.npz", **out, **more); d = (out["A"] - out["B"]) / 2; m = d.mean(1); e = d - m[:, None]
    print(f"{name}: {len(m)} squares, without any color {int(np.isnan(out['P']).any((1, 2)).sum())}; half the difference of two halves, levels: middle {np.nanstd(m, 0).round(3)}, corner less middle {np.nanstd(e, (0, 1)).round(3)}; sides {np.nanmean(np.linalg.norm(out['P'] - np.roll(out['P'], 1, 1), axis=2)) / H:.2f} boxes", flush=True)
def real():
    G = [np.concatenate([lo.groups(lo.raw(f"series/locus-{2*k+e}"), 1) for e in (0, 1)]) for k in range(8)]; S = lo.back(G); del G; mean = np.nanmean(S, (0, 2)); np.save(W / "locus-mean.npy", mean)
    for k in MIRRORED: S[k] = S[k][:, BACK]
    np.savez_compressed(W / "missing.npz", nan=np.isnan(S[..., 0])); M, o = frame(); print("axes", M.round(4).tolist(), "corner", o.round(3)); average(S, M, o, "locus")
# ---- bodies on the 65 x 65 x 65 corners of the first eighth
n = 64; R = remesh(6); NK = int(R.max()) + 1; EDGE = np.empty((NK, 4), np.int64); q = np.argwhere(R >= 0); EDGE[R[tuple(q.T)]] = q; AX = EDGE[:, 0]; STEP = np.eye(3, dtype=np.int64)
from corners import NODE, LIST
KB, SB = 14, .5                                        # blocks in a small cube, and their size (inner radius in boxes): crowded as LOCUS, 55 squares in a full small cube
OFF = np.array([[NODE[d][LIST[s]] for s in (0, 1)] for d in range(3)]).astype(np.int64)      # axis, side, corner -> box, from the low end of the edge
GRID = np.stack(np.meshgrid(*[np.arange(65.)] * 3, indexing="ij"), -1)
def turn(r): a, b = np.linalg.qr(r.normal(size=(3, 3))); return a * np.sign(np.diag(b))
def field(name, r):
    X = GRID.reshape(-1, 3) - 32 - r.uniform(-1, 1, 3)
    if name == "P1":                                     # walls and arms
        v = 7 - np.linalg.norm(X, axis=1)
        for h in ((28, 9, 2.2), (28, 12, 1.6), (26, 3, 3), (24, 20, 1.3), (25, 2.5, 2.5), (27, 7, 1.5), (22, 18, 1.5)): Y = X @ turn(r); v = np.maximum(v, -np.max(np.abs(Y - np.array([h[0] / 2, 0, 0])) - np.array([h[0] / 2, h[1], h[2]]), 1))
        v = np.maximum(v, 1.6 - np.abs(np.linalg.norm(X, axis=1) - 21)); v = np.minimum(v, 28.5 - np.linalg.norm(X, axis=1))
    elif name in ("P2", "Q2"):                           # full of holes
        K = r.normal(size=(40, 3)); K *= (r.uniform(.45, .75, 40) / np.linalg.norm(K, axis=1))[:, None]; v = np.cos(X @ K.T + r.uniform(0, 6.28, 40)).sum(1) / 4.5 * 2; v = np.minimum(v, 27 - np.linalg.norm(X / [1, .85, .95], axis=1))
    else:                                                # small blocks in cubes of four boxes: analysis/remesh-order/dense.py
        g = np.stack(np.meshgrid(*[np.arange(16)] * 3, indexing="ij"), -1).reshape(-1, 3); c = (g + .5) * 4; c = c[(np.linalg.norm((c - 32) / [24.5, 19, 20.5], axis=1) < 1) & (r.random(len(c)) < .75)]; b = np.repeat(c, KB, 0) + r.uniform(-1.6, 1.6, (len(c) * KB, 3)); T = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 3 ** .5
        v = np.full((65, 65, 65), -3.)
        for p in b:
            A = T @ turn(r); a = np.maximum(np.floor(p).astype(int) - 2, 1); e = np.minimum(a + 6, 64); s = tuple(slice(*x) for x in zip(a, e)); v[s] = np.maximum(v[s], np.min(SB + (GRID[s] - p) @ -A.T, -1))
        v = v.ravel()
    v = v.reshape(65, 65, 65); v[[0, 64]] = v[:, [0, 64]] = v[:, :, [0, 64]] = -1; return np.where(v == 0, -1e-6, v)
def made(name):
    name = {"T3": "P3", "T1": "N1"}.get(name, name)       # the same bodies, sent through the video twice
    r = np.random.default_rng([ord(c) for c in ("P3" if name in ("N1", "N2") else name)]); v = field("P3" if name in ("N1", "N2", "Q1") else name, r); a = v[tuple(EDGE[:, 1:].T)]; b = v[tuple((EDGE[:, 1:] + STEP[AX]).T)]; on = (a > 0) != (b > 0); wind = (a <= 0).astype(int); t = a / np.where(a == b, 1, a - b)
    if name == "N1":
        u = np.random.default_rng(77); cube = ((EDGE[:, 1] // 4) * 16 + EDGE[:, 2] // 4) * 16 + EDGE[:, 3] // 4; o = np.lexsort((u.random(NK), cube)); first = np.searchsorted(cube[o], np.arange(4096)); place = np.arange(NK) - first[cube[o]]; on2 = np.zeros(NK, bool); on2[o] = place < np.bincount(cube[on], minlength=4096)[cube[o]]; on = on2; wind = u.integers(0, 2, NK); t = u.random(NK)
    k = np.where(on)[0]; w = wind[k]; box = EDGE[k, 1:][:, None] + OFF[AX[k], w]; f = (box[..., 0] * n + box[..., 1]) * n + box[..., 2]; V = np.zeros((n**3, 3)); c = np.zeros(n**3); np.add.at(V, f.ravel(), np.repeat(EDGE[k, 1:] + t[k][:, None] * STEP[AX[k]], 4, 0)); np.add.at(c, f.ravel(), 1); V[c > 0] /= c[c > 0][:, None]; P = V[f]
    if name == "N2": P = P + np.random.default_rng(5).uniform(-.5, .5, (len(P), 1, 3))
    return P * H, k, w, v > 0
def video(name):
    import time; P, k, w, ins = made(name); M, o = frame(); x = (P[:, [0, 1, 2, 2, 3, 0]] + o) @ M; F = np.load(W / "locus-mean.npy"); nan = np.load(W / "missing.npz")["nan"][:, 30000:30000 + len(P)]; S = []; M0 = None; print(name, len(P), "squares, share of the edges in full small cubes", flush=True); t = time.time()
    for c in range(8):
        g = np.concatenate([lo.groups(lo.raw(f"series/locus-{2*c+e}"), 1).mean(1) for e in (0, 1)]); A, ca, cb, _ = lo.turn(F, g); q = BACK if c in MIRRORED else [0, 1, 2, 3, 4, 5]; tag = f"v-{name}-{c}"
        y = ((x - ca) @ A.T + cb)[:, q].reshape(-1, 3)
        for _ in range(2 if name[0] == "T" else 1): y, _ = lo.encode(tag, y, 2.66, 40)
        kb = os.path.getsize(W / f"{tag}.webm") * 8 / (len(y) / 30) / 1000; os.remove(W / f"{tag}.webm"); z = y.reshape(-1, 6, 3)[:, q]; z[nan[c][:len(z)]] = np.nan; M0 = np.nanmean(z, 1) if c == 0 else M0; A, ca, cb, e = lo.turn(M0, np.nanmean(z, 1)); S.append(((z - cb) @ A + ca).astype(np.float32)); print(f"   copy {c+1}: {kb:.0f} kbit a second, miss {e:.2f}, {time.time()-t:.0f} s", flush=True)
    average(np.stack(S), M, o, name, truth=k, wind=w, inside=np.packbits(ins), clean=P.astype(np.float32))
if __name__ == "__main__":
    for name in sys.argv[2:]: real() if name == "locus" else video(name)
