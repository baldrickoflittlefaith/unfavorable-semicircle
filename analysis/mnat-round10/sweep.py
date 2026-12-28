"""sweep.py WORK LIST PART PARTS : every video of LIST (one path a line). Writes WORK/sweep-PART.tsv: video, frames, limit in force, spread within a frame, passes over C and the frames to look at. Run from the project folder."""
import os; os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, subprocess, pathlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from judge import *
C = 2.5; TOP = 40; D = pathlib.Path(sys.argv[1]); part, parts = int(sys.argv[3]), int(sys.argv[4]); L = [l.rstrip("\n") for l in open(sys.argv[2])][part::parts]; out = open(D/("sweep-%d.tsv" % part), "a"); done = {l.split("\t")[0] for l in open(D/("sweep-%d.tsv" % part))}
for f in L:
    if f in done: continue
    o = D/("s%d.st" % part); e = subprocess.run([str(D/"frames"), f, str(o)], capture_output=True, text=True, stdin=subprocess.DEVNULL); r = np.fromfile(o, DT)
    if len(r) < 3: print("too short or unread:", f, e.returncode, e.stderr.strip(), flush=True); continue
    W, H, n, odd = map(int, e.stderr.split()[-4:]); m, w = units(r); b = np.arange(len(m))//300; best = np.zeros(b[-1]+1, "f4"); np.maximum.at(best, b, m); q = np.sort(best)[::-1]; lim = max(C, q[TOP] if len(q) > TOP else 0); i = np.flatnonzero((m > lim) & (m == best[b])); i = i[np.r_[True, np.diff(b[i]) > 0]] if len(i) else i; i = i[np.argsort(-m[i])]   # the highest frame of each stretch of 300 frames
    noise = float(np.median(r["s"][::max(1, len(r)//20000), NAME.index("within, light, ceiling 16, window frame")]))*2**max(0, int(np.ceil(np.log2(64*W*H/65535))))/(W*H)
    out.write("%s\t%d\t%d\t%.3f\t%.3f\t%d\t%s\n" % (f, len(r), odd, lim, noise, (m > C).sum(), ";".join("%d,%.3f,%d,%.2f,%d" % (r["n"][k], r["t"][k], r["key"][k], m[k], w[k]) for k in i))); out.flush(); o.unlink()
