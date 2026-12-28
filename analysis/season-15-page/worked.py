"""The worked example of the wiki page on season 15: the noise of 970558, from sound to bytes to picture, and the community's picture laid beside it.
Run from the project folder: nice python3 -B analysis/season-15-page/worked.py > analysis/season-15-page/worked.txt
The place of the labels is the one that jpeg_labels.py finds. Everything here is measured from the video held and from the community's picture file."""
import glob, subprocess, sys, numpy as np
from PIL import Image
sys.path.insert(0, "analysis/shorter-pages"); from kit import *
P = glob.glob("archive-org/first-channel-clips/original/*970558-*")[0]; C = "sources/community-wiki/docs/original_970558_colorized_audio_composite.full.png"
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", P, "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, "<f4").astype(float)
S0 = 1600 + 5978; L0 = S0 + 184                                   # first value of the labels, and of the one-bit layer, in the decoded sound
B = x * 128 + 128                                                  # a height as a byte
want = [255, 218, 0, 12, 3, 1, 0, 2, 0, 3, 0, 0, 0, 16]; got = B[L0 - 14:L0]
print("last label, bytes 170 to 183 of the row of labels"); print("   heights        ", *[f"{v:6.2f}" for v in x[L0 - 14:L0]]); print("   as bytes       ", *[f"{v:6.0f}" for v in got]); print("   JPEG standard  ", *[f"{v:6d}" for v in want])
print("   largest difference %.0f, average %.0f" % (abs(got - want).max(), abs(got - want).mean()))
row = 100; r = B[L0 + row * 48:L0 + row * 48 + 48]; print(f"row {row} of the layer, 48 bytes:", *[f"{v:.0f}" for v in r]); print("   brightness (every third), first bit of each byte:", "".join("1" if v > 128 else "0" for v in r[::3]))
bit = (x[L0:L0 + 6144] > 0).reshape(128, 16, 3)                     # 128 rows, 16 bytes a row for each of brightness and two colours
raw = x[L0:L0 + 6144].reshape(128, 16, 3)[..., 0]
T = B[L0:L0 + 6144].reshape(128, 16, 3); on = T[..., 0] > 128; inside = np.zeros_like(on); inside[1:-1, 1:-1] = np.logical_and.reduce([on[1 + i:127 + i, 1 + j:15 + j] for i in (-1, 0, 1) for j in (-1, 0, 1)])
off = np.zeros_like(on); off[1:-1, 1:-1] = np.logical_and.reduce([~on[1 + i:127 + i, 1 + j:15 + j] for i in (-1, 0, 1) for j in (-1, 0, 1)])
# in the layer the bits stand in the order brightness, colour, colour. Brightness 1 and both colours 0 everywhere gives 100100100100100100100100 = 146, 73, 36
for n, q, e in (("1", inside, "146 73 36"), ("0", off, "0 0 0")): print(f"three bytes inside areas of brightness {n} ({q.sum()} groups): average", *[f"{v:.0f}" for v in T[q].mean(0)], "| typical distance from it", *[f"{v:.0f}" for v in np.abs(T[q] - T[q].mean(0)).mean(0)], "| expected with both colour bits 0:", e)
im = np.asarray(Image.open(C).convert("RGB")).astype(float); f = im.reshape(-1); f = f - f.mean(); q = im[5:][inside]; print("community picture, colour inside the same areas: average", *[f"{v:.0f}" for v in q.mean(0)]); print("community picture:", im.shape[1], "x", im.shape[0], "pixels =", f.size, "numbers (red, green, blue in turn)")
W = np.lib.stride_tricks.sliding_window_view(x[:16000], f.size)
def fit(v): v = v - v.mean(); q = W - W.mean(1, keepdims=True); return q @ v / np.sqrt((q ** 2).sum(1) * (v @ v))
c = fit(f); k = int(c.argmax()); far = np.r_[c[:k - 2400], c[k + 2400:]] if k > 2400 else c[k + 2400:]
print(f"   likeness with the sound's values one after another: {c[k]:.3f}, beginning {L0 - k} values before the layer = {(L0 - k) / 48:g} rows of 48")
for n, v in (("upside down", im[::-1]), ("mirrored", im[:, ::-1])): print(f"   the same picture {n}: at most {fit(v.reshape(-1)).max():.2f}")

# drawing: the wave, the last label, the rows, the two pictures
M, d = sheet(1350); words(d, 20, 46, "1. The noise of 970558, 0.28 seconds", n=38)
a, b = 1400, 14300; e = np.linspace(a, b, 961).astype(int); Y = 160
for i, (p, q) in enumerate(zip(e, e[1:])):
    col = ORANGE if S0 <= p < L0 else BLUE if L0 <= p < L0 + 6144 else DIM; d.line([20 + i, Y - x[p:q].max() * 85, 20 + i, Y - x[p:q].min() * 85], fill=col)
words(d, 20, 300, "Orange: labels.", ORANGE, 34); words(d, 290, 300, "Blue: one layer of the picture", BLUE, 34)
words(d, 20, 390, "2. The last label, 14 values as bytes", n=38); y0 = 640; w = 66
for i, (g, t) in enumerate(zip(got, want)):
    X = 40 + i * w; d.rectangle([X, y0 - max(g, 0) * .72, X + 34, y0], fill=INK); d.line([X - 8, y0 - t * .72, X + 42, y0 - t * .72], fill=ORANGE, width=6); d.text((X + 17, y0 + 40), str(t), font=font(30), fill=ORANGE, anchor="ms")
words(d, 20, 730, "White: the sound. Orange: the JPEG standard", ORANGE, 34)
words(d, 20, 820, "3. The layer: 128 rows,", n=38); words(d, 20, 864, "drawn from the sound", n=38); put(M, (raw * .5 + .5) * 255, 20, 890, 440, 440)
words(d, 520, 820, "4. N25_CT13's picture", n=38); words(d, 520, 864, "of July 2024", n=38); put(M, im[5:], 520, 890, 440, 440)
M.save("analysis/season-15-page/worked.png", optimize=True)
