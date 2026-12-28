"""Shared: the sound and its grid. sys.argv[1] = work folder with brill.f32 (stereo, 44,100, decoded WebM) and lib.dll (jfxwebkit.dll 8u66, 64-bit)."""
import sys, os; os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"; import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1] + "/"; R = 44100; P0, B, C0 = .71512, .78331644, 16362787; NB = 1690
A = np.memmap(W + "brill.f32", "<f4", "r").reshape(-1, 2); c = 5000 * B
def cut(x, start, n, lo=0): i = int(round(start * R)); return x[max(0, i - lo):i + n + lo]
