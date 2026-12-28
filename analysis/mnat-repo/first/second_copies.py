"""The five SECOND clips that survive as copies on YouTube: row length inside each, and where each stands in extra's picture of the second run.  Rows of 599 would tie a clip to STRAND 0 to 99.
  python3 -I second_copies.py PROJECT"""
import sys, subprocess, numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None; P = sys.argv[1] + "/"
f = np.asarray(Image.open(P + "sources/community-wiki/docs/SECOND.composite.reduced.full.jpg").convert("L")).astype(float).ravel()
def slide(q, x):
    n = 1 << 24; q = q - q.mean(); r = np.fft.irfft(np.fft.rfft(x, n) * np.conj(np.fft.rfft(q, n)), n)[:len(x) - len(q) + 1]; a = np.cumsum(np.r_[0, x]); b = np.cumsum(np.r_[0, x * x]); m = len(q); v = b[m:] - b[:-m] - (a[m:] - a[:-m]) ** 2 / m; return r / np.sqrt(np.maximum(v, m * 4.) * (q @ q))
def like(a, b): a = a - a.mean(0); b = b - b.mean(0); return float((a * b).sum() / ((a * a).sum() * (b * b).sum() + 1e-9) ** .5)
for n, k in ((737, "FC3TFXtwRKo"), (2054, "vOra5i8zTsE"), (2055, "ti-dVW442Q4"), (2057, "9tj_mZ8aAaE"), (2106, "r9Fsa2TjMXA")):
    r = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", P + "sources/web-finds/youtube-reuploads/" + k + ".mp4", "-vf", "crop=iw/2:ih/2,scale=1:1:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE).stdout, np.uint8).reshape(-1, 3).astype(float)
    u = r[[j % 6 != 4 for j in range(len(r))]]; s = {w: like(u[w:], u[:-w]) for w in range(300, 1500)}; o = sorted(s, key=s.get)[::-1]; c = slide(r[:2150] @ [.299, .587, .114], f); j = int(c.argmax())
    print(n, len(r), "frames,", len(u), "pixels; best row lengths", [(w, round(s[w], 3)) for w in o[:3]], "at 599: %.3f;" % s[599], "best place in the picture: clip %.2f, likeness %.2f, next elsewhere %.2f" % (j / 2159.52, c[j], np.r_[c[:max(0, j - 9000)], c[j + 9000:]].max()))
