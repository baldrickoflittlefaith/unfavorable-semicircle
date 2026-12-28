"""prep.py : soundtracks (ten of ⊕BROTHER, ⊕BROTHER 16, 20 others) at 5,512.5 a second, and the pool of references at 44,100. scipy. WORK = scratch folder."""
import os, sys, random, pickle, subprocess, collections, re, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(os.path.dirname(H)); W = os.environ["WORK"]; AU = os.environ["AU"]; SR = 44100
os.makedirs(W+"/tr", exist_ok=True)
def low(x): return resample_poly(np.asarray(x, np.float64), 1, 8).astype(np.float32)
BR = [0, 1, 12, 13, 15, 18, 19, 32, 45, 48, 16]
for n in BR:
    x = np.load(f"{AU}/BR{n}.npy", mmap_mode="r")
    for c in (0, 1): np.save(f"{W}/tr/BR{n}{'LR'[c]}.npy", low(x[:, c]))
# 20 other soundtracks: one of each series, no Stabilitory Newing, none known or suspected to play files
bad = re.compile("stabil|BROAD|LOCUS|SLIM|GOLDEN|LOCK|BRILL|BRINE|HARVEST|HULL|AZO 0 - |Testmp31|OUS_SLOWED|feb2016|VnKjj|concat-EZ", re.I); L = collections.OrderedDict()
for l in open(f"{P}/analysis/side-difference/list.tsv"):
    q = l.rstrip("\n").split("\t"); f = q[-1]
    if float(q[1]) < 170 or bad.search(f): continue
    b = os.path.basename(f).replace("♐", "").strip(); k = re.match(r"[A-Za-z_]+|\d", b).group(0); k = "number" if k.isdigit() else k; L.setdefault(k, []).append((f, float(q[1])))
random.seed(1); names = sorted(L); random.shuffle(names); out = []; names += names   # a second round if the series run out
for k in names:
    if len(out) == 20: break
    left = [v for v in sorted(L[k]) if v[0] not in out]
    if not left: continue
    f, d = random.choice(left)
    if k == "BRING": print("other BRING left out: as long as a ⊕BELT video and posted the day after the last one, so it could share samples"); continue
    a = max(0, d/2-90)
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(a), "-t", "180", "-i", f"{P}/{f}", "-map", "0:a:0", "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(b[:len(b)//8*8], np.float32).reshape(-1, 2)[:, 0]; y = low(x) if len(x) else np.zeros(1); ok = len(y) > 170*5512 and y.std() > 1e-4
    print("other", k, f, f"from {a:.0f} s", f"rms {y.std():.5f}", "used" if ok else "SILENT OR SHORT, next", flush=True)
    if ok: np.save(f"{W}/tr/OT{len(out):02d}.npy", y); out.append(f)
# the pool
pool = []; seen = {}
def add(k, c, a, d, file, clock, src): pool.append(dict(k=k, c=c, a=a, d=min(d, .5), file=file, clock=clock, src=src))
V = {}
for s in ("BE", "RATE"):
    for l in list(open(f"{P}/analysis/sn-clock/verdict-{s}.tsv"))[1:]:
        q = l.rstrip("\n").split("\t"); V[q[0], q[1], round(float(q[2]), 2)] = (float(q[4]), int(q[11])); d = float(q[3])
        if q[10] == "1" and d >= .2: add(q[0], q[1], float(q[2]), d, int(q[11]), float(q[4]), "clock")
g = {}
for l in open(f"{P}/analysis/sn-samples/sounds-BE.tsv"):
    q = l.rstrip("\n").split("\t")
    if q[4] == "short" or float(q[3]) < .2 or q[0] == "BE6": continue
    if q[4] not in g or float(q[3]) > g[q[4]][3]: g[q[4]] = (q[0], q[1], float(q[2]), float(q[3]))
for k, c, a, d in g.values():
    if (k, c, round(a, 2)) not in V: add(k, c, a, d, 0, 0., "group")
for l in list(open(f"{P}/analysis/sn-clock/survey-RATE.tsv"))[1:]:
    q = l.split("\t")
    if ("RATE", q[1], round(float(q[2]), 2)) not in V: add("RATE", q[1], float(q[2]), .25, 0, 0., "window")
for k, c, t in (("BE12", "L", 317.84), ("BE12", "R", 321.03), ("BE14", "L", 68.381), ("BE15", "L", 184.747), ("BE16", "R", 351.6), ("BE20", "L", 331.659)): add(k, c, t-.02 if k+c != "BE12L" else 317.77, .27, 0, 0., "known32")
for p in pool:
    x = np.load(f"{AU}/{p['k']}.npy", mmap_mode="r")[int((p["a"]+.004)*SR):int((p["a"]+p["d"]-.004)*SR), "LR".index(p["c"])]; p["x"] = np.array(x, np.float32); p["rms"] = float(p["x"].std())
pool = [p for p in pool if p["rms"] > 1e-5 and len(p["x"]) > .19*SR]
pickle.dump(pool, open(f"{W}/pool.pkl", "wb")); print(len(pool), "in the pool,", collections.Counter((p["k"][:2], p["src"], p["file"]) for p in pool), "%.0f s" % sum(len(p["x"])/SR for p in pool))
