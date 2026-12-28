"""DIAGONAL: how many different colours a second? Where its colour changes fall when frames are counted in twos, threes and so on, beside other videos.
Run from the project folder: nice python3 -I analysis/second-pages/diagonal.py > analysis/second-pages/diagonal.txt"""
import numpy as np
for v in ("one-offs/diagonal", "one-offs/jalvinsach", "one-offs/rapid", "one-offs/golden", "one-offs/bring", "one-offs/fold", "series/broad-0", "one-offs/stem", "one-offs/cullet"):
    x = np.fromfile(f"viewer/composites/{v}.rgb", np.uint8).reshape(-1, 3).astype(int); d = np.abs(np.diff(x, axis=0)).max(1)
    print("==", v, len(x), "frames")
    for t in (0, 2, 6):
        k = np.flatnonzero(d > t) + 1; print(f"   changes over {t}: {len(k)};", " | ".join(f"by {m}: " + " ".join(f"{q:.3f}" for q in np.bincount(k % m, minlength=m) / len(k)) for m in (2, 3, 5, 6, 12)))
x = np.fromfile("viewer/composites/one-offs/diagonal.rgb", np.uint8).reshape(-1, 3).astype(int); d = np.abs(np.diff(x, axis=0)).max(1); k = np.flatnonzero(d > 6) + 1
print("DIAGONAL, share of changes over 6 on the best of three places, tenth by tenth of the video:")
for i in range(10):
    q = k[(k >= i * 4410) & (k < (i + 1) * 4410)]; b = np.bincount(q % 3, minlength=3); print("  ", b, "of", len(q))
