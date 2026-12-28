"""V1. Is the picture set a chain of 46 pictures at 128, 64, 32, 16, 8, 4 blocks wide, smallest first?  python3 -B chain.py FORM2.npy OUT.png
Everything is counted back from one place, the clean end of the largest set (sample 27,757,360). A block is 8 samples."""
import sys, numpy as np
from PIL import Image
x = np.load(sys.argv[1], mmap_mode="r")[0]; END = 27757360; n = 46
T = np.exp(-2j * np.pi * np.arange(8) / 8); r = lambda u, v: float(np.corrcoef(np.ravel(u), np.ravel(v))[0, 1])
S = {}; busy = {}; e = END
for w in (128, 64, 32, 16, 8, 4):
    a = e - n * w * w * 8; Y = np.asarray(x[a:e], float).reshape(n, w, w, 8); S[w] = Y; busy[w] = 1 - np.minimum(np.abs(Y @ T).mean(2) / 8 / .6, 1)      # 1 = no trace of the empty 4+4 pattern in this row
    print("%3d blocks wide: samples %d to %d (%.2f to %.2f s)" % (w, a, e, a / 44100, e / 44100)); e = a
prof = {}
for w in S: prof[w] = busy[w]
half = lambda p: p.reshape(n, -1, 2).mean(2)
for w in (128, 64, 32, 16):
    A, B = half(prof[w]), prof[w // 2]; sh = {k: r(A[max(0, -k):n - max(0, k)], B[max(0, k):n - max(0, -k)]) for k in range(-10, 11)}; b = max(sh, key=sh.get)
    hA, hB = A.sum(1), B.sum(1); print("%d against %d: busy rows, all pictures, r %.3f; upside down %.3f; best picture shift %d (next best %.3f); height of the band, picture by picture, r %.3f" % (w, w // 2, r(A, B), r(A, B[:, ::-1]), b, sorted(sh.values())[-2], r(hA, hB)))
    # place: does the counted-back start fit best? slide the smaller set by rows
    a = END - sum(n * v * v * 8 for v in S if v >= w // 2); v = w // 2; o = {}
    for k in range(-v, v + 1): Z = np.asarray(x[a + k * v * 8:a + k * v * 8 + n * v * v * 8], float).reshape(n, v, v, 8); o[k] = r(A, 1 - np.minimum(np.abs(Z @ T).mean(2) / 8 / .6, 1))
    b = max(o, key=o.get); print("   slid by rows: best at %d rows (r %.3f), at 0 rows %.3f" % (b, o[b], o[0]))
    # whole picture, dot by dot: brightness averaged over a block
    A = S[w].mean(3).reshape(n, v, 2, v, 2).mean((2, 4)); B = S[v].mean(3); print("   dot by dot: r %.3f, against the next picture %.3f, upside down %.3f" % (r(A, B), r(A[:-1], B[1:]), r(A, B[:, ::-1])))
im = np.full((4 * 260 + 0, 12 * 130), 128.)
Q = S[128].mean(3)
im = np.full((4 * 130, 12 * 130), 128.)
for i in range(n): q, c = divmod(i, 12); im[q * 130:q * 130 + 128, c * 130:c * 130 + 128] = Q[i] * 127 + 128
Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).save(sys.argv[2])
