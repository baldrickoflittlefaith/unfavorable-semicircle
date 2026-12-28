"""Triangle lists used by the checks. WORK = temporary folder with v.yuv and packets.csv (first lines of analysis/diagonal-shape/run.sh).   import only"""
import sys, os, numpy as np
sys.path[:0] = ["analysis/diagonal-shape", "analysis/breadth-point"]
from common import video, rgb, yuv, L, W
raw = lambda n: np.fromfile(f"viewer/composites/{n}.rgb", np.uint8).reshape(-1, 3).astype(float)
S0 = 25727 * 6                                             # checked in lags.txt
def load(name):
    """-> triangles x 3 corners x 3"""
    f = f"{W}/tri-{name}.npy"
    if os.path.exists(f): return np.load(f)
    if name == "diagonal": T = rgb(video("v")).reshape(-1, 3, 3)
    elif name[:5] == "slim-": x = raw("series/" + name)[2:]; T = x[:len(x) // 3 * 3].reshape(-1, 3, 3)
    elif name == "breadth":
        import list as li; r = li.starts(li.REP); Q = li.quads(1, r[0][1])[30000:44700]      # faces; a missing corner is taken from the next or last face of the strip (4 = next 1, 3 = next 2)
        Q = Q.copy(); g = np.arange(len(Q) - 1)
        for a, b in ((3, 0), (2, 1)):
            m = np.isnan(Q[g, a]).any(1); Q[g[m], a] = Q[g[m] + 1, b]; m = np.isnan(Q[g + 1, b]).any(1); Q[g[m] + 1, b] = Q[g[m], a]
        Q = Q[~np.isnan(Q).any((1, 2))] if np.isnan(Q).any((1, 2)).mean() == 0 else np.where(np.isnan(Q), np.nanmean(Q, 1, keepdims=True), Q); T = Q[:, [0, 1, 2, 2, 3, 0]].reshape(-1, 3, 3)
    elif name == "stem": T = raw("one-offs/stem")[S0:S0 + 3328 * 6].reshape(-1, 3, 3)      # the part made of eight units of 416 faces (analysis/stem-ball)
    elif name == "locus": T = np.concatenate([raw(f"series/locus-{v}")[601:601 + 7350 * 6] for v in (0, 2)]).reshape(-1, 3, 3)      # faces start at frame 1; the same 7,350 faces of the first and the second (mirrored) copy, put behind one another by us
    else: T = rgb(video(name)).reshape(-1, 3, 3)                                            # a made list after the video: WORK/name.yuv
    np.save(f, T); return T
def runs(T, m, r): b = np.array_split(np.arange(len(T)), max(1, len(T) // m)); return T[np.concatenate([b[i] for i in r.permutation(len(b))])]
