"""LATER ADDITION 3 of CHECKS.txt.   nice PY -B analysis/turned/extra.py > analysis/turned/extra.txt"""
import sys, glob; sys.path[:0] = ["analysis/turned"]
from measure import *; from pictures import frames
rng = np.random.default_rng(1)
for n in ("REDLOC", "LOVE", "RECOVER", "WINGSET"):
    f = [f for f in sorted(glob.glob(f"one-offs/second-channel/*{n}*")) if f.rsplit(".", 1)[-1] in ("mp4", "webm", "mkv")]
    if not f: print(n, "no file"); continue
    x = frames(f[0]); lit = x[x.max((1, 2, 3)) > 60]; a = lit.mean(0); T, q, ql, c = run(a, rng); print(f"{n}, average of {len(lit)} frames | {a.shape[1]} x {a.shape[0]} | tile {T} | {q['n'] if q else 0} groups | limit {q['top'] if q else 0:.2f} | {text(q) if q else '-'} | {c}")
