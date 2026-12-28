"""Q = calculated corner of every frame of the mixed part (levels), O = colours sent"""
import sys; sys.path.insert(0, "analysis/breadth-mixed"); from common import *
def table(W):
    a = np.load(W + "/align.npz"); Q = np.concatenate([pred(b, [e], f)[0] for b, (e, f) in enumerate(zip(a["edge"], a["flip"]))]); s = slice(LIM[0], LIM[3053]); return np.arange(s.start, s.stop), P[s], Q, band[s], st[s], c[s], a["edge"], a["flip"]
