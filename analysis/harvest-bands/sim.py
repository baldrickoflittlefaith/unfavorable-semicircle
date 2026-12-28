"""Imitations of the bands: a slab with given sheets, as Remesh lists it, through VP8, read back. See CHECKS.txt. PYTHON -B analysis/harvest-bands/sim.py WORK"""
import sys; sys.path[:0] = ["analysis/harvest-bands", "analysis/blender-remesh"]
import subprocess, numpy as np, remesh as R, slab
SIX = [0, 1, 2, 2, 3, 0]
def listed(lower, upper, D=8, e=57.):
    "lower, upper: functions of red and green giving blue; the six points of each square, in list order"
    f = lambda p: np.maximum(np.maximum(np.abs(p[:, 0] - 60), np.abs(p[:, 1] - 60)) - e, np.maximum(lower(p[:, 0], p[:, 1]) - p[:, 2], p[:, 2] - upper(p[:, 0], p[:, 1])))
    g = lambda p: f(p.reshape(-1, 3)[:, [1, 2, 0]]).reshape(p.shape[:-1]); V, F, E = R.remesh(g, D, "smooth", scale=1., box=(slab.O, slab.O + slab.SIDE))
    return (V[F[:, SIX]].reshape(-1, 3) * slab.SIDE + slab.O)[:, [1, 2, 0]]
def rows(P):
    "70 rows of 700 whose starts are D = 6n + 1 apart, so that the lower sheet ends in row 675 as in HARVEST"
    n = np.flatnonzero(P[:, 2] > 10.3 + 1e-6); half = np.searchsorted(np.cumsum(P[:, 2] > 10.3) / max(1, (P[:, 2] > 10.3).sum()), .002); D = 6 * int(half / 45.6 / 6) + 1; i = (np.arange(70)[:, None] * D + np.arange(700)).clip(0, len(P) - 1); return P[i], D
def video(p, work, q, tag):
    "p: 70 x 700 x 3; the same as our reading of HARVEST gives"
    v = np.repeat(np.round(p).clip(0, 255).astype(np.uint8).reshape(70, 50, 14, 3), [1] * 7 + [2] + [1] * 6, axis=2).reshape(-1, 3); f = "%s/sim-%s.webm" % (work, tag); s = ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "50x50"]
    e = subprocess.Popen(["nice", "ffmpeg", "-nostdin", "-y", "-v", "error", *s, "-r", "15", "-i", "pipe:0", "-threads", "1", "-pix_fmt", "yuv420p", "-c:v", "libvpx", "-qmin", str(q), "-qmax", str(q), "-b:v", "2M", "-deadline", "good", "-cpu-used", "2", "-auto-alt-ref", "1", "-lag-in-frames", "16", f], stdin=subprocess.PIPE)
    for i in range(0, len(v), 750): e.stdin.write(np.broadcast_to(v[i:i + 750, None], (750, 2500, 3)).tobytes())
    e.stdin.close(); assert e.wait() == 0
    d = subprocess.Popen(["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE); o = []; yuv = []
    while len(b := d.stdout.read(3750 * 750)) >= 3750:
        a = np.frombuffer(b, np.uint8).reshape(-1, 3750); yuv.append(np.stack([np.median(a[:, :2500], 1), np.median(a[:, 2500:3125], 1), np.median(a[:, 3125:], 1)], 1))
    y = np.concatenate(yuv)[:52500]; Y, U, V = 1.164 * (y[:, 0] - 16), y[:, 1] - 128, y[:, 2] - 128
    x = np.stack([Y + 1.596 * V, Y - .391 * U - .813 * V, Y + 2.017 * U], 1).round().clip(0, 255).reshape(70, 750, 3)[:, [c for c in range(750) if c % 15 != 8]]
    return x, [(np.diff(y[:, k]) == 0).mean() for k in range(3)], subprocess.os.path.getsize(f) / 52500
def stats(x):
    "spread of the row means about their plane, lower and upper; roughness of 60-pixel pieces; second less first is not used"
    out = []
    z = np.minimum(x, [255, 255, 16]); res = []
    for s in (range(45), range(46, 70)):
        M = np.array([z[r].mean(0) for r in s]); A = np.c_[M[:, :2], np.ones(len(M))]; out.append((M[:, 2] - A @ np.linalg.lstsq(A, M[:, 2], rcond=None)[0]).std())
    for r in range(70):
        P = z[r, :660].reshape(11, 60, 3).mean(1); A = np.c_[P[:, :2], np.ones(11)]; res += list((P[:, 2] - A @ np.linalg.lstsq(A, P[:, 2], rcond=None)[0]) * np.sqrt(11 / 8))
    return out + [np.std(res)]
if __name__ == "__main__":
    from squares import pixels
    W = sys.argv[1]; real = pixels()[629:699]; print("real: spread of row means about the plane %.2f, %.2f; roughness %.2f" % tuple(stats(real)))
    L = listed(lambda r, g: 9.2 + 0 * r, lambda r, g: 11.3 + 0 * r); p, D = rows(L); print("flat slab: %d points, D %d" % (len(L), D)); best = []
    for q in (4, 8, 12, 16, 20, 26, 32):
        x, same, size = video(p, W, q, "q"); best.append((np.abs(np.array(same) - [.828, .938, .931]).sum(), q)); print("   quality %d: unchanged Y %.2f U %.2f V %.2f, %.0f bytes a frame; spreads %.2f, %.2f, roughness %.2f" % (q, *same, size, *stats(x)), flush=True)
    q = min(best)[1]; print("chosen quality", q); rng = np.random.default_rng(1); T = []
    for i in range(20):
        a, b, e = 9.2 + rng.uniform(-.5, .5), 11.3 + rng.uniform(-.5, .5), 57 + rng.uniform(-1, 1); x, _, _ = video(rows(listed(lambda r, g: a + 0 * r, lambda r, g: b + 0 * r, e=e))[0], W, q, "q"); T.append(stats(x))
    T = np.array(T); print("20 flat slabs: spread of row means %.2f to %.2f and %.2f to %.2f; roughness %.2f to %.2f" % tuple(np.array([T.min(0), T.max(0)]).T.ravel()))
