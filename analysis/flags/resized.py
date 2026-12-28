"""T7: was the rectangle resized? The beat of the second difference across columns and rows.   nice python3 -B analysis/flags/resized.py > analysis/flags/resized.txt   (numpy)"""
import sys, numpy as np
sys.path.insert(0, "analysis/flags"); from rects import RH, RD, RN, RG, H
rng = np.random.default_rng(5); F = np.linspace(.04, .5, 400)
def beat(a, ax):
    a = np.moveaxis(a, ax, 0); d = np.log(np.abs(a[2:] - 2 * a[1:-1] + a[:-2]).mean(2) + .2).mean(1); d = d - np.convolve(np.pad(d, 5, mode="reflect"), np.ones(11) / 11, "valid"); E = np.exp(-2j * np.pi * np.outer(F, np.arange(len(d)))); s = lambda d: np.abs(E @ d) ** 2
    p = s(d); q = p / np.median(p); top = [s(rng.permutation(d)) for _ in range(500)]; bar = np.percentile([(t / np.median(t)).max() for t in top], [50, 99]); o = np.argsort(-q)[0]; return "peak %.1f at a period of %.2f pixels | shuffled: middle %.1f, 99%% below %.1f" % (q[o], 1 / F[o], *bar), d
def bil(p, f, h, w):
    rs = lambda n, N: (lambda v: (lambda m: m / m.sum(1, keepdims=True))(np.maximum(0, max(1 / f, 1) - np.abs(v[:, None] - np.arange(N) - .5))))((np.arange(n) + .5) / f); return np.einsum("ij,jkc,lk->ilc", rs(h, p.shape[0]), p, rs(w, p.shape[1])).round()
if __name__ == "__main__":
    dep = np.where(RD >= 0, RD, RH)
    for n, a in (("HARVEST", RH), ("DEPTH's copy", dep), ("GOLDEN", RG)):
        for ax, m in ((1, "across columns"), (0, "down the rows")): print("%-13s %-15s" % (n, m), beat(a, ax)[0])
    d = np.concatenate([np.fromfile(f"viewer/composites/series/dual-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(10)])[1::2][:769 * 769 - 1]; D = np.r_[d, d[-1:]].reshape(769, 769, 3).astype(float)
    for f in (.7, .85, 1.15, 1.3, 1.6):
        y, x = rng.integers(0, 600, 2); a = bil(D[y:y + int(99 / f) + 2, x:x + int(74 / f) + 2], f, 99, 74)
        for ax, m in ((1, "across columns"), (0, "down the rows")): print("DUAL resized by us to %.2f (period %.2f) %-15s" % (f, f, m) if f > 1 else "DUAL resized by us to %.2f (period %.2f) %-15s" % (f, 1 / (1 / f % 1) if 1 / f % 1 > 0 else 0, m), beat(a, ax)[0])
    np.set_printoptions(linewidth=220, precision=2, suppress=True); print("HARVEST, second difference across columns, by column:"); print(np.abs(RH[:, 2:] - 2 * RH[:, 1:-1] + RH[:, :-2]).mean((0, 2))); print("DEPTH's copy:"); print(np.abs(dep[:, 2:] - 2 * dep[:, 1:-1] + dep[:, :-2]).mean((0, 2))); print("HARVEST, down the rows:"); print(np.abs(RH[2:] - 2 * RH[1:-1] + RH[:-2]).mean((1, 2)))
