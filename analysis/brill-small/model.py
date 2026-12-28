"""Shared: the step profile of a picture and the profiles that every size, block and method of enlargement predicts."""
import sys, numpy as np
from PIL import Image
sys.path.insert(0, "analysis/brill-genuine")
METHODS = {"nearest": Image.NEAREST, "bilinear": Image.BILINEAR, "bicubic": Image.BICUBIC, "area": Image.BOX}
BLOCKS = (1, 2, 4, 8, 16)
def clean(v, n8=True):
    """list(s) of gaps along the last axis: running mean of 31 and the means of the places modulo 8 taken out, length 1"""
    v = np.atleast_2d(np.asarray(v, float)); k = np.ones(31) / 31; p = np.pad(v, ((0, 0), (15, 15)), "reflect")
    c = np.cumsum(np.pad(p, ((0, 0), (1, 0))), 1); v = v - (c[:, 31:] - c[:, :-31]) / 31
    if n8:
        v = v.copy()
        for i in range(8): v[:, i::8] -= v[:, i::8].mean(1, keepdims=True)
    return v / (np.sqrt((v ** 2).sum(1, keepdims=True)) + 1e-12)
def edges(N, method, n=1000):
    """n-1 gaps x N-1 source borders: how much of an edge at that border falls into that gap"""
    # an edge at border e = sum of the weights of the source pixels right of it
    step = (np.arange(N)[None] >= np.arange(1, N)[:, None]).astype(np.float32)          # N-1 pictures of one row
    out = np.asarray(Image.fromarray(step, "F").resize((n, N - 1), METHODS[method]) if False else
                     Image.fromarray(step).resize((n, N - 1), METHODS[method], box=(0, 0, N, N - 1)))
    return np.abs(np.diff(out, axis=1)).T
def templates(N, method, blocks=BLOCKS, n=1000):
    G = edges(N, method, n); e = np.arange(1, N); keys, T = [], []
    for B in blocks:
        for o in range(B): keys.append((N, B, method, o)); T.append(G[:, e % B == o].sum(1))
    return keys, np.array(T)
def profile(Y, T=12, known=None):
    """steps between columns; for rows give the turned picture"""
    d = np.abs(np.diff(Y, axis=1)) > T
    if known is None: return d.mean(0)
    k = known[:, 1:] & known[:, :-1]; return (d & k).sum(0) / np.maximum(k.sum(0), 1)
BANDS = [(160 + 140 * i, 300 + 140 * i) for i in range(6)]
def split(Y):
    """training part and the three test bands (strips along axis 0)"""
    return np.concatenate([Y[:160]] + [Y[a:b] for a, b in BANDS[::2]]), [Y[a:b] for a, b in BANDS[1::2]]
