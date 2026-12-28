"""Second check of the order of CULLET's faces, from the video's frames only: blocks of 16 faces, four rows of four.   python3 lead_check_order.py"""
import numpy as np
x = np.fromfile("viewer/composites/one-offs/cullet.rgb", "u1").reshape(-1, 3).astype(float); n = len(x) // 6
q = x[:n * 6].reshape(n, 6, 3)[:, [0, 1, 2, 4]]                       # the four corners of each face
size = np.linalg.norm(q - q.mean(1, keepdims=True), axis=2).mean(1)
d = lambda a, b: np.linalg.norm(a - b, axis=1)
i = np.arange(n - 32); big = lambda j: (size[i] > 2) & (size[i + j] > 2)
print("faces %d = 16 x %g" % (n, n / 16))
side = (d(q[i, 3], q[i + 1, 0]) < 3) & (d(q[i, 2], q[i + 1, 1]) < 3); s = big(1)
for w in (3, 4, 5, 8): print("next face joins side to side, by place in a row of %d:" % w, [round(float(side[s & (i % w == k)].mean()), 3) for k in range(w)])
below = (d(q[i, 1], q[i + 4, 0]) < 3) & (d(q[i, 2], q[i + 4, 3]) < 3); s = big(4)
print("face four later joins below, by row in a block of 16:", [round(float(below[s & (i % 16 // 4 == k)].mean()), 3) for k in range(4)])
r = np.random.default_rng(0).permutation(n - 32); print("random pairs: %.4f" % ((d(q[i, 3], q[r, 0]) < 3) & (d(q[i, 2], q[r, 1]) < 3)).mean())
