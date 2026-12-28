"""Sorts every soundtrack by how much cancels, from the scan.  python -I -B classes.py OUTDIR > classes.txt"""
import sys, pathlib, io, contextlib, collections, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
with contextlib.redirect_stdout(io.StringIO()): import leads as l
G = collections.OrderedDict((k, []) for k in ("silent", "one side empty", "sides unrelated (median of 150 to 2,400 Hz: under 3 dB cancels)", "partly alike (3 to 15 dB)", "nearly the same (15 to 35 dB)", "the same recording (35 dB or more)"))
for k, d in l.Z.items():
    n = l.name(d)[:38]; h = len(d["t"])*30/3600
    if not len(d["t"]): G["silent"].append((n, float(d["secs"])/3600)); continue
    e = np.median(d["lv"].min(1)); m = -np.median(d["K"][:, 1, 1:5]); g = list(G); G[g[1] if e < -80 else g[2] if m < 3 else g[3] if m < 15 else g[4] if m < 35 else g[5]].append((n, h))
for g, v in G.items(): print(f"{g}: {len(v)}, {sum(h for _, h in v):.1f} h\n    " + "; ".join(sorted(n for n, _ in v)))
