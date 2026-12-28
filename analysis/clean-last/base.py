"""base.py : the opening of CLEAN's right channel as a row of values at 500 a second. Used by word.py."""
import sys, os, resource; os.environ["OMP_NUM_THREADS"] = "1"; resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
import numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "mnat-round7"), os.path.join(H, "..", "clean-left")]
from lib import left, video
from lib7 import PH, LAG, rows, ideal
P7 = np.load(os.path.join(H, "pulse.npz"))["P"]
COPIES = [(n, k) for k in ("webm", "rar") for n in (0, 1, 2)]
LIST = np.array([c for k in range(48, 91) for c in (k, 13, 10)], float); NL = len(LIST); NR = 38; T0 = 5 * NR + 2       # values before the list: 38 rounds and a line end
D = 88.2
RAR = os.environ.get("CLEAN_RAR", ".")                                                       # folder with the eight MP4 files of the 2023 archive
PLACE = dict(webm=18534., mp4=18666., rar=20134.)                                           # first look: sample of the first value of the list
def sound(n, k): return left(RAR + "/\u2650CLEAN %d.mp4" % n if k == "rar" else video(n, k), 0, 1.3, 1) + 128
def wave(x, t0, a, b):
    """heights at PH places a value, values a to b-1; value 0 is the first of the list and lies at sample t0"""
    t = t0 + D * (np.arange(a, b)[:, None] + np.arange(PH)[None] / PH); i = np.floor(t).astype(int); w = t - i; return x[i] * (1 - w) + x[i + 1] * w
def text(word=(71, 82, 69, 69, 84)): return np.r_[np.full(LAG, 128.), np.tile(np.array(word, float), NR), [13, 10], LIST, np.full(LAG, 128.)]
def model(v, Q): return np.c_[rows(v), np.ones(len(v) - 2 * LAG)] @ Q.T                     # row i = value i - T0
