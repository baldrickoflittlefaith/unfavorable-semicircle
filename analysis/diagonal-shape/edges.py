"""Check 2: do edges pair up in opposite directions?"""
import numpy as np; from common import *
rng = np.random.default_rng(0); c = np.load(f"{W}/colours.npy"); n = len(c) // 3; T = c.reshape(n, 3, 3)
def show(name, T):
    for tol in (.5, 1., 2.): m, o, s, O, S = edges(T, tol); print(f"  {name:46s} equal within {tol}: {m:6d} usable edges | opposite partner {o:.3f}, same-way partner {s:.3f} | meetings {O} : {S} = {O / max(S, 1):.2f}")
print("DIAGONAL"); show("threes from frame 0", T); show("NO 1, threes from frame 1", c[1:-2].reshape(-1, 3, 3)); show("NO 2, threes from frame 2", c[2:-1].reshape(-1, 3, 3)); show("NO 3, corners swapped, colour alike", swapped(T, rng)); show("NO 4, half of the threes turned round", turned(T, rng))
q = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(float); q = yuv(q[:len(q) // 6 * 6].reshape(-1, 6, 3)[:, :3]); print("CULLET, first three of every six"); show("YES", q[:14700]); show("YES, half of the threes turned round", turned(q[:14700], rng))
print("Corners equal (within 1.0) to a corner of the three k later: share of threes, highest k from 1 to 200")
def lag(T): return np.array([(np.abs(T[k:, :, None] - T[:-k, None]).max(-1) <= 1).any((1, 2)).mean() for k in range(1, 201)])
a, b = lag(T), lag(swapped(T, rng)); o = np.argsort(-a)[:12]; print("  DIAGONAL", [(int(i) + 1, round(float(a[i]), 3)) for i in o]); print("  NO 3    ", [(int(i) + 1, round(float(b[i]), 3)) for i in o])
s = L(rgb(T) - rgb(T[:, [1, 2, 0]])); print("length of an edge, levels, 10th 50th 90th 99th in 100:", np.percentile(s, [10, 50, 90, 99]).round(1), "| share of edges of 4 or more: %.3f" % (s >= 4).mean())
