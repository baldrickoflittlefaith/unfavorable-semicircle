"""python -B small.py WORK      Added after looking: range of the background over a clip, real clips against MADE clips with a step of 1 to 4 levels in one channel every 3 frames."""
import sys, subprocess, numpy as np
from measure import measure
from judge import load
W = sys.argv[1]; S, N, F, L, b, A = load(",".join(W + f"/all0{i}.npz" for i in range(6)))
r = np.array([np.ptp(A[i:i + n, :3], axis=0).max() for i, n in zip(b, L)]); g = np.random.default_rng(5); f = W + "/made/one.mp4"
for s in dict.fromkeys(S): k = S == s; print(f"{s:12s} clips {k.sum():5d}  range: median {np.median(r[k]):.2f}, 99.9% {np.percentile(r[k], 99.9):.2f}, most {r[k].max():.2f}; over 0.7 level {(r[k] > .7).sum()}")
for c in range(3):
    for s in range(1, 5):
        o = []
        for i in range(30):
            col = np.repeat(g.integers(30, 220, (1, 3)), 94, 0); col[(np.arange(94) // 3) % 2 == 1, c] += s; v = np.repeat(np.repeat(col[:, None, None], 50, 1), 50, 2).astype(np.uint8); p = g.integers(0, 50, (10, 2)); v[:, p[:, 0], p[:, 1]] = g.integers(0, 256, (10, 3))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "50x50", "-r", "30", "-i", "-", "-threads", "1", "-c:v", "libx264", "-crf", str((18, 26, 34)[i % 3]), "-pix_fmt", "yuv420p", f], input=v.tobytes(), check=True); o.append(np.ptp(measure(f)[0][:, :3], axis=0).max())
        print("MADE, only", "red green blue".split()[c], "by", s, "levels: range over 0.7 in %.0f%% of 30 clips, median %.2f" % (100 * np.mean(np.array(o) > .7), np.median(o)))
