"""Step 1: reduces all videos and clips to colours and dots, one work file for each series.  nice PYTHON -B analysis/lost-frames/harvest.py GROUP
GROUP: brill (saved BRILL videos, frame 30, also their full patterns), clips (Twitter series and BRILL 50000 to 50099), long (all long videos). About three quarters of an hour in all."""
from lib import *
def save(name, where, parts, **more):
    c, p, l = [np.concatenate(x) for x in zip(*parts)]; np.savez(WORK + name + ".npz", where=np.array(where), c=c, p=p, l=l, **more); print(name, len(c), "pictures, dots each", round(float((l != 0).sum(1).mean()), 1), flush=True)
def clips(name, F, ss, keep=False):
    w, parts, raw = [], [], []
    for n in sorted(F):
        v = None
        for x in pieces(F[n], ss=ss, n=1): v = x
        if v is None: continue
        w.append(n); parts.append(reduce(v)); raw.append(v[:, 0])
    save(name, w, parts, **({"y": np.concatenate(raw)} if keep else {}))
def long(name, f):
    size = [int(x) for x in subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0:s=,", f], stdin=subprocess.DEVNULL, capture_output=True, text=True).stdout.strip().strip(",").split(",")[:2]]
    if size != [50, 50] and "DEPTH" not in f: print(name, "left out, size", size, flush=True); return
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], stdin=subprocess.DEVNULL, capture_output=True, text=True).stdout.split()[0])
    w, parts = [], []
    if "DEPTH" in f: jobs = [(None, None, "crop=50:50:38:38,select='not(mod(n\\,5))'")]
    elif "N_ BRILL" in f: jobs = [(None, None, "select='eq(mod(n\\,125)\\,62)'")]
    elif "HARVEST" in f: jobs = [(None, 130000, None)]
    elif dur <= 1700: jobs = [(None, None, None)]
    else: jobs = [(round(dur * i / 5, 2), 6000, None) for i in range(5)]
    for j, (ss, n, vf) in enumerate(jobs):
        k = 0
        for v in pieces(f, ss, n, vf=vf): parts.append(reduce(v)); w += list(range(j * 10000000 + k, j * 10000000 + k + len(v))); k += len(v)
    if parts: save(name, w, parts)
g = sys.argv[1]
if g == "brill": clips("brill", brill(), 1, True)
if g == "clips":
    F = {}
    for f in glob.glob(Y2 + "*BRILL 5*"): F[int(re.search(r"BRILL (\d+)", f)[1])] = f
    clips("brill50000", F, 2, True)
    for s in "CAB MUL LEE EL RIA NIL".split():
        F = {}
        for f in glob.glob(glob.escape(TW + f"Twitter/{s} series/") + "*.mp4"): F[int(re.search(r"(\d+)", os.path.basename(f))[1])] = f
        clips(s, F, 1.4)
if g == "long":
    L = [f for f in glob.glob("one-offs/*/*") + glob.glob("brine/*") + glob.glob("archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/*") + glob.glob(Y2 + "*") + glob.glob("one-offs/twitter/depth-joined/*") + [glob.glob(glob.escape(TW) + "Twitter/*574016*")[0], glob.glob(glob.escape(TW) + "Twitter/*REVI*")[0]] + glob.glob(glob.escape(TW) + "Twitter/FMI series/*.mp4") if os.path.isfile(f) and "BRILL 50" not in f and f.endswith(("webm", "mp4", "mkv"))]
    first = lambda f: 0 if re.search("49999|N_ B|BRINE|HARVEST|DEPTH", f) else 1
    for f in sorted(L, key=lambda f: (first(f), f)):
        b = os.path.basename(f); s = re.sub(r"(?<=.)-[\w-]{9,11}\.\w+$|\.\w+$", "", b).replace("♐", "").replace(" ", "_") + ("_mp4" if f.endswith("mp4") else "")
        if "D9X9" in b: s = "BRILL_49999_long"
        if not os.path.exists(WORK + s + ".npz"): long(s, f)
