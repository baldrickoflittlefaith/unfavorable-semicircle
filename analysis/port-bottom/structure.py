"""Places, brightness and rivals: columns of the breaks, remainders by 9, keyframes, neighbours, the area above. See CHECKS.txt, 4, 5 and B.
    python3 structure.py PORT.npy frames.npy VIDEO > structure.txt"""
import subprocess, sys
import numpy as np
p = np.load(sys.argv[1]).astype(int); c = np.load(sys.argv[2]).astype(int); rng = np.random.default_rng(1)
PUR = np.array([185, 17, 185]); s = p[327:332, :64]; pur = np.abs(s - PUR).max(-1) <= 40; blk = s.max(-1) < 55
print("THE STRIP, rows 327 to 331, columns 0 to 63: P purple, . black, a grey as 1 to 9 (tenths of 255)")
for r in range(5): print(f"  {327+r} " + "".join("P" if pur[r, i] else "." if blk[r, i] else str(min(9, int(s[r, i].mean() * 10 / 255))) for i in range(64)))
print("  colour spread (largest minus smallest channel) of the pixels that are neither purple nor black: largest", (s.max(-1) - s.min(-1))[~pur & ~blk].max(), "of", (~pur & ~blk).sum())
bk = np.where(pur, 0, 1); bk[2] = ~blk[2]
print("  breaks in each row (row 329: not black):", {327 + r: np.where(bk[r])[0].tolist() for r in range(5)})
cols = np.array([i for i in range(64) if bk[:, i].sum() >= 4]); print("  columns broken in 4 or 5 of the 5 rows:", cols.tolist(), [int(bk[:, i].sum()) for i in cols])
print("  their colours, rows 327 to 331:"); [print("   ", i, [tuple(v) for v in s[:, i].tolist()]) for i in cols]
nine = np.where(bk[4])[0]; print("\nROW 331:", len(nine), "places", nine.tolist(), "distances", np.diff(nine).tolist(), "colours", [tuple(v) for v in s[4, nine].tolist()])
print("  top row: separators", [int(k) for k in range(17, 81, 9)], "values", [tuple(p[0, k].tolist()) for k in range(17, 81, 9)])
def share(x, m): return np.bincount(np.asarray(x) % m).max()
def table(k, n=100000):
    d = np.argsort(rng.random((n, 64)), 1)[:, :k]; out = {}
    for m in range(5, 17): out[m] = np.stack([(d % m == r).sum(1) for r in range(m)], 1).max(1)
    return out
for nm, x in (("nine places of row 331", nine), ("columns broken in 4 or 5 rows", cols)):
    T = table(len(x)); ps = {m: (T[m] >= share(x, m)).mean() for m in T}
    print(f"  {nm}: largest number on one remainder by 9 is {share(x, 9)} of {len(x)}; chance {ps[9]:.4f}")
    lo = np.stack([np.array([(T[m] >= v).mean() for v in range(len(x) + 1)])[T[m]] for m in T], 1).min(1)
    b = min(ps, key=ps.get); print(f"    divisors 5 to 16 (added afterwards): lowest {ps[b]:.4f} at {b}; as low at some divisor in {(lo <= ps[b]).mean():.4f} of draws")
print("\nRIVALS")
last = 331 * 332 + nine[-1]; print(f"  end of video: the last of the nine is pixel {last}; {332*332-1-last} pixels follow it")
kf = [i for i, l in enumerate(subprocess.run(["ffprobe", "-v", "error", "-threads", "1", "-select_streams", "v:0", "-show_entries", "packet=pts,flags", "-of", "csv=p=0", sys.argv[3]], capture_output=True, text=True).stdout.split()) if "K" in l]
kp = np.array(sorted(kf)); g = np.diff(kp); print(f"  keyframes {len(kp)}; distance median {np.median(g):.0f}, from {g.min()} to {g.max()} (packet order)")
vid = lambda px: px // 5 * 6 + np.array([0, 1, 2, 3, 5])[px % 5]                  # the frame in the video of a kept pixel
assert (c[vid(np.arange(332 * 332))] == p.reshape(-1, 3)).all()
fr = vid(331 * 332 + nine); print("  video frames of the nine:", fr.tolist(), "distance to the nearest keyframe:", [int(np.abs(kp - f).min()) for f in fr])
def jump(px): a = p.reshape(-1, 3); return np.minimum(np.abs(a[px] - a[px-1]).max(1), np.abs(a[px] - a[px+1]).max(1))
print("  each place against the nearer of its two neighbours in time (largest channel):", jump(331 * 332 + nine).tolist())
up = p[320:327, :64].max(-1).mean(0); m = np.isin(np.arange(64), cols)
print(f"  area above (rows 320 to 326): mean lightest channel over the ten columns {up[m].mean():.1f}, over the other 54 {up[~m].mean():.1f}")
v = np.median(np.array([up[rng.permutation(64)[:len(cols)]].mean() for _ in range(20000)])); q = np.mean([up[rng.permutation(64)[:len(cols)]].mean() >= up[m].mean() for _ in range(20000)]); print(f"    as light or lighter in {q:.3f} of random choices of columns")
d = lambda a, b: np.abs(p[a, :64] - p[b, :64]).mean()
print("  mean change from one row to the next, columns 0 to 63:", {f"{r}-{r+1}": round(float(d(r, r + 1)), 1) for r in range(318, 331)})
w = p.max(-1) - 0; dist = np.abs(p - PUR).max(-1) <= 12
print(f"  pixels within 12 of (185 17 185): {dist.sum()} in the picture, {dist[327:, :64].sum()} of them in the strip; most in any one row outside it {max(dist[:327].sum(1).max(), dist[327:, 64:].sum(1).max())}")
