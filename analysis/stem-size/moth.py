"""Step 11 of CHECKS.txt."""
import sys, numpy as np
sys.path.insert(0, "analysis/stem-size"); from widths import link
for n in (0, 10, 20, 30, 40, 50):
    try: P = np.fromfile(f"viewer/composites/series/moth-{n}.rgb", np.uint8).reshape(-1, 3).astype(np.int16)
    except FileNotFoundError: print("MOTH", n, "no colour file"); continue
    d = np.abs(np.diff(P, axis=0)).max(1); e = np.flatnonzero(d > 8) + 1; e = e[e > 300]; h = np.bincount(e % 6, minlength=6); print(f"MOTH {n}: {len(P)} frames, {len(e)} steps over 8 levels; place in six " + " ".join(f"{v / max(1, len(e)):.2f}" for v in h) + "; in five " + " ".join(f"{v / max(1, len(e)):.2f}" for v in np.bincount(e % 5, minlength=5)))
    for lab, X in (("held colours, six frames each", P[h.argmax():][:(len(P) - 6) // 6 * 6].reshape(-1, 6, 3)[:, 3:].mean(1)), ("every frame", P)):
        r = link(X, 3000); pk = sorted((w for w in range(21, 2994) if r[w] == r[max(1, w - 6):w + 7].max()), key=lambda w: -r[w])[:8]; print(f"   {lab}: " + ", ".join(f"{w} ({r[w]:.3f})" for w in pk))
