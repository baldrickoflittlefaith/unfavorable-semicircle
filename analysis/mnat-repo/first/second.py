"""SECOND II, extra's picture (3,598 x 2,787): where are clips missing, and the picture put right.
A clip takes 2,159.52 pixels of it (strand_in_second.py), so its place gives its number, once the skipped numbers are known.
At every clip's start two answers are compared: the row above lies 3,598 pixels back (no clip missing), or 3,598 - 2,159.5 back (one missing just before).
Then: repeats out, each clip at 1,800 pixels under its own number, 2,999 to a row.    python3 -I second.py PROJECT"""
import sys, numpy as np
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None; P = sys.argv[1] + "/"; O = P + "analysis/mnat-repo/first/"; C = 2159.52
f = np.asarray(Image.open(P + "sources/community-wiki/docs/SECOND.composite.reduced.full.jpg").convert("RGB")).astype(np.float32).reshape(-1, 3); n = int(len(f) / C); print("clips in the picture: %.1f" % (len(f) / C))
def like(a, b): a = a - a.mean(0); b = b - b.mean(0); return float((a * b).sum() / ((a * a).sum() * (b * b).sum() + 1e-6) ** .5)
r = []
for i in range(3, n):
    s = round(i * C - 1); x = f[s:s + 1400]; r.append((i, max(like(x, f[s - q:s - q + 1400]) for q in range(3596, 3601)), max(like(x, f[s - q:s - q + 1400]) for q in range(1436, 1442))))
r = np.array(r); d = r[:, 2] - r[:, 1]; o = np.argsort(-d); known = [38, 48, 117, 218, 981, 1060, 1191, 1608, 1749, 1873]
print("the 16 places where 'one missing' beats 'none missing' most (place, number if the ten listed skips are right, likeness without, with):")
for j in sorted(o[:16], key=lambda j: r[j, 0]):
    p = int(r[j, 0]); num = p
    for k in known: num += k <= num
    print("   place", p, "number", num, "%.2f %.2f" % (r[j, 1], r[j, 2]), "<- after a listed skip" if num - 1 in known else "")
print("scores at the ten listed skips:", [(k, round(float(d[k - q - 3]), 2)) for q, k in enumerate(known)], "; elsewhere: highest 1%% above %.2f" % np.percentile(np.delete(d, [k - q - 3 for q, k in enumerate(known)]), 99))
gone = known + [2474, 3586]; W = 2999                          # the last two were found above; 2474 is likely, the other is also in the account's own count
D = np.abs(np.diff(f, axis=0)).max(1); u = np.full((4900, 1800, 3), np.nan, np.float32); nums = [k for k in range(4900) if k not in gone]
for i in range(n + 1):
    s = i * C - 1; k = min((int(np.floor(s)), int(np.ceil(s))), key=lambda a: D[max(a, 0) + 3:a + 2154:6].mean()); q = f[max(k, 0):k + 2160]; q = q[[j for j in range(len(q)) if j % 6 != 4]][:1800]; u[nums[i], :len(q)] = q
last = nums[n]; t = np.asarray(Image.open(P + "analysis/twitter-pages/strand-599-repeats-out.png").convert("RGB")).astype(np.float32).reshape(-1, 3)
def near(a, b): m = ~(np.isnan(a[:, 0]) | np.isnan(b[:, 0])); return like(a[m], b[m])
v = u.reshape(-1, 3); x = t[117 * 1500:118 * 1500]; a = 117 * 1800; print("STRAND 117 in the gap at 117: likeness with the row above %.2f, with the row below %.2f; the same at other clips' places: highest" % (near(x, v[a - W:a - W + 1500]), near(x, v[a + W:a + W + 1500])), round(max(near(x, v[b * 1800 - W:b * 1800 - W + 1500]) for b in range(20, 1000) if abs(b - 117) > 8), 2))
u[117, :1500] = x; ok = [near(v[i * 1800:i * 1800 + 1800], v[i * 1800 - W:i * 1800 - W + 1800]) for i in range(10, last) if i not in gone and i - 1 not in gone and i - 2 not in gone]
print("put right, 2,999 wide: likeness of a clip with the row above, middle %.2f" % np.median(ok), "; lowest tenth %.2f" % np.percentile(ok, 10)); hh = {w: np.median([near(v[i * 1800:i * 1800 + 1800], v[i * 1800 - w:i * 1800 - w + 1800]) for i in range(30, last, 11)]) for w in range(2994, 3005)}; print("   other widths", {k: round(float(x), 2) for k, x in hh.items()}); print("the picture ends inside clip", last, "; with all 4,900 numbers it would have %.1f rows, extra's reaches row %.1f" % (4900 * 1800 / W, (last * 1800 + 900) / W))
g = v[:(4900 * 1800) // W * W].reshape(-1, W, 3); m = np.isnan(g[:, :, 0]); im = np.where(m[:, :, None], (60, 60, 60), np.nan_to_num(g)).astype(np.uint8); Image.fromarray(im).save(O + "second-2999.webp", quality=88)
e = f[:2787 * 3598].reshape(2787, 3598, 3).astype(np.uint8); H = 760; A = Image.fromarray(e[:, :]).resize((640, int(640 * 2787 / 3598)), Image.LANCZOS); B = Image.fromarray(im).resize((640, int(640 * im.shape[0] / W)), Image.LANCZOS)
z = Image.new("RGB", (1300, 30 + max(A.height, B.height)), (12, 12, 12)); d = ImageDraw.Draw(z); from PIL import ImageFont; F = ImageFont.load_default(17); d.text((0, 4), "extra's picture, 3,598 wide", fill=(230, 230, 230), font=F); d.text((660, 4), "Repeats out, missing clips left open, 2,999 wide", fill=(230, 230, 230), font=F); z.paste(A, (0, 30)); z.paste(B, (660, 30)); z.save(O + "second-before-after.png")
c = 199 * 1500; Q = np.full((100 * 1800, 3), np.nan, np.float32)
for k in range(100): Q[k * 1800:k * 1800 + 1500] = t[k * 1500:k * 1500 + 1500]
Q[63 * 1800:64 * 1800] = np.nan; h = 100 * 1800 // 599; Q = Q[:h * 599].reshape(h, 599, 3); R = np.where(np.isnan(Q[:, :, :1]), (60, 60, 60), np.nan_to_num(Q)).astype(np.uint8); Image.fromarray(np.concatenate([np.repeat(np.repeat(t[:h * 599].reshape(h, 599, 3).astype(np.uint8), 1, 0), 1, 1), np.full((h, 12, 3), 12, np.uint8), R], 1)).save(O + "strand-upper-spaced.png"); print("STRAND 0 to 99 in its own spacing: 599 x", h)
