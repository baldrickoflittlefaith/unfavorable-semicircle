"""Shared: the marks, and the two kinds of shuffles of CHECKS.txt."""
import itertools, numpy as np
H, L = [np.array([int(c) for c in s], np.int8) for s in open("analysis/harvest-marks/marks.txt").read().split()]
def runs(b): return np.diff(np.r_[0, np.flatnonzero(np.diff(b)) + 1, len(b)])
def shufA(b, r): return r.permutation(b)
def shufB(b, r):
    q = runs(b).copy(); q[::2] = r.permutation(q[::2]); q[1::2] = r.permutation(q[1::2]); return np.repeat((np.arange(len(q)) % 2) ^ b[0], q).astype(np.int8)
