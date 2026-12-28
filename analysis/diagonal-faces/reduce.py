"""Middle colors of the frames of made videos (Y, U, V), sizes of the triangles; removes the raw frames.   WORK=... PYTHON -B reduce.py NAME...     from the project folder"""
import os, sys, numpy as np; sys.path.insert(0, "analysis/diagonal-shape"); from common import video, yuv, rgb, L, W
for n in sys.argv[1:]:
    v = "v" if n == "diagonal" else "v-" + n; a = video(v); np.save(f"{W}/yuv-{n}.npy", a); T = rgb(a).reshape(-1, 3, 3); e = np.sort(L(T - np.roll(T, -1, 1)), 1); x = ""
    if n != "diagonal": d = np.abs(a - np.rint(yuv(np.clip(np.load(f"{W}/made-{n}.npy")[:14700].reshape(-1, 3), 0, 255)))); x = f" | Y within 0.5: {(d[:, 0] <= .5).mean():.2f}; U, V within 1: {(d[:, 1:] <= 1).mean():.2f}"; os.remove(f"{W}/{v}.yuv"); os.remove(f"{W}/tri-v-{n}.npy")
    print(n, len(T), "triangles; middle side, 25 50 75 90 in 100:", np.percentile(e[:, 1], [25, 50, 75, 90]).round(2), x, flush=True)
