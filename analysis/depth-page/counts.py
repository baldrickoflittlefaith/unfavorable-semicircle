"""counts.py: the counts and times on the page about DEPTH, from the files held. Run from the project folder: nice python3 -I analysis/depth-page/counts.py > analysis/depth-page/counts.txt"""
import json, re, numpy as np
from PIL import Image
im = np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")).astype(int)
on = (im[..., 3] > 0).reshape(-1, 4).all(1); n = np.flatnonzero(on); last = n[-1]; miss = np.setdiff1d(np.arange(last+1), n)
print(f"composite {im.shape[1]} x {im.shape[0]}, last number {last}, clips in it {len(n)}, absent {len(miss)}, of these up to 28512: {(miss <= 28512).sum()}, up to 13975: {(miss < 13976).sum()}; {4*(last+1)} pixels = {4*(last+1)/700:.1f} rows")
runs = np.split(miss, np.flatnonzero(np.diff(miss) > 1)+1); print("absent numbers stand in", len(runs), "groups; group sizes:", {k: sum(len(r) == k for r in runs) for k in sorted({len(r) for r in runs})})
print("groups of two or more:", [(int(r[0]), int(r[-1])) for r in runs if len(r) > 1]); print("numbers 28154 to 30000 in the composite:", ((n >= 28154)).sum(), "| 28513 to 30000:", (n >= 28513).sum())
h = np.fromfile("viewer/composites/one-offs/harvest.rgb", "u1")[:750*172*3].reshape(172, 750, 3).astype(int); keep = np.arange(750) % 15 != 7; full = h[:, keep]
ok = im[..., 3] > 0; e = np.abs(full-im[..., :3]).max(2); lit = im[..., :3].max(2) > 40
print(f"against HARVEST: {ok.sum()} pixels, largest difference {e[ok].max()}; {(ok & lit).sum()} of them are not black (over 40)")
H = np.fromfile("viewer/composites/one-offs/harvest.rgb", "u1")[:750*700*3].reshape(700, 750, 3).astype(int)[:, keep]; rng = np.random.default_rng(1); W = []; A = []
for _ in range(200):
    r, c = rng.integers(3, 528), rng.integers(0, 700); g = np.roll(H, -c, 1)[r:r+172]; d = np.abs(g-im[..., :3]).max(2) <= 12; W.append(d[ok & lit].mean()); A.append(d[ok].mean())
print(f"200 wrong places, share within 12: of the pixels lit in DEPTH at most {max(W):.3f}, middle {np.median(W):.3f}; of all pixels, black ones included, at most {max(A):.3f}, middle {np.median(A):.3f}")
top = im[0][ok[0]][:, :3]; print("top row: pixels present", len(top), "| pure white", (top.min(1) == 255).sum(), "| pure black", (top.max(1) == 0).sum(), "| same white/black as HARVEST's row 1:", ((top.min(1) > 127) == (full[0][ok[0]].min(1) > 127)).mean().round(4), "| white in HARVEST's row 1:", (full[0].min(1) > 127).sum())
T = {}
for t in json.load(open("sources/web-finds/tomasf.se/20250821112801_depth_tweets.json")):
    s = t.get("full_text") or t.get("text") or ""; m = re.search(r"DEPTH (\d+)", s)
    if m: T.setdefault(int(m[1]), []).append((int(t["id_str"]) >> 22)+1288834974657)
import datetime; f = lambda ms: datetime.datetime.fromtimestamp(ms/1000, datetime.UTC).strftime("%F %T")
ks = np.array(sorted(T)); ts = np.array([min(T[k]) for k in ks])/1000; d = np.diff(ts)[np.diff(ks) == 1]
print(f"saved tweets: {len(ks)} numbers, {ks[0]} to {ks[-1]}, {f(ts[0]*1000)} to {f(ts[-1]*1000)} UTC; numbers absent among them {ks[-1]+1-len(ks)}; one number to the next: middle {np.median(d):.1f} s, 10% {np.quantile(d, .1):.1f}, 90% {np.quantile(d, .9):.1f}; share from 90 to 130 s {((d > 90) & (d < 130)).mean():.3f}, middle of those {np.median(d[(d > 90) & (d < 130)]):.1f}")
i = 743637589274464261; print("tweet", i, f((i >> 22)+1288834974657), "is", [k for k in T if ((i >> 22)+1288834974657) in T[k]])
print("across gaps of missing numbers, seconds for each number:", [(int(a), int(b), round((min(T[b])-min(T[a]))/1000/int(b-a), 1)) for a, b in zip(ks, ks[1:]) if b-a > 1 and b-a > 2])
