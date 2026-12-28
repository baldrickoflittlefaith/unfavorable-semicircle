"""Measures again the main figures on the pages about the disputed channels, from the saved colours (one colour per frame) in viewer/composites/.
Run from the project folder:  nice python3 -B analysis/disputed-pages/facts.py > analysis/disputed-pages/facts.txt      Needs numpy only."""
import numpy as np, glob, os
C = "viewer/composites/"
load = lambda n: np.fromfile(C + n + ".rgb", np.uint8).reshape(-1, 3)

def rhythm(a):
    "Places 0 to 5 in every six frames: share that repeat the frame before, and the mean size of the step at each place."
    d = np.abs(np.diff(a.astype(np.int16), axis=0)).max(1); i = np.arange(1, len(a)) % 6
    return np.array([(d[i == p] == 0).mean() for p in range(6)]), np.array([d[i == p].mean() for p in range(6)])

def like(x, s):
    "Likeness of each colour to the one s places later: 1 identical, 0 unrelated."
    p = x[:-s].astype(float); q = x[s:].astype(float); m = x.mean(0)
    return ((p - m) * (q - m)).sum() / ((x - m) ** 2).sum() * len(x) / len(p)

def drop(a, p): return a[np.arange(len(a)) % 6 != p]

print("1. REPEATS. In every six frames, the place that repeats most, the share of repeats there, and the share at the other five places.")
print("   Jump: mean step three frames after the repeat, divided by the mean of the four remaining places (1 = no jump).")
keep = {}
for n in ["one-offs/" + v for v in "port run node coef neo azo-0 azo-1 azo-2 azo-3 azo-4 diff cfo gen root form-0 form-1 form-2 loyal cullet stem".split()] + ["series/moth-0", "series/moth-1", "series/moth-2", "series/locus-12"]:
    if not os.path.exists(C + n + ".rgb"): print("  ", n, "missing"); continue
    a = load(n); r, m = rhythm(a); p = int(m.argmin()); rest = [k for k in range(6) if k not in (p, (p + 3) % 6)]
    # the five accepted-method works repeat faintly, so the still place is the one with the smallest mean step
    print(f"   {n:16} {len(a):7} frames  still place {p}: {r[p]:.4f} repeat; others {np.delete(r, p).mean():.3f}; mean step there {m[p]:.2f} against {np.delete(m, p).mean():.2f}; jump {m[(p + 3) % 6] / m[rest].mean():.2f}")
    keep[n[n.index("/") + 1:]] = p

print("\n2. SIZES. Repeats removed, then the likeness of each pixel to the one a full row later, and at nearby row lengths.")
for n, W in dict(port=332, run=449, node=699, coef=83, cfo=365, gen=240, loyal=256, bering=277).items():
    a = load("one-offs/" + n); x = a if n in ("loyal", "bering") else drop(a, keep[n])
    s = [like(x, k) for k in range(20, min(3 * W, len(x) // 2))]; o = np.array([v for k, v in enumerate(s, 20) if min(abs(k - j * W) for j in range(1, 4)) > 12]); near = max(like(x, W - 1), like(x, W + 1))
    print(f"   {n:7} {len(a)} frames, {len(x)} kept = {W} x {len(x) // W} + {len(x) % W}; likeness {like(x, W):.3f} at {W}, {near:.3f} one off, {np.median(o):.3f} at the middle of {len(o)} others")
x = np.vstack([load(f"one-offs/form-{i}") for i in range(3)]); print(f"   form    {len(x)} frames in three videos = 1664 x {len(x) // 1664} + {len(x) % 1664}; likeness {like(x, 1664):.3f} at 1664, {max(like(x, 1663), like(x, 1665)):.3f} one off; a square would need {1664 ** 2 / 113850:.1f} videos")

print("\n3. CORNER WORDS. Repeats removed. Each character: one grey frame, then eight black (0) or white (1). Read until the pattern stops.")
for n, starts in dict(port=[17], run=None, node=None).items():
    x = drop(load("one-offs/" + n), keep[n]).astype(int)
    s = np.where(x.min(1) > 200, "1", np.where(x.max(1) < 55, "0", "g"))
    def read(k, lead):
        t = chr(int("".join(s[k - 8:k]), 2)) if lead else ""; first = k
        while s[k] == "g" and "g" not in s[k + 1:k + 9]: t += chr(int("".join(s[k + 1:k + 9]), 2)); k += 9
        return t, k
    for k in ([17] if n == "port" else [8]):
        t, e = read(k, n != "port"); print(f"   {n}: starts at pixel {0 if n != 'port' else k}, text {t.rstrip(chr(0))!r}, {len(t.rstrip(chr(0)))} characters")
    if n == "node":
        for k in range(1300, 2200):
            if s[k] == "g" and "g" not in s[k + 1:k + 9]:
                t, e = read(k, False)
                if len(t.rstrip("\0")) >= 4 and t.rstrip("\0").isprintable(): print(f"   node: second word at pixel {k} = row {k // 699 + 1}, place {k % 699 + 1}: {t.rstrip(chr(0))!r}"); break

print("\n4. TEXT IN COLOURS. Two colour channels, each rounded to the nearest step of 16; red gives the first half of the character's number, the other channel the second.")
print("   AZO 0 and DIFF: colours read with the older colour rule (BT.601), as in analysis/widths-and-delock/common.py, because their files carry the wrong label.")
def raw(n):
    y, u, v = np.load(f"analysis/widths-and-delock/data/{n}.yuv.npy").astype(np.float32).T; y = (y - 16) * 255 / 219; u = (u - 128) * 255 / 224; v = (v - 128) * 255 / 224
    return np.stack([y + 1.402 * v, y - .344136 * u - .714136 * v, y + 1.772 * u], 1)
for n, ch in dict(neo=1, **{f"azo-{i}": 2 for i in range(5)}, diff=2).items():
    a = raw("azo-0-live") if n == "azo-0" else raw("diff") if n == "diff" else load("one-offs/" + n)
    x = a if n == "neo" else drop(a, keep[n]); q = np.rint(x[:, [0, ch]].astype(float) / 16); b = (q[:, 0] * 16 + q[:, 1]).clip(0, 255).astype(np.uint8).tobytes(); ref = open(f"analysis/widths-and-delock/texts/{n}.txt", "rb").read()
    same = sum(p == r for p, r in zip(b, ref)); far = np.abs(x[:, [0, ch]] - 16 * q).max(1)
    print(f"   {n:6} {len(a)} frames, {len(b)} characters, {len(set(b))} different; largest distance from a step, middle {np.median(far):.2f}; same as the saved text at {same} of {len(ref)}; unused channel mean {x[:, 3 - ch].mean():.1f}, spread {x[:, 3 - ch].std():.1f}")

print("\n5. ROOT and LOCUS 12. Frames whose brightest channel is under 24.")
r = load("one-offs/root"); l = load("series/locus-12"); br = r.max(1) < 24; bl = l.max(1) < 24
print(f"   frames {len(r)} and {len(l)}; black {br.sum()} and {bl.sum()}; in the same place {(br & bl).sum()}; expected by chance {br.sum() * bl.sum() / len(r):.0f}")

print("\n6. CFO'S EDGES. Likeness of facing edges when copies are joined, against neighbouring lines inside the picture.")
x = drop(load("one-offs/cfo"), keep["cfo"]).reshape(271, 365, 3).astype(float); cor = lambda p, q: np.corrcoef(p.ravel() , q.ravel())[0, 1]
rows = [cor(x[i], x[i + 1]) for i in range(270)]; cols = [cor(x[:, i], x[:, i + 1]) for i in range(364)]; far = [cor(x[i], x[(i + 135) % 271]) for i in range(271)]; fc = [cor(x[:, i], x[:, (i + 182) % 365]) for i in range(365)]
print(f"   bottom to top {cor(x[-1], x[0]):.3f}; neighbouring rows, middle {np.median(rows):.3f}, 5% to 95% {np.percentile(rows, 5):.3f} to {np.percentile(rows, 95):.3f}; rows 135 apart, middle {np.median(far):.3f}")
fr = [cor(x[i], x[j]) for i in range(271) for j in range(i) if min(i - j, 271 - i + j) > 60]; fc = [cor(x[:, i], x[:, j]) for i in range(365) for j in range(i) if min(i - j, 365 - i + j) > 60]
print(f"   pairs of rows more than 60 apart that are at least as alike as bottom and top: {np.mean(np.array(fr) >= cor(x[-1], x[0])):.3f} of {len(fr)}; pairs of columns, as right and left: {np.mean(np.array(fc) >= cor(x[:, -1], x[:, 0])):.3f} of {len(fc)}")

print("\n7. LOYAL. Share of coloured pixels (channels more than 60 apart), and of black (all under 40) and white (all over 215), in each quarter of 128 x 128.")
x = load("one-offs/loyal")[:65536].reshape(256, 256, 3).astype(int)
for n, r, c in (("top left", 0, 0), ("top right", 0, 1), ("bottom left", 1, 0), ("bottom right", 1, 1)):
    q = x[128 * r:128 * r + 128, 128 * c:128 * c + 128].reshape(-1, 3); print(f"   {n:12} coloured {np.mean(np.ptp(q, 1) > 60):.3f}, black {np.mean(q.max(1) < 40):.3f}, white {np.mean(q.min(1) > 215):.3f}")
