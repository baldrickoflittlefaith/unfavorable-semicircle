"""python -B made_one.py WORK      MADE clips, step up and down by 1 to 6 levels in ONE of red, green, blue every 3 frames, ten dots, 94 frames. Prints the share of the clips and steps seen at T = 1."""
import sys, os, subprocess, numpy as np
from measure import measure
W = sys.argv[1]; os.makedirs(W + "/made", exist_ok=True); g = np.random.default_rng(2); f = W + "/made/one.mp4"
for c in range(3):
    for s in range(1, 7):
        seen, part = [], []
        for i in range(20):
            col = np.repeat(g.integers(30, 220, (1, 3)), 94, 0); col[(np.arange(94) // 3) % 2 == 1, c] += s; v = np.repeat(np.repeat(col[:, None, None], 50, 1), 50, 2).astype(np.uint8); p = g.integers(0, 50, (10, 2)); v[:, p[:, 0], p[:, 1]] = g.integers(0, 256, (10, 3))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "50x50", "-r", "30", "-i", "-", "-threads", "1", "-c:v", "libx264", "-crf", str((18, 26, 34)[i % 3]), "-pix_fmt", "yuv420p", f], input=v.tobytes(), check=True)
            d = np.abs(np.diff(measure(f)[0][:, :3], axis=0)).max(1); seen.append((d > 1).any()); part.append((d[2::3] > 1).mean())
        print("only", "red green blue".split()[c], "by", s, "levels: clips with a change %.0f%%, steps seen %.0f%%" % (100 * np.mean(seen), 100 * np.mean(part)), flush=True)
