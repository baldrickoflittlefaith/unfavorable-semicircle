"""Why does the Hearthstone icon come out of LOCK's peaks as a negative? Idea: it is not stored as one. Each pixel is four bytes; read backwards they are
see-through (255 inside the icon), red, green, blue. The one peak in each pixel would be the see-through byte, standing out more where the colours are dark.
Marks, written before running. With the icon's bytes as they are, NOT negated, and no learned filter (only a running mean of nine bytes taken from both sides, as in the
program check), 0:35 to 1:35: (a) likeness of bytes and wave over 0.5 at the calculated place, and higher there than when moved by 1 to 3 bytes; (b) in over 90% of pixels the highest
of the four values in the sound is the see-through one. Rival, a stored negative (colours turned over, see-through byte as it is): must do worse in (a).
  nice python3 -B analysis/family-pages/lock_negative.py LOCK.f32 > analysis/family-pages/lock_negative.txt"""
import sys, numpy as np
from PIL import Image
R = 48000; S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); fast = lambda v: v - np.convolve(v, np.ones(9) / 9, "same")
im = np.asarray(Image.open("sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png").convert("RGBA").resize((256, 256), Image.LANCZOS)).astype(float)[:, ::-1]
print("share of the icon with see-through byte 255:", round(float((im[..., 3] == 255).mean()), 3))
real = im[..., [3, 0, 1, 2]].reshape(-1); neg = im.copy(); neg[..., :3] = 255 - neg[..., :3]; neg = neg[..., [3, 0, 1, 2]].reshape(-1)
start = 1.22 * R; a, b = (int((t * R - start) / 32) // 1024 * 1024 for t in (35, 96)); cor = lambda p, q: float(np.corrcoef(p, q)[0, 1])
def wave(o): s = int(round(start + a * 32 + o)); return np.asarray(S[s:s + (b - a) * 32, 0], float).reshape(-1, 32).mean(1)
fine = max((cor(fast(real[a:b]), fast(wave(o))), o) for o in range(-128, 129, 8)); print("best place within a pixel of 1.22 s:", fine[1], "samples"); W = wave(fine[1]); w = fast(W)
print("likeness, bytes moved by -3 to 3 | icon as it is:", [round(cor(np.roll(fast(real[a:b]), k), w), 3) for k in range(-3, 4)], "| colours turned over:", [round(cor(np.roll(fast(neg[a:b]), k), w), 3) for k in range(-3, 4)])
Q = W.reshape(-1, 4); print("which of the four values is highest (see-through, red, green, blue):", np.round(np.bincount(Q.argmax(1), minlength=4) / len(Q), 3).tolist(), "; mean of each:", Q.mean(0).round(3).tolist())
L = real[a:b].reshape(-1, 4)[:, 1:].mean(1); print("brightness of the pixel against the height of the first value:", round(cor(L, Q[:, 0]), 3), "; against each value less the other three:", [round(cor(L, Q[:, j] - np.delete(Q, j, 1).mean(1)), 3) for j in range(4)])
