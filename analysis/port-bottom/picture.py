"""Rebuilds PORT's picture from the video and lists the pixels of the last 12 rows, the edges and the corners.
    python3 picture.py VIDEO SCRATCH_FOLDER > pixels.txt        numpy, scipy, ffmpeg"""
import subprocess, sys
import numpy as np
from scipy import ndimage as nd
video, out = sys.argv[1:3]
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", video, "-map", "0:v:0", "-fps_mode", "passthrough",
    "-vf", "scale=1:1:flags=area:in_color_matrix=bt601", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
c = np.frombuffer(raw, np.uint8).reshape(-1, 3); np.save(out + "/frames.npy", c)
k = c[np.arange(len(c)) % 6 != 4]
print(f"{len(c)} frames, {len(k)} kept, {332*332} needed")
p = k[:332*332].reshape(332, 332, 3).astype(int); np.save(out + "/port.npy", p)
med = np.stack([nd.median_filter(p[..., i], 5, mode="nearest") for i in range(3)], -1)
A = p.max(-1) >= 55; B = np.abs(p - med).max(-1) > 40
print("row: pixels by (a) >= 55, by (b) differs > 40; groups on that row alone by (a), (b); median colour")
for r in range(320, 332):
    print(r, A[r].sum(), B[r].sum(), nd.label(A[r])[1], nd.label(B[r])[1], np.median(p[r], 0))
for nm, M in (("a", A), ("b", B)):
    l, n = nd.label(M[320:], np.ones((3, 3))); print(f"rule ({nm}): {n} connected groups in the last 12 rows, sizes {np.bincount(l.ravel())[1:].tolist()}")
R = np.zeros((332, 332), bool); R[320:] = 1; R[0] = R[331] = 1; R[:, 0] = R[:, 331] = 1
R[:12, :12] = R[:12, -12:] = 1
print("\nrow column red green blue rules")
for r, q in zip(*np.where(R & (A | B))): print(r, q, *p[r, q], ("a" if A[r, q] else "") + ("b" if B[r, q] else ""))
