"""The row length to a fraction of a frame. A row of 197.4 frames makes ten rows of 1,974: the best distance near each whole number of rows, divided by
that number, gives the row more exactly the more rows are taken. Brightness; 1 = identical, 0 = unrelated. Repeats are taken out first (rivals.py).
Run from the project folder: OMP_NUM_THREADS=1 nice python3 -I analysis/true-sizes-page/rows.py > analysis/true-sizes-page/rows.txt"""
import glob, re, numpy as np
C = "viewer/composites/"; key = lambda p: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", p)]
def load(pat): return [np.fromfile(p, np.uint8).reshape(-1, 3) for p in sorted(glob.glob(C + pat), key=key) if "2b" not in p]
def undo(x, f, g):
    d = np.r_[False, np.abs(np.diff(x.astype(int), axis=0)).max(1) > 1]; R = [np.r_[False, np.diff(np.floor(np.arange(len(x)) * f / g + p + 1e-9).astype(int)) == 0] for p in np.arange(0, 1, 1 / 60)]
    return x[~min(R, key=lambda r: d[r].sum())]
def like(a, w): return float(np.corrcoef(a[:-w], a[w:])[0, 1])
for n, pat, f, g, w, first in (("LOCK", "one-offs/lock.rgb", 0, 30, 197.36, 0), ("BRILL 49999", "one-offs/brill-49999-long.rgb", 0, 30, 789.5, 0), ("BRINE 0", "brine/0.rgb", 0, 30, 540.5, 0), ("CLEAN 0", "series/clean-0.rgb", 0, 30, 495.5, 0), ("BRING", "one-offs/bring.rgb", 0, 30, 73.5, 0),
        ("GOLDEN", "one-offs/golden.rgb", 0, 30, 769, 0), ("RAPID", "one-offs/rapid.rgb", 0, 30, 500, 1), ("REVI", "one-offs/revi.rgb", 25, 30, 32, 0), ("GEN", "one-offs/gen.rgb", 25, 30, 240, 0), ("PORT", "one-offs/port.rgb", 25, 30, 332, 0), ("JALVINSACH", "one-offs/jalvinsach.rgb", 0, 30, 1000, 0)):
    x = np.concatenate([undo(v, f, g) if f else v for v in load(pat)])[first:]; a = x.astype(float).mean(1); out = []
    for k in (1, 2, 5, 10, 20, 40):
        if k * w > len(a) * .8: continue
        half = max(2, int(min(w / 3, 1.5 * k + 2))); R = np.arange(max(1, int(round(k * w)) - half), int(round(k * w)) + half + 1); s = [like(a, int(d)) for d in R]; i = int(np.argmax(s)); out.append(f"{k} rows {R[i]} = {R[i] / k:.2f} each ({s[i]:.3f})")
    print(f"{n}: {len(a)} colours; " + "; ".join(out), flush=True)
print("49,921 divides by", [d for d in range(2, 49921) if 49921 % d == 0][:6], "| 1,540 x 384 =", 1540 * 384, "| 770 x 768 =", 770 * 768, "| 331 x 333 =", 331 * 333, "| 499 x 501 =", 499 * 501)
