"""Draws RELOCK's sound with one period of 1/61 second as one row of pixels, left and right. Run: python3 rows.py RELOCK.webm OUTFOLDER
Brightness: silence is grey, higher values lighter, lower values darker."""
import subprocess, sys, numpy as np
from PIL import Image
R = 48000; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "2", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, "f4").reshape(-1, 2).astype(float)
W = 262; n = int(len(x) / R * 61); g = (np.arange(n)[:, None] * W + np.arange(W)) / (61 * W) * R + 0
i = np.minimum(np.round(g).astype(int), len(x) - 1); A = x[i]  # rows x W x 2
print(A.shape, np.abs(x).max())
for c, name in ((0, "left"), (1, "right")):
    for a, b in ((2400, 3600), (30000, 31200), (61500, 62700), (90000, 91200)):
        Image.fromarray(np.uint8(np.clip(A[a:b, :, c] * 127 + 128, 0, 255))).save(f"{sys.argv[2]}/{name}-{a}.png")
m = np.concatenate([np.concatenate([np.uint8(np.clip(A[a:a + 900, :, c] * 127 + 128, 0, 255)) for a in (2400, 30000, 61500, 90000)], 1) for c in (0,)]); Image.fromarray(m).save(sys.argv[2] + "/four.png")
q = np.sqrt((A**2).mean(1)).mean(1); np.save(sys.argv[2] + "/loud.npy", q); w = 500
Image.fromarray(np.uint8(np.clip(q[:len(q) // w * w].reshape(-1, w) * 255, 0, 255))).resize((1000, 804), 0).save(sys.argv[2] + "/periods500.png")
