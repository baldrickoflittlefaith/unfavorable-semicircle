"""Do the rows of the flat pictures stand out against chance, slow drift and a repeated list? Marks: CHECKS.txt, written first.
Run from the project folder: OMP_NUM_THREADS=1 nice python3 analysis/composites-page/measure.py > analysis/composites-page/measure.txt"""
import glob, re, sys, numpy as np
C = "viewer/composites/"; rng = np.random.default_rng(0)
key = lambda p: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", p)]
def load(pat): return [np.fromfile(p, np.uint8).reshape(-1, 3).astype(np.float32) for p in sorted(glob.glob(C + pat), key=key) if "2b" not in p]
def once(x, f, g):
    """Takes out the repeated frames of a video made at f and saved at g: of 60 starting points, the one with the fewest colour changes where a repeat is due"""
    d = np.abs(np.diff(x, axis=0)).max(1) > 1
    reps = [np.diff(np.floor(np.arange(len(x)) * f / g + ph + 1e-9).astype(int)) == 0 for ph in np.arange(0, 1, 1 / 60)]
    r = min(reps, key=lambda r: d[r].sum()); return x[np.r_[True, ~r]]
def curve(a, longest):
    """correlation of the list with itself at every distance from 0 to longest"""
    a = a - a.mean(); n = len(a); m = 1 << int(n + longest).bit_length()
    return np.fft.irfft(np.abs(np.fft.rfft(a, m)) ** 2, m)[:longest + 1] / (a ** 2).sum() * n / np.arange(n, n - longest - 1, -1)
def corr(a, w): return float(np.corrcoef(a[:-w], a[w:])[0, 1])
def turned(a, w):
    """every row kept whole and turned round by a random amount; w may be a fraction"""
    e = np.r_[np.round(np.arange(0, len(a) / w) * w).astype(int), len(a)]
    return np.concatenate([np.roll(a[i:j], rng.integers(0, max(1, j - i))) for i, j in zip(e, e[1:])])
V = [("LOCK", "one-offs/lock.rgb", 0, 0, 197.36), ("RELOCK", "one-offs/relock.rgb", 0, 0, 197.36), ("BRILL 49999", "one-offs/brill-49999-long.rgb", 0, 0, 789.5), ("BRINE", "brine/*.rgb", 0, 0, 540.6),
     ("BROTHER", "series/brother-*.rgb", 23, 30, 512), ("HARVEST", "one-offs/harvest.rgb", 14, 15, 700), ("FOND", "series/fond-*.rgb", 4, 30, 200), ("GOLDEN", "one-offs/golden.rgb", 0, 0, 769),
     ("BROAD", "series/broad-*.rgb", 0, 0, 1000), ("JALVINSACH", "one-offs/jalvinsach.rgb", 0, 0, 1000), ("RAPID", "one-offs/rapid.rgb", 0, 0, 500), ("LOYAL", "one-offs/loyal.rgb", 0, 0, 256), ("CLEAN", "series/clean-*.rgb", 0, 0, 495.5),
     ("BRING", "one-offs/bring.rgb", 0, 0, 73.5), ("PORT", "one-offs/port.rgb", 25, 30, 332), ("RUN", "one-offs/run.rgb", 25, 30, 449), ("NODE", "one-offs/node.rgb", 25, 30, 699), ("CFO", "one-offs/cfo.rgb", 25, 30, 365), ("GEN", "one-offs/gen.rgb", 25, 30, 240),
     ("FOLD", "one-offs/fold.rgb", 0, 0, 0), ("DIAGONAL", "one-offs/diagonal.rgb", 0, 0, 0), ("STEM", "one-offs/stem.rgb", 25, 30, 0), ("DUAL", "series/dual-*.rgb", 15, 30, 0)]
if __name__ == "__main__":
    print("video | pixels | row | likeness at one row | best distance (its likeness) | best of 20 shuffled, any distance | 20 turned rows, at one row: highest | at 2, 5, 10, 25, 50 rows | marks 1 2 3")
    for n, pat, f, g, w in V:
        a = np.concatenate([once(x, f, g) if f else x for x in load(pat)]).mean(1); a = a.astype(np.float64)
        if n == "FOLD": a = a[1:]                                # its first frame is shown twice
        L = min(3400, len(a) // 3); c = curve(a, L); b = int(np.argmax(c[20:])) + 20
        sh = max(curve(rng.permutation(a), L)[20:].max() for _ in range(20))
        if not w: print(f"{n} | {len(a)} | none | - | {b} ({c[b]:.3f}) | {sh:.3f} | - | - | {'best distance above chance' if c[b] > sh else 'no distance above chance'}", flush=True); continue
        W = int(round(w)); r = corr(a, W); t = max(corr(turned(a, w), W) for _ in range(20))
        ks = [corr(a, int(round(k * w))) if k * w < len(a) * .9 else np.nan for k in (2, 5, 10, 25, 50)]
        print(f"{n} | {len(a)} | {w} | {r:.3f} | {b} ({c[b]:.3f}) | {sh:.3f} | {t:.3f} | {', '.join(f'{k:.2f}' for k in ks)} | {'yes' if r > sh else 'NO'} {'yes' if r > t else 'NO'} {'yes' if ks[2] < .9 * r else 'NO'}", flush=True)
    a = np.fromfile(C + "one-offs/lock.rgb", np.uint8).reshape(-1, 3).mean(1)
    print("\nLOCK, likeness at single distances: " + ", ".join(f"{d}: {corr(a, d):.2f}" for d in (50, 100, 150, 190, 196, 197, 198, 205, 250)), "| middle of 60 to 399:", round(float(np.median([corr(a, d) for d in range(60, 400)])), 3))
    print("LOCK, share of the 49,342 frames with a colour of their own:", len(np.unique(np.fromfile(C + "one-offs/lock.rgb", np.uint8).reshape(-1, 3), axis=0)), "different colours")
