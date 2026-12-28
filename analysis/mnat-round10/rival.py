"""rival.py WORK OUT.png PATTERN... : what the codec alone makes. For each video a stretch is built anew from its own flat colours and random dots, coded with VP8, and judged as the real one. Marks: CHECKS.txt. Made by this project; nothing in these made videos comes from the maker."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, pathlib, glob; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from sheets import *
Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; rng = np.random.default_rng(5); rows = []; LIM = {}
if sys.argv[-1] == "altref": sys.argv.pop(); import plants; plants.EXTRA += ["-auto-alt-ref", "1", "-lag-in-frames", "25", "-arnr-maxframes", "15", "-arnr-strength", "6", "-arnr-type", "3"]
for p in glob.glob(str(D/"sweep-*.tsv")):
    for l in open(p): v = l.split("\t"); LIM[v[0]] = float(v[3])
for pat in sys.argv[3:]:
    f = (glob.glob(Y+pat)+glob.glob(pat))[0]; codec, W, H, fps, du = info(f); N = 30000; r = stats(D, f, D/"rv.st"); cuts, sc = scale(r); m, w = units(r); T = r["t"].copy(); del r; lim = LIM.get(f, 2.5); hits = np.flatnonzero(m > lim)
    a = 0 if len(T) <= N+100 else int(np.clip(hits[np.argmax([((hits >= h) & (hits < h+N)).sum() for h in hits])]-50, 0, len(T)-N-10)); x = cut(f, max(0, T[a]-.4/fps), N, W, H); n = len(x); w2, h2 = (W+1)//2, (H+1)//2; k0, k1 = W*H, W*H+w2*h2
    M = [np.median(x[:, s], 1).astype("u1") for s in (slice(0, k0), slice(k0, k1), slice(k1, None))]; y8 = x[:, :k0].reshape(n, H, W).astype("i2"); dv = np.abs(y8-M[0][:, None, None]); pk = dv[:, 1:-1, 1:-1]; dots = np.mean([((pk[i] > 25) & (pk[i] >= np.maximum.reduce([dv[i, :-2, 1:-1], dv[i, 2:, 1:-1], dv[i, 1:-1, :-2], dv[i, 1:-1, 2:]]))).sum() for i in range(0, n, max(1, n//500))])*W*H/((W-2)*(H-2))
    y = np.concatenate([np.repeat(M[0][:, None], k0, 1), np.repeat(M[1][:, None], w2*h2, 1), np.repeat(M[2][:, None], w2*h2, 1)], 1); c = rng.poisson(dots, n); i = np.repeat(np.arange(n), c); j = rng.integers(0, k0, len(i)); y[i, j] = rng.integers(16, 236, len(i)); o = D/"rv.webm"; want = size(f, T[a], n); got = code(y, W, H, fps, codec, want, o); q = stats(D, o, D/"rv.st"); s = sc[min(len(sc)-1, int(np.searchsorted(cuts, a+n/2, "right"))-1)]; z = height(q["s"], cls(q), s); z = z.max(1); z[:3] = 0; h2_ = np.flatnonzero(z > lim); real = ((m[a:a+n] > lim).sum())
    black = lambda v, h: np.mean([abs(int(v[i])-int(v[i-1])) > 60 for i in h if 0 < i < len(v)]) if len(h) else float("nan"); rh = np.flatnonzero(m[a:a+n] > lim)
    print("%-24s frames %d from %.0f s, dots a frame %.1f, bytes made/asked %.2f | limit %.2f | real passes %d, made passes %d | share directly behind a jump of over 60 levels: real %.2f, made %.2f, all frames %.2f" % (pathlib.Path(f).stem[:-12], n, T[a], dots, got/want, lim, real, len(h2_), black(M[0], rh), black(M[0], h2_), black(M[0], range(1, n))), flush=True)
    R = [tiles(x[i-1:i+2], W, H)[0] for i in rh[np.argsort(-m[a:a+n][rh])][:16] if 0 < i < n-1]; b = cut(o, 0, n, W, H); S = [tiles(b[i-1:i+2], W, H)[0] for i in h2_[np.argsort(-z[h2_])][:16] if 0 < i < len(b)-1]
    for t in (R, S): im = Image.new("RGB", (16*103, 103), (255, 255, 255)); [im.paste(q_, (k*103, 0)) for k, q_ in enumerate(t)]; rows.append(np.asarray(im))
Image.fromarray(np.concatenate(rows)).save(sys.argv[2])
