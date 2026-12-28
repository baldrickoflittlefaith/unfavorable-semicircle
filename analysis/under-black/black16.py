"""Which encoder leaves black 16 x 16 pixels resting at Y 14, U and V 131, as LONE and RETIO's pause do? Black with LONE's marks, encoded by several programs at several qualities.
  python3 analysis/under-black/black16.py SCRATCHFOLDER LONE_VIDEO"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from under import frames
import measure as M
S, p = sys.argv[1:3]; Y, U, V = map(np.concatenate, zip(*frames(p)))
key = [0, 156, 312, 394, 476, 632, 788, 871, 954, 1110, 1266, 1349, 1431, 1587, 1743, 1826, 1909, 2065, 2221, 2304, 2386, len(Y)]
G = np.array([Y[a:b].mean(0) for a, b in zip(key, key[1:])]); up, un = np.maximum(G - 16, 0), np.maximum(16 - G, 0); c = lambda X: np.mean([M.corr(X[i].ravel(), X[j].ravel()) for i in range(1, 21) for j in range(i)])
mark = up.mean(0) >= 3; rest = ~mark
print(f"LONE between key frames (21 separate starts): visible part alike {c(up):.2f}; part under black alike {c(un):.2f}, and at least two pixels away from the marks", end=" ")
from scipy.ndimage import binary_dilation
far = ~binary_dilation(mark, np.ones((3, 3)), iterations=1); far[:2] = False; print(f"{np.mean([M.corr(un[i][far], un[j][far]) for i in range(1, 21) for j in range(i)]):.2f} ({far.sum()} places)")
A = np.full(Y.shape, 16, np.uint8); A[:, mark] = np.clip(16 + 2 * (Y[:, mark].astype(int) - 16), 16, 235); C = np.full((len(Y), 128), 128, np.uint8); raw = np.concatenate([A.reshape(len(Y), -1), C], 1).tobytes()
for name, o, e in [("H.264, " + str(q), ["-c:v", "libx264", "-crf", str(q)], "mp4") for q in (23, 35, 45, 51)] + [("MPEG-4, " + str(q), ["-c:v", "mpeg4", "-q:v", str(q)], "avi") for q in (2, 5, 10, 20, 31)] + [("H.263/FLV, " + str(q), ["-c:v", "flv1", "-q:v", str(q)], "flv") for q in (5, 15, 31)] + \
        [("VP8, " + str(q), ["-c:v", "libvpx", "-qmin", str(q), "-qmax", str(q), "-b:v", "1M"], "webm") for q in (4, 20, 40, 55, 63)] + [("VP9, " + str(q), ["-c:v", "libvpx-vp9", "-crf", str(q), "-b:v", "0"], "webm") for q in (30, 50, 63)] + [("MPEG-2, " + str(q), ["-c:v", "mpeg2video", "-q:v", str(q)], "mpg") for q in (5, 31)] + [("WMV2, " + str(q), ["-c:v", "wmv2", "-q:v", str(q)], "avi") for q in (5, 15, 31)] + [("Motion JPEG, " + str(q), ["-c:v", "mjpeg", "-q:v", str(q), "-pix_fmt", "yuvj420p"], "avi") for q in (5, 31)]:
    f = f"{S}/b16.{e}"; r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "16x16", "-r", "30", "-i", "-"] + o + ["-r", "30", "-threads", "1", f], input=raw, capture_output=True)
    if r.returncode: print(name, "not possible"); continue
    q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-f", "rawvideo", "-pix_fmt", "yuvj420p" if e == "avi" and "JPEG" in name else "yuv420p", "-"], capture_output=True).stdout; x = np.frombuffer(q, np.uint8); x = x[:len(x) // 384 * 384].reshape(-1, 384)
    print(f"{name}: under 16 {100 * (x[:, :256] < 16).mean():.0f}%, commonest Y {np.bincount(x[:, :256].ravel()).argmax()}, U {np.bincount(x[:, 256:320].ravel()).argmax()}, V {np.bincount(x[:, 320:].ravel()).argmax()}, lowest {x[:, :256].min()}, brightest mark {x[:, :256].max()}")
