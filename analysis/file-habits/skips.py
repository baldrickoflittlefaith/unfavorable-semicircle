"""skips.py: did a video lose pictures before one in six was repeated (30 to 25 to 30 a second)? -> skips.txt
For each video with a repeat every six frames: the step at each place, against the size a double step would have in the same video (two ordinary steps running, measured
away from the repeat). "skip" = how far the biggest place has got from an ordinary step (0) to a double step (1). Whole videos. First, ffmpeg itself is run
on a made-up smooth video, both ways. Run: nice python3 -I analysis/file-habits/skips.py"""
import os, subprocess
import numpy as np
C = "viewer/composites/"; out = open("analysis/file-habits/skips.txt", "w")
def look(name, x):
    x = x.astype(np.float32); one = np.minimum(np.abs(np.diff(x, axis=0)).sum(1), 60); two = np.minimum(np.abs(x[2:] - x[:-2]).sum(1), 60); k = np.arange(1, len(x)) % 6
    m = np.array([one[k == c].mean() for c in range(6)]); lo = int(m.argmin()); rest = [c for c in range(6) if c != lo]; hi = max(rest, key=lambda c: m[c]); base = np.median(m[rest])
    k2 = np.arange(1, len(x) - 1) % 6; use = [c for c in range(6) if lo not in (c, (c + 1) % 6) and hi not in (c, (c + 1) % 6)]; dbl = np.mean([two[k2 == c].mean() for c in use]) if use else np.nan
    q = np.arange(len(one)) * 10 // len(one); wins = sum(max(rest, key=lambda c: one[(q == a) & (k == c)].mean()) == hi for a in range(10))
    s = f"{name:22s} still place {lo} ({m[lo] / base:.2f}) | biggest place {hi}, {(hi - lo) % 6} after it ({m[hi] / base:.2f}, wins {wins}/10) | a double step here would be {dbl / base:.2f} | skip {(m[hi] - base) / (dbl - base):.2f}"
    print(s); print(s, file=out, flush=True)
def ff(raw, a, b): return subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "2x2", "-r", str(a), "-i", "-", "-r", str(b), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], input=raw, capture_output=True).stdout
r = np.random.default_rng(2); w = np.cumsum(r.normal(0, 3, (60000, 3)), 0); w = np.abs((w + 255) % 510 - 255).astype(np.uint8); raw = w.repeat(4, 0).tobytes(); un = lambda b: np.frombuffer(b, np.uint8).reshape(-1, 4, 3)[:, 0]
look("ffmpeg 25 to 30", un(ff(raw, 25, 30))); look("ffmpeg 30 to 25 to 30", un(ff(ff(raw, 30, 25), 25, 30)))
N = [f"series/locus-{j}" for j in (0, 5, 12, 15)] + ["series/breadth-0", "series/breadth-1"] + [f"series/moth-{j}" for j in (0, 1, 2, 12, 30, 45)] + ["one-offs/" + n for n in "stem cullet root port run node coef cfo gen diff azo-0 azo-1 azo-2 azo-3 azo-4 revi".split()]
for n in N:
    if os.path.exists(C + n + ".rgb"): look(n, np.fromfile(C + n + ".rgb", np.uint8).reshape(-1, 3))
import csv, sys; sys.path.insert(0, os.path.abspath("analysis/file-habits")); from measure import yuv
done = set()
for r in csv.DictReader(open("analysis/file-habits/measures.tsv"), delimiter="\t"):
    if r["account"] == "twitter2" and r["work"] in ("FMI", "SECOND", "STRAND"): look(f"{r['work']} {r['item'][:12]}", yuv(r["path"], int(r["w"]), int(r["h"]), [], [])[:, :3])
