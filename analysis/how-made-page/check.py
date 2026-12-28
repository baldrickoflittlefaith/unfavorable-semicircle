"""Rechecks the main figures of the wiki page "How the videos were made" from the saved colours and tables, with code written for this page.
Run from the project's top folder: nice python3 -I analysis/how-made-page/check.py > analysis/how-made-page/check.txt"""
import csv, glob, re, numpy as np
C = "viewer/composites/"; one = lambda p: np.fromfile(C + p, np.uint8).reshape(-1, 3).astype(int); corr = lambda a, b: np.corrcoef(a.ravel(), b.ravel())[0, 1]
def like(x, k): return np.mean([np.corrcoef(x[:-k, c], x[k:, c])[0, 1] for c in range(3)])      # each pixel against the one k places on
print("LOCK"); x = one("one-offs/lock.rgb"); p = np.floor(np.arange(len(x)) * 19 / 15 + .35).astype(int); g = np.full((62500, 3), np.nan); g[p] = x; g = g.reshape(250, 250, 3); a, b = g[:-1], g[1:]; ok = ~np.isnan(a + b).any(2)
print(f"  {len(x)} frames; at 38 pixels to 30 frames they show {len(set(p))} of 62500 pixels, {62500 - len(set(p))} are lost ({1 - len(set(p)) / 62500:.1%}); last frame shows pixel {p[-1]}; {len(x) / 30:.1f} s")
from PIL import Image; I = np.asarray(Image.open("sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).astype(int).reshape(-1, 3)
print(f"  against the copy posted in 2022: brightness correlation {corr(x.sum(1), I[p].sum(1)):.4f}; one pixel off {corr(x.sum(1), I[p - 1].sum(1)):.3f}")
print(f"  brightness of a pixel and the one above it, at 250 to a row: {corr(a.sum(2)[ok], b.sum(2)[ok]):.2f}")
print("REPEATS: share of neighbouring frames within 1 level, by place in the cycle")
for n, x, k in (("HARVEST, 15", one("one-offs/harvest.rgb"), 15), ("PORT, 6", one("one-offs/port.rgb"), 6)):
    s = np.abs(np.diff(x, axis=0)).max(1) <= 1; v = [s[i::k].mean() for i in range(k)]; print(f"  {n}: {len(x)} frames; highest {max(v):.4f} at place {int(np.argmax(v))}, next {sorted(v)[-2]:.3f}")
    r = np.ones(len(x), bool); r[1 + int(np.argmax(v))::k] = False; y = x[r]; w = int(len(y) ** .5); print(f"    without them {len(y)} = {w} x {w}: {w * w == len(y)}; likeness to the pixel a row later {like(y, w):.3f}, one place off {like(y, w - 1):.3f} and {like(y, w + 1):.3f}")
    if k == 15: H = y.reshape(w, w, 3)
print("TWO PICTURES INTERLEAVED"); t = H[139:320, 0:374].sum(2).astype(float)            # HARVEST's top left panel, below the striped rectangle
lit = t > 60; print("  HARVEST, rows 140 to 320, columns 1 to 374, share of lit pixels by (row, column) parity:", {(i, j): round(float(lit[i::2, j::2].mean()), 3) for i in (0, 1) for j in (0, 1)})
f = np.concatenate([one(f"series/fond-{i}.rgb") for i in range(8)]); d = len(f) / 7.5; q = f[np.minimum((np.arange(45600) * 7.5 + 3.5).astype(int), len(f) - 1)].reshape(228, 200, 3); h = q.sum(2) - q.sum(2).mean(0)
hue = q / np.maximum(q.sum(2, keepdims=True), 1); cc = lambda k: np.mean([corr(hue[20:, j], hue[20:, j + k]) for j in range(0, 196)])
print(f"  FOND: {len(f)} frames / 7.5 = {d:.0f} pixels; colour of columns one apart {cc(1):.2f}, two apart {cc(2):.2f}, three apart {cc(3):.2f}")
print("CULLET"); x = one("one-offs/cullet.rgb"); n = len(x) // 6; q = x[:6 * n].reshape(n, 6, 3); D = lambda a, b: np.linalg.norm(q[:, a] - q[:, b], axis=1)
print(f"  {len(x)} frames = {n} groups of six and {len(x) % 6} over; mean distance of places 3 and 4 {D(2, 3).mean():.2f}, 1 and 6 {D(0, 5).mean():.2f}, 1 and 2 {D(0, 1).mean():.2f}, 1 and 3 {D(0, 2).mean():.2f} levels; 722 squared {722 ** 2}")
print("SLIM"); a, b = one("series/slim-0.rgb").astype(float), one("series/slim-3.rgb").astype(float); m = min(len(a), len(b) - 5850); a, b = a[:m], b[5850:5850 + m]; print(f"  {m} shared frames of {len(one('series/slim-0.rgb'))}")
k = m // 2; mu, nu = a[:k].mean(0), b[:k].mean(0); U, S, V = np.linalg.svd((a[:k] - mu).T @ (b[:k] - nu)); R = U @ np.diag([1, 1, np.linalg.det(U @ V)]) @ V; print(f"  turned by {np.degrees(np.arccos((np.trace(R) - 1) / 2)):.1f} degrees, fitted on the first half; second half agrees at {corr((a[k:] - mu) @ R, b[k:] - nu):.2f}, unturned {corr(a[k:] - mu, b[k:] - nu):.2f}")
print("TITLES AND POSTING"); r = [v for v in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if v["series"] == "unnamed"]; N = np.array([int(v["number"]) for v in r if v["number"].isdigit()]); T = np.array(sorted(int(v["time_utc_epoch"]) for v in r if v["time_utc_epoch"]))
o = np.bincount(np.clip(N // 100000, 0, 9), minlength=10); print(f"  original series: {len(r)} rows, {len(N)} with a number, {N.min()} to {N.max()}; in each tenth {o.min()} to {o.max()}, even would be {len(N) / 10:.0f}, chance spread {(len(N) * .09) ** .5:.0f}")
for s in (T[0], T[0] + 2 * 86400): w = T[(T >= s) & (T < s + 3600)]; print(f"  videos a minute in the hour from {s - T[0]} s after the first: {len(w) / 60:.1f}")
c = [T[(T >= T[0] + 3600 * i) & (T < T[0] + 3600 * (i + 1))].size / 60 for i in range(72)]; print("  by hour, first three days:", [round(v) for v in c])
