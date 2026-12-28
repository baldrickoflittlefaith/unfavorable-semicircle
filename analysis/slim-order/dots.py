"""LOCUS: is a finished frame repeated at one place in six? Bright dots and black frames by place. Marks in CHECKS.txt (T against R).   nice python3 -B analysis/slim-order/dots.py > analysis/slim-order/dots.txt"""
import glob, subprocess, numpy as np
A = "archive-org/unfavorablesemicircle_201912/youtube2"; S = np.zeros((6, 2)); K = np.zeros(6)
for v in range(16):
    q = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-i", glob.glob(f"{A}/*LOCUS {v}-*.webm")[0], "-map", "0:v:0", "-frames:v", "60000", "-fps_mode", "passthrough", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    y = np.frombuffer(q, np.uint8).reshape(-1, 2500).astype(np.int16); d = np.abs(y - np.median(y, 1)[:, None]) > 20; d[d.sum(1) > 100] = False; j = (np.arange(len(d) - 1) - 1) % 6; a, b = (d[1:] & d[:-1]).sum(1), d[:-1].sum(1)
    S += np.stack([np.bincount(j, a, 6), np.bincount(j, b, 6)], 1)
    p = np.fromfile(f"viewer/composites/series/locus-{v}.rgb", np.uint8).reshape(-1, 3).max(1) < 60; e = np.flatnonzero(np.diff(np.r_[0, p.astype(int), 0])); x, r = e[::2], e[1::2] - e[::2]; K += np.bincount((x[r == 2] - 1) % 6, minlength=6); n1 = (r == 1).sum() if v == 0 else n1 + (r == 1).sum()
print("sixteen videos, first 60,000 frames each. Share of the dots of a frame that are at the same pixel in the next frame, by place in six (group starts at frame 1):"); print("  ", {f"{i+1}-{(i+1)%6+1}": round(float(s[0] / s[1]), 4) for i, s in enumerate(S)}, "dots counted", int(S[:, 1].sum()))
print("black frames in pairs, by place of the first (all frames):", {f"{i+1}-{(i+1)%6+1}": int(k) for i, k in enumerate(K)}, "| single black frames", int(n1), "| pairs expected if every repeat at one place were a copied frame: about", int(n1 / 6))
