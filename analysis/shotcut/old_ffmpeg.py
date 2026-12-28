"""old_ffmpeg.py: the pictures that ffmpeg n2.8 and n3.4 show after "-r f" on a file of F a second (function do_video_out, constant output speed, no filter), calculated from the source, against each video.
Run from the project folder: nice PYTHON -B analysis/shotcut/old_ffmpeg.py > analysis/shotcut/old_ffmpeg.txt"""
import csv, sys
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, "analysis/shotcut")
from speed_rule import C, G, mlt, plain, ranges, rgb, wrong, yuv, B0 as B, L0 as L
def even(x): return int(np.rint(np.float32(float(x))))   # lrintf: ties to the even number
def old(n, F, f, dur=None):
    F = Fr(str(F)); out = []; k = 0; last = 0
    while len(out) < n:
        t = Fr(k) * f / F; d0 = t - len(out); d = Fr(max(1, even(Fr(f) / F))) if dur is None else dur
        delta = d0 + d; nb = 1; nb0 = 0
        if d0 < 0 and delta > 0: d0 = Fr(0)                     # the frame is clipped; delta is not changed
        if delta < Fr(-11, 10): nb = 0
        elif delta > Fr(11, 10): nb = even(delta); nb0 = even(d0 - Fr(6, 10)) if d0 > Fr(11, 10) else 0
        out += [last] * min(nb0, nb) + [k] * (nb - min(nb0, nb)); last = k; k += 1
    return np.array(out[:n])
def line(name, x, F, f, Q=None, first=0):
    n = len(x); s = old(n, F, f)
    if Q is None:
        d = np.abs(np.diff(x, axis=0)).max(1) > 4; w = min(wrong(d, plain(n, F, f, p)) for p in G)
        print(f"{name}\t{F}>{f}\tbest {w:.4f}\told ffmpeg {wrong(d, s):.4f}\tp=0.5 {wrong(d, plain(n, F, f, .5)):.4f}\tShotcut as written {wrong(d, mlt(n, F, f)):.4f}\tShotcut's misplaced repeats due {int((mlt(n, F, f) != plain(n, F, f, .5)).sum())}", flush=True)
    else:
        y = x.mean(1); sc = lambda s: np.corrcoef(y[(s >= 0) & (s < len(Q))], Q[s[(s >= 0) & (s < len(Q))]])[0, 1]
        print(f"{name}\t{F}>{f}\told ffmpeg {sc(s + first):.5f}\tp=0.5 {sc(plain(n, F, f, .5) + first):.5f}\tbest {max(sc(plain(n, F, f, p) + first) for p in np.arange(-240, 241) / 60 + 1e-7):.5f}", flush=True)
if __name__ == "__main__":
    for F, f in ((25, 30), (15, 30), (23, 30), (14, 15), (4, 30), (38, 30), (55.5, 30)):
        s = old(3000, F, f); r = np.array([(plain(3000, F, f, p)[60:] == s[60:]).mean() for p in G]); print(f"rule {F}>{f}: first pictures {s[:16].tolist()}; agrees best ({r.max():.3f}) with p {ranges(r > r.max() - 1e-9)}")
    for w, F, f in (("series/brother-0", 23, 30), ("series/brother-16", 23, 30), ("one-offs/harvest", 14, 15), ("series/fond-0", 4, 30), ("series/dual-0", 15, 30), ("belt/0", 15, 30)): line(w, rgb(C + w + ".rgb"), F, f)
    line("one-offs/lock", rgb(C + "one-offs/lock.rgb"), 38, 30, L()); line("brill 49999", rgb(C + "one-offs/brill-49999-long.rgb"), 38, 30, B())
    for k in (0, 7, 15): line(f"brine {k}", rgb(C + f"brine/{k}.rgb"), 55.5, 30, B(), 10000 * k)
    for w in ("azo-0", "azo-1", "azo-2", "azo-3", "azo-4", "cfo", "coef", "diff", "gen", "node", "port", "run", "revi"): line(w, rgb(C + f"one-offs/{w}.rgb"), 25, 30)
    for r in csv.DictReader(open("analysis/file-habits/measures.tsv"), delimiter="\t"):
        if r["work"] in ("FMI", "SECOND", "STRAND") and r["fps"] == "30": line(r["work"] + " " + r["item"], yuv(r["path"]), 25, 30)
