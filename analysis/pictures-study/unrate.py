"""Undo frame-rate conversion: videos made at F frames/s but stored at 30 have repeated or missing frames.
Fits the phase of the repeats for each video, then keeps one frame per original frame.
Usage: unrate.py F OUT.rgb FILE...   (F is the original rate, e.g. 23)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *


def source_index(n, f, phase):
    return np.floor(np.arange(n) * f / 30 + phase).astype(int)


def fit(px, f):
    """Best phase, and the share of supposed repeats that really are repeats."""
    d = np.abs(np.diff(px, axis=0)).max(1) > 2
    best = (-1, 0, 0)
    for ph in np.arange(0, 1, 1 / 60):
        rep = np.diff(source_index(len(px), f, ph)) == 0
        wrong = (d & rep).sum() / max(1, d.sum())
        if best[0] < 0 or wrong < best[0]: best = (wrong, ph, rep.mean())
    return best


if __name__ == "__main__":
    f, out = float(sys.argv[1]), []
    for p in sys.argv[3:]:
        px = load([p]); w, ph, r = fit(px, f)
        s = source_index(len(px), f, ph); keep = np.r_[True, np.diff(s) > 0]
        k = px[keep]; out.append(k)
        print(os.path.basename(p), len(px), "->", len(k), "phase %.3f" % ph, "changes at a repeat: %.4f (chance %.3f)" % (w, r))
    a = np.concatenate(out); a.astype(np.uint8).tofile(sys.argv[2]); print("total", len(a), "side", len(a) ** .5)
