"""Which other sizes and speeds could the videos on "The pictures' true sizes" have, and what do the frames say against them?
1. Exact counts: the other whole widths that fill all rows, nearest to the adopted one, and their likeness (brightness, 1 = identical, 0 = unrelated).
2. Repeats: colour changes (over 6 levels) at the places where a repeat is due, at the adopted speed and at speeds near it, against the number expected by chance.
3. BRILL 49999 and BRINE against BRILL's own short videos, whose titles give the place of each pixel. No picture of 2022 is used.
Run from the project folder: OMP_NUM_THREADS=1 nice python3 -I analysis/true-sizes-page/rivals.py > analysis/true-sizes-page/rivals.txt"""
import glob, re, numpy as np
C = "viewer/composites/"; key = lambda p: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", p)]
def load(pat): return [np.fromfile(p, np.uint8).reshape(-1, 3) for p in sorted(glob.glob(C + pat), key=key) if "2b" not in p]
def like(a, w): return float(np.corrcoef(a[:-w], a[w:])[0, 1])
def due(x, f, g, ph): return np.r_[False, np.diff(np.floor(np.arange(len(x)) * f / g + ph + 1e-9).astype(int)) == 0]
def undo(x, f, g, lev):
    d = np.r_[False, np.abs(np.diff(x.astype(int), axis=0)).max(1) > lev]; R = [due(x, f, g, p) for p in np.arange(0, 1, 1 / 60)]
    r = min(R, key=lambda r: d[r].sum()); return x[~r], int(d[r].sum()), d[1:].mean() * r.sum(), int(r.sum())
P = [("PORT", "one-offs/port.rgb", 25, 30, 332), ("RUN", "one-offs/run.rgb", 25, 30, 449), ("NODE", "one-offs/node.rgb", 25, 30, 699), ("CFO", "one-offs/cfo.rgb", 25, 30, 365), ("GEN", "one-offs/gen.rgb", 25, 30, 240), ("REVI", "one-offs/revi.rgb", 25, 30, 32),
     ("BROTHER", "series/brother-*.rgb", 23, 30, 512), ("HARVEST", "one-offs/harvest.rgb", 14, 15, 700), ("FOND", "series/fond-*.rgb", 4, 30, 200), ("GOLDEN", "one-offs/golden.rgb", 0, 30, 769), ("BROAD", "series/broad-*.rgb", 0, 30, 1000),
     ("JALVINSACH", "one-offs/jalvinsach.rgb", 0, 30, 1000), ("LOYAL", "one-offs/loyal.rgb", 0, 30, 256), ("RAPID", "one-offs/rapid.rgb", 0, 30, 500)]
print("1. Other widths that fill every row")
for n, pat, f, g, w in P:
    v = load(pat)
    if n == "BROTHER": v = [undo(x, f, g, 1)[0] for x in v]; v = [x[1:] if i >= 16 else x for i, x in enumerate(v)]
    elif n == "FOND": v = [undo(x[1:], f, g, 1)[0][-5700:] for x in v]
    elif f: v = [undo(x, f, g, 1)[0] for x in v]
    elif n in ("LOYAL", "RAPID"): v = [v[0][1:]]
    if n == "GEN": v = [v[0][:-1]]
    a = np.concatenate(v).astype(float).mean(1); N = len(a); D = [d for d in range(20, N // 3) if N % d == 0 and d != w]
    lo = max([d for d in D if d < w], default=0); hi = min([d for d in D if d > w], default=0)
    print(f"{n}: {N} = {w} x {N / w:g}, likeness {like(a, w):.3f}; next smaller width that fills {lo or 'none'}" + (f" ({like(a, lo):.3f})" if lo else "") + f", next larger {hi or 'none'}" + (f" ({like(a, hi):.3f})" if hi else ""), flush=True)
print("2. Repeats at other speeds: changes at the places due / expected by chance")
for n, pat, f, g, w in P:
    if not f: continue
    v = load(pat); S = [f - 1, f - .5, f, f + .5, f + 1] if g == 30 and f > 4 else [f - .5, f - .1, f, f + .1, f + .5]
    out = []
    for s in S: r = [undo(x, s, g, 6)[1:] for x in v]; out.append(f"{s:g}: {sum(t[0] for t in r)}/{sum(t[1] for t in r):.0f} at {sum(t[2] for t in r)}")
    print(f"{n}: " + "; ".join(out), flush=True)
print("3. Against BRILL's short videos (29,158 with a number below 29,274): likeness of the brightness, and the three best speeds")
z = np.load("analysis/layout/tab.npz", allow_pickle=True); s = z["season"] == 99
Q = np.full(29274, np.nan); Q[z["num"][s]] = z["rgb"][s].astype(float).mean(1)
def fit(x, F, first):
    i = np.floor(np.arange(len(x)) * F / 30 + first + 1e-9).astype(int); ok = (i >= 0) & (i < len(Q)); j = i[ok]; y = x[ok]; m = ~np.isnan(Q[j]); return float(np.corrcoef(y[m], Q[j][m])[0, 1]), int(m.sum())
def speeds(x, first, lo, hi):
    g = sorted(((max(fit(x, F, first + o)[0] for o in np.arange(-3, 3.1, .5)), F) for F in np.arange(lo, hi + .001, .02)), reverse=True); return g
x = load("one-offs/brill-49999-long.rgb")[0].astype(float).mean(1)
g = speeds(x, 0, 30, 70); print("BRILL 49999:", ", ".join(f"{F:.2f} ({c:.3f})" for c, F in g[:4]), f"middle {np.median([c for c, _ in g]):.3f}; frames compared {fit(x, 38, 0)[1]}", flush=True)
for k in (0, 1):
    x = load(f"brine/{k}.rgb")[0].astype(float).mean(1); g = speeds(x, 1e4 * k, 50, 60)
    print(f"BRINE {k}:", ", ".join(f"{F:.2f} ({c:.3f})" for c, F in g[:4]), f"middle {np.median([c for c, _ in g]):.3f}; frames compared {fit(x, 55.5, 1e4 * k)[1]}", flush=True)
