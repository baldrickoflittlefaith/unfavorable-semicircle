"""Shared parts: the calculated lists with their pieces, the reading of colors, the net of chart 3. Method and marks in CHECKS.txt."""
import os, subprocess, sys, itertools, pathlib, numpy as np
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; from scipy.spatial import cKDTree
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "remesh-order")); N = 256; MID = np.array([127.5, 127.5, 98.5]); CH = 29403
def five(x): return ((x > MID) * [4, 2, 1]).sum(1) < 5
class Calc:
    """NAME-mesh.npz: X middles in list order (nothing dropped), kept, piece (-1 = main), lin the grid edge, Q the corners"""
    def __init__(s, W, name):
        z = np.load(f"{W}/{name}-mesh.npz"); P = np.load(f"{W}/{name}-chart.npy").reshape(-1, 3); lo, hi = P.min(0), P.max(0); s.side = (hi - lo).max() / .9; s.org = (lo + hi) / 2 - s.side / 2; s.box = s.side / N
        s.Q = z["SV"][z["SF"]]; s.X = s.Q.mean(1); K = z["KV"][z["KF"]].mean(1); s.kept = cKDTree(K).query(s.X)[0] < .05; assert s.kept.sum() == len(K)
        b = (z["BV"][z["BF"]] - s.org) / s.box; c = b.mean(1); d = (b.max(1) - b.min(1)).argmin(1); e = np.floor(c + .01).astype(int); a = np.arange(len(e)); e[a, d] = np.floor(c[a, d] - .5 + .01); s.lin = ((d * N + e[:, 0]) * N + e[:, 1]) * N + e[:, 2]; assert len(np.unique(s.lin)) == len(s.lin)
        # pieces: first those in the five boxes, grouped as in analysis/fend-page/walk/pieces_test.py, then the rest
        s.piece = np.full(len(s.X), -1); f = five(s.X); n0 = 0
        for part in (f, ~f):
            w = np.where(~s.kept & part)[0]; p = cKDTree(s.X[w]).query_pairs(1.7, output_type="ndarray"); n, g = connected_components(coo_matrix((np.ones(len(p)), p.T), (len(w),) * 2), directed=False); s.piece[w] = g + n0; n0 += n
            if part is f: s.n5 = n
        s.n = n0; s.size = np.bincount(s.piece[~s.kept], minlength=n0)
def colors(q): y, u, v = (q[:, 0] - 16) * 255 / 219, (q[:, 1] - 128) * 255 / 224, (q[:, 2] - 128) * 255 / 224; return np.stack([y + 1.402 * v, y - .344136 * u - .714136 * v, y + 1.772 * u], 1)
def send(f, fr, seed, kbit=14.8, grain=2.5):
    """frames x 3 through a VP8 video of 50 x 50 with grain, as analysis/dual-faces/ourvideo.py; read back as averages of each frame"""
    rng = np.random.default_rng(seed); p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "50x50", "-r", "30", "-i", "-", "-c:v", "libvpx", "-b:v", f"{kbit}k", "-g", "128", "-auto-alt-ref", "1", "-lag-in-frames", "16", "-threads", "1", "-pix_fmt", "yuv420p", f], stdin=subprocess.PIPE)
    for a in range(0, len(fr), 2000): x = np.clip(np.rint(fr[a:a + 2000]), 0, 255)[:, None]; p.stdin.write(np.clip(np.rint(x + rng.normal(0, grain, (len(x), 2500, 1))), 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait() == 0; p = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-i", f, "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL); o = []
    while True:
        b = p.stdout.read(3750 * 4000)
        if not b: break
        x = np.frombuffer(b, np.uint8).reshape(-1, 3750); o.append(np.stack([x[:, :2500].mean(1), x[:, 2500:3125].mean(1), x[:, 3125:].mean(1)], 1))
    assert p.wait() == 0; os.remove(f); return colors(np.concatenate(o))
def net(c):
    """chart 3 read back: 100 x 100 points, each the average of its uses, as analysis/dual-faces/sheet_in.py; and the usual difference in blue between two uses of a point"""
    T = c.reshape(99, 99, 3, 3); S = np.zeros((100, 100, 3)); n = np.zeros((100, 100, 1)); D = (T[1:, :, 0, 2] - T[:-1, :, 1, 2], T[:, 1:, 2, 2] - T[:, :-1, 0, 2])       # point (r, c+1): first frame of (r, c), second of (r-1, c), third of (r, c+1)
    for j, (a, b) in enumerate(((0, 1), (1, 1), (0, 0))): S[a:a + 99, b:b + 99] += T[:, :, j]; n[a:a + 99, b:b + 99] += 1
    P = S / np.maximum(n, 1); i, j = np.where(n[..., 0] == 0); P[i, j] = (P[np.clip(i - 1, 0, 99), j] + P[i, np.clip(j - 1, 0, 99)]) / 2; P[..., 0] = np.linspace(0, 255, 100)[None]; P[..., 1] = np.linspace(0, 255, 100)[:, None]
    return np.clip(np.rint(P), 0, 255), np.sqrt(np.mean(np.concatenate([d.ravel() for d in D]) ** 2))
def fend(): r = np.concatenate([np.fromfile(HERE.parent.parent / f"viewer/composites/series/fend-{v}.rgb", np.uint8).reshape(-1, 3)[2:50002] for v in range(20)]).astype(float); return r[2 * CH:3 * CH], r[3 * CH:3 * CH + 303930 * 3].reshape(-1, 3, 3)
def chartframes(P): return np.stack([P[:99, 1:], P[1:, 1:], P[:99, :99]], 2).reshape(-1, 3)
