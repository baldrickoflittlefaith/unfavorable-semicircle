"""Measure 3 of CHECKS.txt: do the edges sit on the file's key frames?  Needs lists made by ffprobe (see log).  ... keyframes.py FOLDER"""
import sys, numpy as np
sys.path.insert(0, "analysis/stem-size"); from widths import load
for n in ("stem", "cullet"):
    L = [l.strip() for l in open(f"{sys.argv[1]}/{n}.flags") if l.strip()]
    if n == "cullet": L = [l for _, l in sorted((int(l.split(",")[0]), l) for l in L)]
    K = np.flatnonzero(["K" in l for l in L]); P = load(n); d = np.abs(np.diff(P, axis=0)).max(1); T = max(3, np.percentile(d, 95)); e = np.flatnonzero(d > T) + 1
    g, c = np.unique(np.diff(K), return_counts=True); o = np.argsort(-c)[:5]; print(f"{n.upper()}: {len(L)} packets, {len(P)} frames, {len(K)} key frames; commonest gaps {[(int(g[i]), int(c[i])) for i in o]}")
    print(f"  edges over {T:g}: {len(e)}; on a key frame {np.isin(e, K).mean():.3f}, key frames are {len(K) / len(L):.4f} of all; key frames that are edges {np.isin(K, e).mean():.3f}")
    for m in (6, 32, 64, 96, 128, 192, 384):
        h = np.bincount(e % m, minlength=m); o = np.argsort(-h)[:8]; print(f"  frame number mod {m}: fullest places " + ", ".join(f"{i} ({h[i] / len(e):.2f})" for i in o) + f"; even share would be {1 / m:.3f}")
