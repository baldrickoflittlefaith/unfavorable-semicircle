"""Makes and scans the remake (remake.py) of every single video, and of some of BROAD, BROTHER and CLEAN, that has levels under 16 or over 235.
  python3 analysis/under-black/run_remake.py SCANFOLDER REMAKEFOLDER [how many at a time]"""
import hashlib, os, subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__)); scans, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
rows = [l.rstrip("\n").split("\t") for l in open(here + "/videos.tsv", encoding="utf-8")][1:]
def one(r):
    k = hashlib.sha1(r[3].encode()).hexdigest()[:16]; o = f"{out}/{k}.npz"; v = f"{out}/{k}.webm"
    if os.path.exists(o) or os.path.exists(v) or os.path.exists(v + ".mp4") or not os.path.exists(f"{scans}/{k}.npz"): return
    z = np.load(f"{scans}/{k}.npz")
    if z["lo_count"].sum() + z["hi_count"].sum() == 0: return
    e = dict(os.environ, OMP_NUM_THREADS="1"); a = subprocess.run([sys.executable, "-B", here + "/remake.py", r[3], v], capture_output=True, text=True, env=e)
    b = subprocess.run([sys.executable, "-B", here + "/under.py", "scan", o, v], capture_output=True, text=True, env=e) if a.returncode == 0 else a
    print(a.stdout.strip() if b.returncode == 0 else "FAILED " + r[1] + b.stderr[-200:], flush=True)
    if os.path.exists(v): os.remove(v)
SOME = ("BROAD 0-", "BROAD 4-", "BROTHER 0-", "BROTHER 9-", "BROTHER 20-", "CLEAN 0-", "CLEAN 5-"); SKIP = ("OR_110001", "OR_10001", "N_ BRILL")  # to save time: the longer OR videos show OR_101's picture
keep = [r for r in rows if ("single" in r[0] and not r[1].lstrip("♐").startswith(SKIP)) or r[1].lstrip("♐").startswith(SOME) or r[1].startswith("RATE")]
keep.sort(key=lambda r: os.path.getsize(r[3]))
if len(sys.argv) > 4: keep.reverse()  # a second run from the other end
keep = [r for r in keep if "CULLET" not in r[1]]  # 0.00001% under black
with ThreadPoolExecutor(int(sys.argv[3]) if len(sys.argv) > 3 else 2) as p: list(p.map(one, keep))
print("done")
