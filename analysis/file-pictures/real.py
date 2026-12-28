"""real.py WORK OUT.pkl hull|broad|brill|brine|belt|genuine ARGS : the values of the sounds go through the detector; the candidate places with their numbers are kept (no judgement here).
 hull FILE.webm | broad FILE.webm | broadhigh FILE.webm (without the part below 520 Hz) | brill FILE.webm | brine FOLDER_OF_BYTES | belt FOLDER_OF_MP4 | genuine PLAYED.pkl NAME=FILE ... (clean bytes that were played)"""
import sys, os, csv, glob, pickle, collections, numpy as np
from detect import *; from losses import decode, hear, above
W, OUT, what = sys.argv[1:4]; G = sys.argv[4:]; out = []; A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def do(tag, v, rate, t0=0.):
    at, X = scan(v); out.append((tag, rate, t0, len(v), at, X)); np.save("%s/v-%s.npy" % (W, tag.replace(" ", "_").replace("/", "_")), v.astype("f4")); print(tag, len(v), "values,", len(at), "candidate places", flush=True)
if what == "hull": x = decode(G[0]); [do("HULL "+"LR"[c], hear(x[:, c], 1829.725), 1829.725) for c in (0, 1)]
if what == "broad": do("BROAD", hear(decode(G[0])[:, 0], 4419.1909), 4419.1909)
if what == "broadhigh": do("BROADHIGH", above(hear(decode(G[0])[:, 0], 4419.1909), 4419.1909), 4419.1909)
if what == "brill": x = decode(G[0]); [do("BRILL49999 %s %d" % ("LR"[c], r), hear(x[:, c], r), r) for c in (0, 1) for r in (2400., 5000.)]
if what == "brine": [do("BRINE %d" % k, np.load("%s/%d.npy" % (G[0], k)).ravel(), 5000.) for k in range(16)]
if what == "belt":
    rows = [r for r in csv.DictReader(open(A+"/sn-clock/verdict-BE.tsv"), delimiter="\t") if r["clock"] == "1"]; by = collections.defaultdict(list); short = 0
    for r in rows: by[r["track"]].append(r)
    for t, rs in by.items():
        x = decode(glob.glob(glob.escape(G[0])+"/*BELT %s.mp4" % t[2:])[0])
        for r in rs:
            a, l, R = float(r["start"]), float(r["length"]), float(r["rate"]); s = "LR".index(r["side"]) if r["side"] in "LR" else 0
            if l*R < 1100: short += 1; continue
            do("BELT %s%s %.2f" % (t[2:], r["side"], a), hear(x[int(a*44100):int((a+l)*44100), s], R), R, a)
    print("sounds with a rate:", len(rows), "too short for a window:", short)
if what == "genuine":
    pl = pickle.load(open(G[0], "rb")); path = dict(q.split("=", 1) for q in G[1:])
    for (v, f), s in pl.items():
        p = path.get(f) or next((q for q in (path["SL"]+"/all/"+f, path["SL"]+"/"+f) if os.path.isfile(q)), None)
        if not p: continue
        b = np.fromfile(p, "u1"); s = np.unpackbits(s)[:len(b)]; e = np.flatnonzero(np.diff(np.r_[0, s, 0]))
        for a, z in zip(e[::2], e[1::2]):
            if z-a >= 4096: do("%s|%s|%d" % (v, f, a), b[a:z].astype("f4"), 1., int(a))
pickle.dump(out, open(OUT, "wb"))
