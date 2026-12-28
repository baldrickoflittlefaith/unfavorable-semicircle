"""run.py OUT.jsonl LIST.tsv|FILE ...: stage 1 and 2 over whole soundtracks, one json line each. BACK=1: played backwards. Uses the graphics card (under 2 GB)."""
import sys, os, json, time, pathlib, torch; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from lib import *
torch.cuda.set_per_process_memory_fraction(.08); torch.backends.cuda.cufft_plan_cache.max_size = 40; B = bool(os.environ.get("BACK")); out = sys.argv[1]; F = []
for a in sys.argv[2:]: F += [l.rstrip("\n").split("\t")[4] for l in sorted(open(a), key=lambda l: float(l.split("\t")[1]))] if a.endswith(".tsv") else [a]
done = {json.loads(l)["f"] for l in open(out)} if os.path.exists(out) else set(); o = open(out, "a")
for i, f in enumerate(F):
    if f in done: continue
    t0 = time.time(); R = []; nw = 0; sec = 0
    it = blocks(f, B); q = next(it, None)
    while q is not None: s, x = q; q = next(it, None); a, b = search(x, s, last=q is None); R += a; nw += b; sec = (s+x.shape[1])/SR
    o.write(json.dumps(dict(f=f, sec=round(sec, 2), windows=nw, back=B, stage1=len(R), R=R))+"\n"); o.flush(); print(i, len(F), f.split("/")[-1][:40], "%.0f s sound, %d windows, %d, %.1f s" % (sec, nw, len(R), time.time()-t0), flush=True)
