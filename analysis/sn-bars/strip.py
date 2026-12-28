"""The grey strip under the bars (rows 40-41, then 43-44, 46-47 when wrapped), BROTHER only (averaging 20 frames makes it clean).
Cuts one-line strips into 10 cells of 2 x 2 pixels, sorts the cells into groups, and asks whether the strings look like language or a counter."""
import numpy as np, sys, glob, re
T = sys.argv[1]; K = 35
y = np.load(T + "/brother.y.npy", mmap_mode="r"); s = y[:, 37:50, :30] / 64; on = (s[:, 2:4] > 60).any(1); W = np.where(on.any(1), 30 - np.argmax(on[:, ::-1], 1), 0)
print("width of the first line in pixels, 0 to 21:", np.bincount(W).tolist())
ok = W >= 18; f = s[ok][:, 2:4, :20]; c = np.stack([f[:, 0, 0::2], f[:, 0, 1::2], f[:, 1, 0::2], f[:, 1, 1::2]], -1).astype(np.float32); np.save(T + "/cells.npy", c); idx = np.flatnonzero(ok); print(len(f), "one-line strips")
wide = ok; full = s[W >= 18][:, 4:, :].max((1, 2)); print("one-line strips with anything below the first line:", int((full > 60).sum()))
w10 = s[(W >= 9) & (W <= 10)]; print("strips 10 wide: width of second line", np.bincount(((w10[:, 5:7] > 60).any(1) * np.arange(1, 31)).max(1))[:12].tolist(), " anything on a third line:", int((w10[:, 8:, :] > 60).any((1, 2)).sum()), "of", len(w10))
v = c[:, 1:9].reshape(-1, 4); q = np.round(v / 6).astype(int); keys, cnt = np.unique(q, axis=0, return_counts=True); cen = []
for i in np.argsort(-cnt):
    if cnt[i] < 8: break
    if all(np.linalg.norm(keys[i] * 6. - z) > 17 for z in cen): cen.append(keys[i] * 6.)
cen = np.array(cen)
for _ in range(15): d = ((v[:, None] - cen[None]) ** 2).sum(-1); a = d.argmin(1); dm = np.sqrt(d.min(1)); cen = np.array([np.median(v[(a == k) & (dm < 20)], 0) for k in range(len(cen))])
n = np.bincount(a, minlength=len(cen)); o = np.argsort(-n); cen = cen[o]; np.save(T + "/cen.npy", cen); print(len(cen), "groups, share of cells:", (n[o] / len(v)).round(3).tolist()); print("share of cells within 25 of a group centre", round(float((dm < 25).mean()), 3))
a = ((c[:, :, None] - cen) ** 2).sum(-1).argmin(-1); K = len(cen)
def link(x, y):
    h = np.histogram2d(x, y, bins=(K, K), range=((0, K), (0, K)))[0]; e = h.sum(1)[:, None] * h.sum(0) / h.sum(); m = e > 0; return ((h - e)[m] ** 2 / e[m]).sum() / ((h.sum(1) > 0).sum() - 1) / ((h.sum(0) > 0).sum() - 1)
print("link between cells (1 = none):"); 
txt = re.sub(r"\s+", " ", " ".join(open(p).read() for p in sorted(glob.glob("wiki/pages/**/*.md", recursive=True)))).lower(); e = np.array([[ord(ch) % K for ch in txt[i * 10:i * 10 + 10]] for i in range(len(c))])
for g in range(1, 7): print(f"  {g} apart: strip {np.mean([link(a[:, p], a[:, p + g]) for p in range(1, 9 - g)]):.2f}   English text cut the same way {np.mean([link(e[:, p], e[:, p + g]) for p in range(1, 9 - g)]):.2f}")
print("  next reading, same place:", round(float(np.mean([link(a[:-1, p], a[1:, p]) for p in range(1, 9)])), 2), "  place in the series (20 parts) and first / fifth / tenth cell:", [round(float(link(a[:, p], idx * 20 // 10000)), 2) for p in (0, 4, 9)])
print("  cell 5 and red / width of strip:", round(float(link(a[:, 4], np.fromfile(T + "/brother.low", "u1").reshape(-1, 37)[idx, 1] // 10)), 2))
print("different strings (middle 8 cells):", len(np.unique(a[:, 1:9], axis=0)), "of", len(a))
