"""LOCUS and STEM: do six frames hold one colour, or the points of a small face? The marks are in CHECKS.txt, part 1 and the part on triangle pairs.
nice PYTHON -B analysis/slim-order/locus.py WORK > analysis/slim-order/locus.txt      WORK: folder for temporary files"""
import sys, os, glob, subprocess, itertools, warnings, numpy as np
warnings.filterwarnings("ignore"); np.set_printoptions(precision=3, suppress=True, linewidth=200); W = sys.argv[1]; raw = lambda n: np.fromfile(f"viewer/composites/{n}.rgb", np.uint8).reshape(-1, 3).astype(np.float32)
A = "archive-org/unfavorablesemicircle_201912/youtube2"; PAIRS = list(itertools.combinations(range(6), 2)); H8 = [((0, 1, 2, 3), (4, 5, 6, 7)), ((4, 5, 6, 7), (0, 1, 2, 3))]
def groups(P, start): m = (len(P) - start) // 6; g = P[start:start + 6 * m].reshape(m, 6, 3).copy(); g[g.max(2) < 60] = np.nan; return g
def turn(X, Y):
    """best turn or mirror from Y to X, no stretch; worst tenth left out, six times"""
    ok = ~np.isnan(X[:, 0] + Y[:, 0]); use = ok
    for k in range(7):
        ca, cb = X[use].mean(0), Y[use].mean(0); u, s, vt = np.linalg.svd((Y[use] - cb).T @ (X[use] - ca)); R = u @ vt; e = np.linalg.norm((Y - cb) @ R + ca - X, axis=1)
        if k < 6: use = ok & (e <= np.percentile(e[use], 90))
    return R, ca, cb, float(np.median(e[ok]))
def back(G):
    M = [np.nanmean(g, 1) for g in G]; out = [G[0]]; miss = []
    for g, m in zip(G[1:], M[1:]): R, ca, cb, e = turn(M[0], m); out.append(((g - cb) @ R + ca).astype(np.float32)); miss.append("%.2f %s" % (e, "mirrored" if np.linalg.det(R) < 0 else "turned"))
    print("    carried back; miss of the group averages, levels:", ", ".join(miss)); return np.stack(out)
def plane(S):
    c = np.nanmean(S, (0, 2)); n = np.full(c.shape, np.nan); x = np.cross(c[:-2] - c[1:-1], c[2:] - c[1:-1]); l = np.linalg.norm(x, axis=1); x[l < .5] = np.nan; n[1:-1] = x / l[:, None]; return n
def product(x):
    ok = ~np.isnan(x); k = ok.sum(0); y = np.where(ok, x, 0.); return np.where(k > 1, (y.sum(0) ** 2 - (y ** 2).sum(0)) / np.maximum(k * (k - 1), 1), np.nan)
def table(S, halves, sel=slice(None)):
    V, Wt, se = {}, {}, {}; N = [plane(S[list(o)]) for _, o in halves]
    for i, j in PAIRS:
        d = S[:, :, i] - S[:, :, j]; v = sum(product(d[..., c]) for c in range(3))[sel]; w = np.nanmean([product(np.einsum("kgc,gc->kg", d[list(a)], n)) for (a, _), n in zip(halves, N)], 0)[sel]
        V[i, j] = np.nanmean(v); Wt[i, j] = np.nanmean(w); se[i, j] = np.nanstd([np.nanmean(q) for q in np.array_split(w, 200)]) / 200 ** .5
    return V, Wt, se
def show(name, T, held=None):
    V, Wt, se = T; row = lambda t, f: print("    " + t.ljust(14) + " ".join("%7s" % f(p) for p in PAIRS)); print(name); row("places", lambda p: f"{p[0]+1}-{p[1]+1}"); row("R, levels", lambda p: "%.3f" % max(V[p], 0) ** .5); row("W, levels^2", lambda p: "%.4f" % Wt[p]); row("its error", lambda p: "%.4f" % se[p])
    big = max(Wt.values()); a, r = min((Wt[i, i + 1], i) for i in range(5)); keep = [x for x in range(6) if x != r + 1]; close = Wt[keep[0], keep[-1]]
    v = "OUTLINE" if big >= .06 and (held is None or big >= 5 * held) and a < big / 4 and close < big / 4 else "HELD" if big < .01 or (held is not None and big < 3 * held) else "NEITHER"
    o = min(x for p, x in Wt.items() if p not in ((2, 3), (0, 5))); t = r == 2 and Wt[2, 3] < o / 4 and Wt[0, 5] < o / 4
    print(f"    largest W {big:.4f}; smallest neighbouring pair {r+1}-{r+2}: {a:.4f}; first-last of the rest: {close:.4f} -> {v}; pattern 1 2 3 3 4 1 (3-4 {Wt[2,3]:.4f}, 1-6 {Wt[0,5]:.4f}, smallest other {o:.4f}): {'YES' if t else 'NO'}", flush=True); return big, keep
def shape(S, keep):
    d = lambda a, b: S[:, :, keep[a]] - S[:, :, keep[b]]
    def dot(x, y):
        ok = ~np.isnan(x[..., 0] + y[..., 0]); x, y = np.where(ok[..., None], x, 0.), np.where(ok[..., None], y, 0.); n = ok.sum(0); q = (x.sum(0) * y.sum(0)).sum(1) - (x * y).sum((0, 2)); u = n > 1; return float((q[u] / (n * (n - 1))[u]).mean())
    r = lambda x: max(dot(x, x), 0) ** .5; bend = (d(0, 1) + d(2, 3)) / 2                       # (1+3)/2 - (2+4)/2
    print("    root mean square, levels: diagonals 1-3 %.3f, 2-4 %.3f; sides %s; between the middles of the diagonals %.3f; first to last %.3f" % (r(d(0, 2)), r(d(1, 3)), " ".join("%.3f" % r(d(*p)) for p in ((0, 1), (1, 2), (2, 3), (3, 0))), r(bend), r(d(0, 4))))
def read(f, n=None):
    q = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-i", f, *(["-frames:v", str(n)] if n else []), "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout; x = np.frombuffer(q, np.uint8).reshape(-1, 2500, 3); return x.mean(1).astype(np.float32), float(np.median(x[:3000].std(1)))
def encode(name, fr, grain, kbit):
    """own test: 50 x 50 frames of one colour with grain, VP8, read back as frame averages"""
    f = f"{W}/{name}.webm"; rng = np.random.default_rng(5); p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "50x50", "-r", "30", "-i", "-", "-c:v", "libvpx", "-b:v", f"{kbit}k", "-g", "128", "-auto-alt-ref", "1", "-lag-in-frames", "16", "-threads", "1", "-pix_fmt", "yuv420p", f], stdin=subprocess.PIPE)
    for a in range(0, len(fr), 2000): x = np.rint(fr[a:a + 2000])[:, None]; p.stdin.write(np.clip(np.rint(x + rng.normal(0, grain, (len(x), 2500, 1))), 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait() == 0; return read(f)
def keys(f):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=flags", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.split(); return np.array([x.startswith("K") for x in o])
path = lambda v: glob.glob(f"{A}/*LOCUS {v}-*.webm")[0]
if __name__ == "__main__":
    x, grain = read(path(0), 3000); print("LOCUS 0, first 3,000 frames: spread of the pixels inside a frame, middle %.2f levels; our reading and the saved colours are %.2f levels apart" % (grain, np.abs(x - raw("series/locus-0")[:3000]).mean()))
    G = [np.concatenate([groups(raw(f"series/locus-{2*k+e}"), 1)[:131025] if len(raw(f"series/locus-{2*k+e}")) > 786150 else groups(raw(f"series/locus-{2*k+e}"), 1) for e in (0, 1)]) for k in range(8)]; print("LOCUS, eight copies,", [len(g) for g in G], "groups"); S = back(G); mean = np.nanmean(S, (0, 2)); np.save(W + "/locus-mean.npy", mean)
    m = 10000; av = mean[:m].copy(); av[np.isnan(av[:, 0])] = np.nanmean(av, 0); rng = np.random.default_rng(2); u = rng.normal(size=(m, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(u, rng.normal(size=(m, 3))); v /= np.linalg.norm(v, axis=1)[:, None]; sq = np.stack([u, v, -u, -u, -v, u], 1); T = {}
    for nm, off in (("held", 0 * sq), ("outline", sq)):
        cs = []
        for k in range(8): R, ca, cb, _ = turn(mean, np.nanmean(G[k], 1)); y, sp = encode(f"test-{nm}-{k}", ((av[:, None] + off - ca) @ R.T + cb).reshape(-1, 3), grain, 40); cs.append(groups(y, 0))
        print(f"OUR TEST {nm.upper()}: {os.path.getsize(f'{W}/test-{nm}-0.webm') * 8 / 2e6:.0f} kbit a second (LOCUS 40), spread inside a frame {sp:.2f}"); T[nm] = back(cs)
    held, _ = show("OUR TEST HELD (one colour six times, encoded by us)", table(T["held"], H8)); _, kp = show("OUR TEST OUTLINE (squares put in by us, 1 level middle to corner, 1 2 3 3 4 1)", table(T["outline"], H8), held); shape(T["outline"], kp)
    r = 49032; g = groups(raw("one-offs/stem"), 0); print("STEM, three rounds"); s = back([g[7 + k * r:(k + 1) * r] for k in range(3)]); _, ks = show("STEM", table(s, [((0, 1), (2,)), ((0, 2), (1,)), ((1, 2), (0,))]), held); shape(s, ks)
    big, kl = show("LOCUS", table(S, H8), held); shape(S, kl); n = S.shape[1]
    for q in range(4): show(f"LOCUS, quarter {q+1} of the list", table(S, H8, slice(q * n // 4, (q + 1) * n // 4)), held)
    K = np.stack([np.concatenate([np.pad(keys(path(2 * k + e))[1:], (0, 6))[:6 * 131025].reshape(-1, 6) for e in (0, 1)]) for k in range(8)])
    print("key frames: %d; by place in six" % K.sum(), K.sum((0, 1))); Z = S.copy(); Z[K[:, :n].any(2)] = np.nan; show("LOCUS, groups with a key frame left out", table(Z, H8), held)
