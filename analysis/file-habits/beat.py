"""beat.py: average small step in colour at each place in a group of six frames -> beat.tsv. A video made at 25 and saved at 30 has one place where nothing moves.
Works on slow, smooth videos too, where frame_rule.py sees too few big changes. Steps are cut off at 3 levels so that a few jumps don't rule.
"still" = the smallest of the six against the middle of the other five; 0 is a perfect repeat, 1 none. "splits" = the same place wins in each of 8 pieces.
Run: nice python3 -I analysis/file-habits/beat.py [frames, 60000]"""
import csv, os, sys
sys.path.insert(0, os.path.abspath("analysis/file-habits"))
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from measure import yuv
N = sys.argv[1] if len(sys.argv) > 1 else "60000"
def one(r):
    x = yuv(r["path"], int(r["w"]), int(r["h"]), [], ["-frames:v", N])[:, :3]; s = np.minimum(np.abs(np.diff(x, axis=0)).sum(1), 3.); k = np.arange(1, len(x)) % 6
    m = np.array([s[k == i].mean() for i in range(6)]); j = int(m.argmin()); o = np.median(np.delete(m, j)); L = len(s) // 8
    sp = sum(int(np.argmin([s[p * L:(p + 1) * L][k[p * L:(p + 1) * L] == i].mean() for i in range(6)])) == j for p in range(8))
    return "\t".join([r["account"], r["work"], r["item"], str(len(x)), " ".join("%.4f" % v for v in m), str(j), "%.3f" % (m[j] / o if o else 1), str(sp)])
if __name__ == "__main__":
    rows = [r for r in csv.DictReader(open("analysis/file-habits/measures.tsv"), delimiter="\t") if r["fps"] == "30" and int(float(r["frames"])) > 500 and r["account"] not in ("copy",) and "news" not in r["work"]]
    by = {}
    for r in rows: by.setdefault((r["account"], r["work"]), []).append(r)
    rows = [r for g in by.values() for r in (g if g[0]["account"] in ("OT", "third") else g[:6])]
    with ProcessPoolExecutor(3) as ex, open("analysis/file-habits/beat.tsv", "w") as f:
        f.write("account\twork\titem\tframes\tmean_step_by_place\tplace\tstill\tsplits\n")
        for l in ex.map(one, rows): f.write(l + "\n"); f.flush()
