"""texts.py PIECE.npz HEADS URLS LIMIT : the texts of the best public passage of each window, in order of time. Only texts that stand in files of five projects or more are printed, never a path. Run: python3 texts.py c_A.npz HEADS URLS .97"""
import sys, os, re, numpy as np, collections
d = np.load(sys.argv[1]); H = sys.argv[2]; own = {l.split()[0]: "/".join(l.split()[1].split("/")[3:5]) for l in open(sys.argv[3])}; P = re.compile(rb"(?=[\x02-\xff]\0\0\0([ -~\n\r\t]{2,300})\0)"); C = {}; pro = collections.defaultdict(set)
for f in d["names"]:
    C[str(f)] = b = open(H+"/"+str(f), "rb").read()
    for m in P.finditer(b): pro[m.group(1)].add(own.get(str(f)))
last = None; n = 128
for w, s in enumerate(d["start"]):
    if d["best"][w, 0] < float(sys.argv[4]): continue
    b = C[str(d["names"][d["which"][w, 0]])]; p = int(d["pos"][w, 0]); o = []
    for m in P.finditer(b[max(0, p-300):p+n+300]):
        a = max(0, p-300)+m.start(1); t = m.group(1)
        if a >= p-2 and a+min(len(t), 60) <= p+n and len(pro[t]) >= 5 and not re.search(rb"[/\\]\w+[/\\.]", t): o.append(t.decode().replace("\n", "|"))
    o = " / ".join(o)
    if o and o != last: print("%.3f  %.3f  %s" % (.8+(s+float(d["q"]))/1829.725, d["best"][w, 0], o[:170])); last = o
