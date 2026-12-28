"""word7.py : the two words against all words of their length (list: analysis/ramps/data/english-words.txt, and each with an s added: "hours" is missing from it)"""
from plant7 import *
W = sorted({w.strip().lower() for w in open(os.path.join(H_, "..", "ramps", "data", "english-words.txt"), errors="ignore") if w.strip().isalpha() and w.strip().isascii()}); W = sorted(set(W) | {w + 's' for w in W}); q2 = np.load(TMP + "clean2-block.npy")[:10]; q = np.load(TMP + "clean0-block.npy"); i0 = [i for i in range(143) if PAT0[i:i+5] == "xxxxx" and i > 80 and PAT0[i-1] == "|"]; five = np.mean([q[i:i+5] for i in i0], 0); print("places", i0, "average", np.round(five, 2))
for nm, v in (("CLEAN 2", q2), ("CLEAN 0, mean of five", five)):
    ws = [w for w in W if len(w) == len(v)]; M = np.array([[ord(c) for c in w] for w in ws])
    for d, u in (("forwards", v), ("backwards", v[::-1])): m = np.abs(M - u).mean(1); o = np.argsort(m)[:4]; print(nm, d, len(ws), "words:", [(ws[k], round(float(m[k]), 2)) for k in o])
