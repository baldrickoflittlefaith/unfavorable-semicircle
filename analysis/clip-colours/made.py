"""python -B made.py WORK      clips MADE by this project (no originals): constants and planted changes, 50 x 50, 30 a second, x264. Writes WORK/made/ and WORK/made.tsv"""
import sys, os, subprocess, numpy as np
W = sys.argv[1]; os.makedirs(W + "/made", exist_ok=True); g = np.random.default_rng(1); out = open(W + "/made.tsv", "w"); k = 0
def save(name, cols, dots, q, move):
    global k; v = np.repeat(np.repeat(np.clip(np.rint(cols), 0, 255).astype(np.uint8)[:, None, None], 50, 1), 50, 2).copy(); t = len(v); p = g.integers(0, 50, (dots, 2)); c = g.integers(0, 256, (dots, 3))
    for i in range(t):
        if move and i % move == 0: p = g.integers(0, 50, (dots, 2)); c = g.integers(0, 256, (dots, 3))
        v[i, p[:, 0], p[:, 1]] = c
    f = f"{W}/made/{name}-{k}.mp4"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "50x50", "-r", "30", "-i", "-", "-threads", "1", "-c:v", "libx264", "-crf", str(q), "-pix_fmt", "yuv420p", f], input=v.tobytes(), check=True); out.write(f"{name}\t{k}\t{f}\n"); k += 1
for q in (18, 26, 34):
    for dots in (0, 1, 10):
        for i in range(30): save(f"const-q{q}-d{dots}", np.repeat(g.integers(10, 246, (1, 3)), 94, 0), dots, q, 0)
    for i in range(30): save(f"const-q{q}-moving", np.repeat(g.integers(10, 246, (1, 3)), 94, 0), 10, q, 3)
    for hold, n in ((3, 44), (2, 47), (6, 15)):
        for step in (1, 2, 3, 5):
            for i in range(20):
                d = g.normal(size=(n, 3)); d *= step / np.linalg.norm(d, axis=1)[:, None]; save(f"plant-h{hold}-s{step}-q{q}", np.repeat(g.integers(60, 196, (1, 3)) + np.cumsum(d, 0), hold, 0), 10, q, hold)
print(k, "clips")
