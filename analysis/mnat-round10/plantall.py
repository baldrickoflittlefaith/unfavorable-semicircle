"""plantall.py WORK LIST PART PARTS : plants.py for one or more videos of every group, each at the limit in force for it in the sweep. Test cases made by this project. Writes WORK/plantall-PART.tsv. LIST: name, tab, "picture" or "flat", tab, path."""
import os; os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, pathlib, glob; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from plants import *
D = pathlib.Path(sys.argv[1]); part, parts = int(sys.argv[3]), int(sys.argv[4]); LIM = {}
for p in glob.glob(str(D/"sweep-*.tsv")):
    for l in open(p): v = l.split("\t"); LIM[v[0]] = float(v[3])
o = D/("plantall-%d.tsv" % part); done = {l.split("\t")[0] for l in open(o)} if o.exists() else set(); out = open(o, "a")
for l in open(sys.argv[2]).read().split("\n")[part::parts]:
    if not l: continue
    name, kind, f = l.split("\t")
    if name in done: continue
    try: lim = LIM.get(f, 2.5); h, near, N = run(D, f, lim, pic=kind == "picture")
    except Exception as e: print(name, "FAILED", repr(e)[:200], flush=True); continue
    if not near: print(name, "too short", flush=True); continue
    out.write("%s\t%s\t%d\t%.3f\t%s\t%.2f\t%.5f\t%s\n" % (name, kind, N, lim, "\t".join(str(least(h, lim, s)) for s in range(3)), np.mean([a[0] for a in near]), np.mean([a[2] for a in near]), table(h, lim))); out.flush()
