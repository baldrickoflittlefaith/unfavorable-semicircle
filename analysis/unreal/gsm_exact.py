"""The three clips played as GSM phone sound against whole files. usage: gsm_exact.py OUT.txt DIR...
A GSM player accepts a 33-byte block only if it starts with half-byte D, so each clip gives the list of blocks that do (../season15/files/gsm_frames.json).
Every file is cut into 33-byte blocks at every start from -66 to 132 bytes; score = correlation of its list with the clip's (1 = same). 6c5ca3fd has only 2 such blocks, so for it: files of the right length (34,254, give or take 66) are listed.
Check: a file's own list with 3% of blocks flipped."""
import sys, os, glob, json, numpy as np
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = json.load(open(A + "/season15/files/gsm_frames.json")); R = {k: [] for k in ("f47ccf3f", "5e1085c4")}; nt = nf = 0; L = []
def best(q, v):
    m = min(len(q), len(v)); q, v = q[:m].astype(float), v[:m].astype(float); return np.corrcoef(q, v)[0, 1] if m >= 500 and q.std() > 0 and v.std() > 0 and q.sum() >= 8 else 0
V = {}
for k in R: V[k] = np.zeros(G[k]["frames"], bool); V[k][[a for a in G[k]["accepted_frames"] if a >= 0]] = 1
F = sorted(f for d in sys.argv[2:] for f in glob.glob(d + "/*"))
for f in F:
    b = np.fromfile(f, "u1"); nf += 1; D = (b >> 4) == 13
    if abs(len(b) - 34254) <= 66: L.append((f.split("/")[-1], len(b)))
    if len(b) < 20000: continue
    for k in R:
        s = max((best(D[o % 33 if o < 0 else o::33], V[k][-(o // 33) if o < 0 else 0:]), o) for o in range(-66, 133)); R[k].append((float(s[0]), s[1], len(b), "/".join(f.split("/")[-2:]))); nt += 199
O = open(sys.argv[1], "w"); say = lambda *a: (print(*a), print(*a, file=O)); say(nf, "files,", nt, "comparisons")
for k in R: R[k].sort(reverse=True); say(k, *["\n   %.3f start %d, %d bytes, %s" % r for r in R[k][:4]])
say("files the length of 6c5ca3fd:", L); rng = np.random.default_rng(0); c = []
for f in [F[i] for i in rng.permutation(len(F))[:200]]:
    b = np.fromfile(f, "u1")
    if len(b) < 150000: continue
    q = ((b >> 4) == 13)[7::33][:4483]
    if not .03 < q.mean() < .15: continue      # like the clips: 1 block in 7 to 33
    c.append(best(q, q ^ (rng.random(len(q)) < .03)))
say("check, %d true matches with 3%% of blocks wrong: lowest %.3f, median %.3f" % (len(c), min(c), np.median(c)))
