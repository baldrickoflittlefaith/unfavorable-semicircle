"""Exploratory: the longest slanting run of black dots at FORM's edge, against random orders.   PY -B form_line.py > form_line.txt"""
import numpy as np; rg = np.random.default_rng(3); J = np.fromfile("../../viewer/composites/one-offs/form-0.rgb", np.uint8).reshape(-1, 3); im = J[:68 * 1664].reshape(68, 1664, 3).astype(int); bl = im.sum(2) < 40
S = [(k, (c - 1614) // 4, r, c) for k, r in enumerate(range(2, 56, 4)) for c in range(1614 + 4 * (k % 2), 1664, 8)]
v = np.array([bl[r + 1:r + 3, c:min(c + 4, 1664)][:, (0 if c + 4 > 1664 else 1):(None if c + 4 > 1664 else 3)].mean() > .5 for _, _, r, c in S]); at = {(k, j): n for n, (k, j, _, _) in enumerate(S)}; D = []
for s in (1, -1):
    for (k, j) in at:
        if (k - 1, j - s) not in at:
            q = []
            while (k, j) in at: q.append(at[k, j]); k += 1; j += s
            D.append(q)
def longest(v):
    b = (0, None)
    for q in D:
        n = 0
        for i in q:
            n = n + 1 if v[i] else 0
            if n > b[0]: b = (n, i)
    return b
n, e = longest(v); print(f"{len(S)} places above the two full rows, {v.sum()} black ({v.mean():.3f}); longest slanting run {n} dots, ending at row {S[e][2]}, column {S[e][3]}; longest possible {max(map(len, D))}")
z = np.array([longest(rg.permutation(v))[0] for _ in range(100000)]); print("random orders of the same dots: middle %d, highest %d, as long or longer %d of 100,000" % (np.median(z), z.max(), (z >= n).sum()))
