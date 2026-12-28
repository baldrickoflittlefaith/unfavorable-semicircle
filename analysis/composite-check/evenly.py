"""Were frames left out of (or doubled in) a picture at an even pace, as a change of frame rate does? Pixel i is laid on frame floor(i x ratio + start), with ratio = frames / pixels used, and the start tried from -3 to 3.
Rival: the same number of frames cut off at the end, or left out at the ends of the rows (each row then starts one true row further). All three are scored on every pixel.
OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/evenly.py > analysis/composite-check/evenly.txt"""
import sys; sys.path.insert(0, "analysis/composite-check")
from lib import *
for f, v, o in (("LOCK_composite.full.png", "one-offs/lock.rgb", "RGB"), ("LOCK_composite197.png", "one-offs/lock.rgb", "RGB"), ("RELOCK_composite.png", "one-offs/relock.rgb", "RGB"), ("JALVINSACH_composite.png", "one-offs/jalvinsach.rgb", "BGR"), ("BROTHER_composite.full.png", "series/brother-*.rgb", "RGB"), ("HARVEST_composite.png", "one-offs/harvest.rgb", "RGB"), ("Harvest_composite_by_hellajt.png", "one-offs/harvest.rgb", "RGB"), ("SLIM_composite.full.png", "series/slim-*.rgb", "RGB"), ("RAPID_composite.png", "one-offs/rapid.rgb", "RGB"), ("GOLDEN.png", "one-offs/golden.rgb", "RGB")):
    P, ok = pic(D + f); V = rgb(v); h, w = ok.shape; x = P.reshape(-1, 3)[:, ["RGB".index(c) for c in o]]; m = ok.ravel(); n = int(np.flatnonzero(m)[-1]) + 1; i = np.flatnonzero(m[:n]); out = []
    for name, ratio in (("evenly", None), ("none left out", 1.), ("at the ends of rows", "rows")):
        best = None
        rs = [1.] if ratio == 1. else [len(V) / n * (1 + d) for d in np.arange(-4e-4, 4.1e-4, 1e-5)] if ratio is None else [(h_ := len(V) / n * w)]
        for r in rs:
            for s in np.arange(-3, 3.01, .25):
                j = np.floor(i * r + s).astype(int) if ratio != "rows" else np.floor(i // w * r + s).astype(int) + i % w
                j = np.clip(j, 0, len(V) - 1); c = float(np.abs(x[i[::7]] - V[j[::7]]).mean())
                if best is None or c < best[0]: best = (c, r, s, j)
        if ratio is None:                                                 # two at a time, half as often
            for T in 2 * n / max(1, abs(len(V) - n)) * (1 + np.arange(-.03, .0301, .0005)) if len(V) > n else []:
                for s in np.linspace(0, T, 24, endpoint=False):
                    j = np.clip(i + 2 * np.floor((i + s) / T).astype(int), 0, len(V) - 1); c = float(np.abs(x[i[::7]] - V[j[::7]]).mean())
                    if c < best[0]: best = (c, T, s, j); name = "evenly, two at a time"
        c, r, s, j = best; out.append(f"{name}: difference {np.abs(x[i] - V[j]).mean():.2f}, likeness {np.mean([corr(x[i, k], V[j, k]) for k in range(3)]):.4f}, share within 24 levels {(np.abs(x[i] - V[j]).max(1) <= 24).mean():.4f} (ratio or step {r:.5f}, start {s:+.2f})")
    print(f"\n{f}: {w} x {h}, {n} pixels used, {len(V)} frames, {len(V) - n:+d}\n   " + "\n   ".join(out), flush=True)
