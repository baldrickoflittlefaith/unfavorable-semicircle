"""python -B crimp.py > crimp.txt : change 10 of CHECKS.txt. Writes crimp-loop.png."""
from lib import *
from PIL import Image, ImageDraw, ImageFont
def like(x, y): x = x - x.mean(); y = y - y.mean(); return float((x * y).sum() / np.sqrt((x * x).sum() * (y * y).sum() + 1e-9))
L = []; T = []
for f in ("one-offs/second-channel/♐CRIMP-Oh5MZWl2S8o.webm", "packed/Second YouTube/♐CRIMP.mp4"):
    x = load(f, "gray").astype(np.float32); on = x.reshape(len(x), -1).max(1) > 60; print(f[-12:], len(x), "frames,", on.sum(), "not black"); L.append(x)
# stretches: runs parted by 40 or more black frames; the loop goes on across a pause, so the phase of each stretch is found against the first
def loop(x):
    on = np.flatnonzero(x.reshape(len(x), -1).max(1) > 60); cut = np.flatnonzero(np.diff(on) > 40); st = np.r_[on[0], on[cut + 1]]; en = np.r_[on[cut], on[-1]] + 1; S_ = [(a, b) for a, b in zip(st, en)]; print("  stretches", [(int(a), int(b)) for a, b in S_]); a, b = max(S_, key=lambda z: z[1] - z[0])
    acc = np.zeros((42, 50, 50)); n = np.zeros(42)
    for i in range(a, b): acc[i % 42] += x[i]; n[i % 42] += 1
    ref = acc / n[:, None, None]
    for s, e in S_:
        if (s, e) == (a, b): continue
        sc = [np.mean([like(x[i], ref[(i + p) % 42]) for i in range(s, e)]) for p in range(42)]; p = int(np.argmax(sc)); second = sorted(sc)[-2]; print(f"  stretch {s}-{e - 1}: phase {p}, likeness {sc[p]:.2f}, next best {second:.2f}")
        if e - s >= 42 and sc[p] > .6 and sc[p] > second + .1:
            for i in range(s, e): acc[(i + p) % 42] += x[i]; n[(i + p) % 42] += 1
    return acc / n[:, None, None], n
(a, na), (b, nb) = loop(L[0]), loop(L[1]); k = max(range(42), key=lambda s: np.mean([like(a[i], b[(i + s) % 42]) for i in range(42)])); b, nb = np.roll(b, -k, 0), np.roll(nb, -k); print("a) MP4 late by", (k if k < 21 else k - 42), "frames; likeness of the same frame, lowest and median:", round(min(like(a[i], b[i]) for i in range(42)), 3), round(float(np.median([like(a[i], b[i]) for i in range(42)])), 3), "; wrong frames, highest mean", round(max(np.mean([like(a[i], b[(i + s) % 42]) for i in range(42)]) for s in range(1, 42)), 3), "; frames averaged", int((na + nb).min()), "to", int((na + nb).max()))
m = (a + b) / 2; c = m - m.mean(0); print("b) likeness of loop frames j and j + s, by s:", {s: round(float(np.mean([like(c[j], c[(j + s) % 42]) for j in range(42)])), 3) for s in range(1, 22)}); print("   mean light of each frame", m.mean((1, 2)).round(1).tolist())
F = ImageFont.load_default(13); im = Image.new("RGB", (14 * 106 + 6, 3 * 124 + 4), "white"); d = ImageDraw.Draw(im)
for j in range(42): im.paste(Image.fromarray(m[j].clip(0, 255).astype(np.uint8)).resize((100, 100), 0), (6 + j % 14 * 106, 20 + j // 14 * 124)); d.text((8 + j % 14 * 106, 4 + j // 14 * 124), str(j + 1), "black", F)
im.save(H / "crimp-loop.png")
