"""Check 1: one held colour or three points?   python held.py make | python held.py"""
import sys, numpy as np; from common import *
c = video("v"); n = len(c) // 3; T = c[:n * 3].reshape(n, 3, 3)
if sys.argv[1:] == ["make"]:
    m = np.rint(np.median(T, 1)).astype(np.uint8).repeat(3, 0); np.hstack([m[:, :1].repeat(2500, 1), m[:, 1:2].repeat(625, 1), m[:, 2:].repeat(625, 1)]).tofile(f"{W}/held.yuv"); np.save(f"{W}/colours.npy", c); sys.exit()
np.set_printoptions(precision=3, suppress=True, linewidth=200)
for name, x in (("DIAGONAL", c), ("OURS, held, same rate", video("held1")), ("OURS, held, half rate", video("held2"))):
    p = rgb(x[:n * 3].reshape(n, 3, 3)); d = [L(p[:, i] - p[:, j]) for i, j in ((0, 1), (1, 2), (0, 2))]; into = np.r_[0, L(p[1:, 0] - p[:-1, 2])]; k = into > 6
    print(f"== {name}: {len(x)} frames"); print("  middle, 90th and 99th in 100 of the difference between frames 1-2, 2-3, 1-3 of a three:", *(np.percentile(q, [50, 90, 99]).round(2) for q in d))
    print("  share of threes with d23 over 2, 4, 6, 10 levels:", [round(float((d[1] > q).mean()), 4) for q in (2, 4, 6, 10)], "| d12 the same:", [round(float((d[0] > q).mean()), 4) for q in (2, 4, 6, 10)])
    print(f"  threes entered with a change over 6: {k.sum()}; middle d12 {np.median(d[0][k]):.2f}, d23 {np.median(d[1][k]):.2f}, d13 {np.median(d[2][k]):.2f}")
    q = np.maximum(d[0], d[1])[1:-1] > 6; u = p[1:-1][q]; line = p[2:, 0][q] - p[:-2, 2][q]; e = u[:, 2] - u[:, 0]; cs = np.abs((line * e).sum(1)) / (L(line) * L(e) + 1e-9); print(f"  threes with an inner difference over 6: {q.sum()}; how far frame 1 to 3 points along the line from the colour before to the colour after (0 = across, 1 = along; chance 0.5): {np.median(cs) if q.sum() else 0:.2f}")
