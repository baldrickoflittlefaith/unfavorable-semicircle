"""Scans every video of videos.tsv, two at a time. python3 analysis/under-black/run_scan.py SCRATCHFOLDER [how many at a time]"""
import csv, hashlib, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__)); out = sys.argv[1]; os.makedirs(out, exist_ok=True)
def one(r):
    o = os.path.join(out, hashlib.sha1(r[3].encode()).hexdigest()[:16] + ".npz")
    if not os.path.exists(o):
        q = subprocess.run([sys.executable, "-B", here + "/under.py", "scan", o, r[3]] + ([r[2]] if r[2] else []), capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS="1"))
        if q.returncode: print("FAILED", r[1], q.stderr.strip()[-200:], flush=True)
rows = [l.rstrip("\n").split("\t") for l in open(here + "/videos.tsv", encoding="utf-8")][1:]
late = ("MOTH", "LOCUS", "DUAL", "SLIM"); rows.sort(key=lambda r: (r[0].endswith(late), not r[0].startswith(("first", "second channel, s")), not r[0].endswith(("BROAD", "BROTHER", "CLEAN"))))
if len(sys.argv) > 3: rows.reverse()  # a second run from the other end
with ThreadPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 2) as p: list(p.map(one, rows))
print("done")
