"""Does the oldest public LOCK composite show pixels our copy of the video does not?"""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[2])
import numpy as np, sys
from PIL import Image
R = PROJECT + "/"; P = np.asarray(Image.open(R + "sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).reshape(-1, 3).astype(float); un = np.ones(62500, bool); un[np.floor(np.arange(49342) * 19 / 15 + .35).astype(int)] = 0
for f in ("sources/community-wiki/docs/LOCK_composite.full.png", "sources/web-finds/tomasf.se/20170917222758_LOCK_composite.png", "sources/web-finds/tomasf.se/20180317195452_RELOCK_composite.png"):
    a = np.asarray(Image.open(R + f).convert("RGBA")); x = a[..., :3].reshape(-1, 3).astype(float); o = a[..., 3].reshape(-1) > 0; print("\n" + f, a.shape, "opaque", o.sum(), "first/last", np.flatnonzero(o)[[0, -1]])
    N = o.sum(); x = x[:N]; print("  size implied if 38 a second:", round(N * 38 / 30, 1), "  repeated neighbours among lit", (np.abs(np.diff(x, axis=0)).max(1)[x[1:].mean(1) > 40] == 0).mean().round(4))
    # follow it with a path: state = posted pixel, each step moves on by 0, 1, 2 or 3; cost = colour distance, capped
    W = 700; mid = np.arange(N) * 62500 / N; lo = np.clip((mid - W / 2).astype(int), 0, 62500 - W); INF = 1e12; C = np.full(W, 0.); back = np.zeros((N, W), np.int8); step = np.array([30., 0, 0, 30.])
    for j in range(N):
        d = np.minimum(np.abs(P[lo[j]:lo[j] + W] - x[j]).max(1), 60)
        if j:
            s = lo[j] - lo[j - 1]; prev = np.concatenate([np.full(4, INF), C, np.full(6, INF)]); best = np.full(W, INF); bk = np.zeros(W, np.int8)
            for k in range(4):
                v = prev[4 + np.arange(W) + s - k] + step[k]; m = v < best; best[m] = v[m]; bk[m] = k
            C = best + d; back[j] = bk
        else: C = d
    w = int(C.argmin()); path = np.zeros(N, int)
    for j in range(N - 1, -1, -1): path[j] = lo[j] + w; w = path[j] - back[j, w] - (lo[j - 1] if j else 0)
    e = np.abs(P[path] - x).max(1); L = P[path].mean(1) > 40; print("  path cost per pixel", round(C.min() / N, 3), " lit pixels matched within 12:", (e[L] <= 12).mean().round(4), " middle error", np.median(e[L])); st = np.bincount(np.diff(path), minlength=4); print("  steps of 0, 1, 2, 3:", st)
    s = np.unique(path[(e <= 12)]); sl = s[P[s].mean(1) > 40]; print("  posted pixels shown", len(s), " of them in no frame of ours", un[s].sum(), "; lit ones", len(sl), " in no frame of ours", un[sl].sum(), " of", (un & (P.mean(1) > 40)).sum())
    np.save(sys.argv[1] + "/path_" + f.split("/")[-1][:-4] + ".npy", path)
