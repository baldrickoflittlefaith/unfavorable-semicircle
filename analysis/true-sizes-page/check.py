"""Checks the tables on the wiki page "The pictures' true sizes" from the frame colours alone.
1. Pictures made SLOWER than they were saved: some frames must be repeats of the one before. At the speed on the page, how many of those frames change
   colour (any channel by more than 1 level), and how many would if changes fell anywhere? Repeats are then taken out, video by video, and the colours
   that are left are compared with themselves 20 to 3,400 places later (1 = same, 0 = no link; slow drift removed). The best distance is a row, or several.
2. Pictures saved as they were made: the same comparison, nothing taken out.
3. Pictures made FASTER: pixels are gone, so the saved row and the number of rows are measured, and the speed worked out.
4. BRINE and CLEAN: is each video a frame or two longer than its pixels need? Rows across the join between two videos would then be that much longer.
5. FEND, video by video.
6. Where the colour changes fall in a six-frame rhythm.
Run from the project folder: nice python3 -I analysis/true-sizes-page/check.py > analysis/true-sizes-page/check.txt"""
import glob, re, numpy as np
C = "viewer/composites/"; key = lambda p: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", p)]
load = lambda pat: [np.fromfile(p, np.uint8).reshape(-1, 3).astype(np.float32) for p in sorted(glob.glob(C + pat), key=key) if "2b" not in p]
def likeness(x, longest, hp=40):
    y = x.astype(np.float64); c = np.cumsum(np.pad(y, ((hp + 1, hp), (0, 0)), mode="edge"), 0); y = y - (c[2 * hp + 1:] - c[:-2 * hp - 1]) / (2 * hp + 1)
    y = y - y.mean(0); n = len(y); m = 1 << int(n + longest).bit_length()
    return sum(np.fft.irfft(np.abs(np.fft.rfft(y[:, c], m)) ** 2, m)[:longest + 1] / (y[:, c] ** 2).sum() for c in range(3)) / 3 * n / np.arange(n, n - longest - 1, -1)
def undo(x, f, g):
    d = np.abs(np.diff(x, axis=0)).max(1) > 1; best = None
    for ph in np.arange(0, 1, 1 / 60):
        s = np.floor(np.arange(len(x)) * f / g + ph + 1e-9).astype(int); r = np.diff(s) == 0; q = d[r].sum()
        if best is None or q < best[0]: best = (q, d.mean() * r.sum(), r)
    return x[np.r_[True, ~best[2]]], best[0], best[1]
def widths(k, W):
    ac = likeness(k, min(3400, len(k) // 3)); o = np.argsort(-ac[20:])[:4] + 20
    return "best " + ", ".join(f"{i} ({ac[i]:.3f})" for i in o) + (f"; at {W} {ac[W]:.3f}, beside it {ac[W - 1]:.3f} and {ac[W + 1]:.3f}, two rows {ac[2 * W]:.3f}; {len(k) / W:.3f} rows" if W else "") + f"; middle of all, sign ignored, {np.median(np.abs(ac[20:])):.3f}"
print("1. Repeats")
for n, pat, f, g, W in (("PORT", "one-offs/port.rgb", 25, 30, 332), ("RUN", "one-offs/run.rgb", 25, 30, 449), ("NODE", "one-offs/node.rgb", 25, 30, 699), ("CFO", "one-offs/cfo.rgb", 25, 30, 365), ("GEN", "one-offs/gen.rgb", 25, 30, 240), ("COEF", "one-offs/coef.rgb", 25, 30, 83),
        ("BROTHER", "series/brother-*.rgb", 23, 30, 512), ("HARVEST", "one-offs/harvest.rgb", 14, 15, 700), ("FOND", "series/fond-*.rgb", 4, 30, 200), ("DUAL", "series/dual-*.rgb", 15, 30, 769), ("CULLET", "one-offs/cullet.rgb", 25, 30, 960), ("STEM", "one-offs/stem.rgb", 25, 30, 1000)):
    v = load(pat); u = [undo(x, f, g) for x in v]; k = np.concatenate([a[0] for a in u]); t = sum(map(len, v))
    print(f"{n}: {t} frames at {g}, made at {f}. Changes where a repeat is due {sum(a[1] for a in u)}, by luck {sum(a[2] for a in u):.0f}. Frames x speed: {t * f / g:.1f}; left {len(k)}\n   {widths(k, W)}", flush=True)
print("2. As made")
for n, pat, W in (("GOLDEN", "one-offs/golden.rgb", 769), ("BROAD", "series/broad-*.rgb", 1000), ("JALVINSACH", "one-offs/jalvinsach.rgb", 500), ("RAPID", "one-offs/rapid.rgb", 500), ("LOYAL", "one-offs/loyal.rgb", 256), ("DIAGONAL", "one-offs/diagonal.rgb", 210), ("FORM", "one-offs/form-*.rgb", 1664)):
    k = np.concatenate(load(pat)); print(f"{n}: {len(k)} frames\n   {widths(k, W)}", flush=True)
print("3. Dropped")
for n, pat, p, W in (("LOCK", "one-offs/lock.rgb", 197.36, 250), ("BRILL 49999", "one-offs/brill-49999-long.rgb", 789.5, 1000), ("BRINE", "brine/*.rgb", 540.6, 1000), ("CLEAN", "series/clean-*.rgb", 495.5, 512)):
    k = np.concatenate(load(pat)); print(f"{n}: {len(k)} frames, {len(k) / p:.2f} rows of {p}. For rows of {W}: {30 * W / p:.2f} a second\n   {widths(k, round(p))}", flush=True)
print("4. Across the joins")
for n, pat, p, need in (("BRINE", "brine/*.rgb", 540.6, 10000 * 30 / 55.5), ("CLEAN", "series/clean-*.rgb", 512 * 30 / 31, 32768 * 30 / 31)):
    v = load(pat); w = round(p); R = np.arange(w - 9, w + 13); S = []; I = []
    for a, b in zip(v, v[1:]):
        x = np.concatenate([a[-w:], b[:w + 40]]); link = lambda A, B: np.mean([np.corrcoef(A[:, c], B[:, c])[0, 1] for c in range(3)])
        S.append([link(x[w - l + 20:w], x[w + 20:w + l]) for l in R]); I.append([link(a[:-l], a[l:]) for l in R])
    def top(s): i = int(np.argmax(s[1:-1])) + 1; return R[i] + (s[i - 1] - s[i + 1]) / (2 * (s[i - 1] - 2 * s[i] + s[i + 1]))
    S, I = np.array(S), np.array(I); rng = np.random.default_rng(1); q = [top(S[j].mean(0)) - top(I[j].mean(0)) for j in rng.integers(0, len(S), (1000, len(S)))]
    print(f"{n}: a video has {len(v[0])} frames, and its pixels need {need:.1f}, so {len(v[0]) - need:.1f} over. Row inside a video {top(I.mean(0)):.2f} (score {I.mean(0).max():.3f}), across a join {top(S.mean(0)):.2f} (score {S.mean(0).max():.3f}): {top(S.mean(0)) - top(I.mean(0)):+.2f}, and {np.percentile(q, 5):+.2f} to {np.percentile(q, 95):+.2f} in 90% of re-draws of the joins")
print("5. FEND: row in saved frames")
for i, x in enumerate(load("series/fend-*.rgb")): print(i, len(x), widths(x, 0), flush=True)
print("6. Clear colour changes (over 6 levels) in each of the six places of a six-frame rhythm. A video made at 25 and saved at 30 has one empty place")
for n in ("port", "cullet", "stem", "golden"):
    x = load(f"one-offs/{n}.rgb")[0]; d = np.abs(np.diff(x, axis=0)).max(1) > 6; print(f"{n.upper()}: {np.bincount(np.flatnonzero(d) % 6, minlength=6).tolist()} of {d.sum()}", flush=True)
