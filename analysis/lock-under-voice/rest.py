"""rest.py : the remaining checks. REDLOC at the distance the letters give; loudness across the joins; cut-off tops in the letters; two pauses in the AAC conversion of viewer/mp4."""
from common import *; import json
D = json.load(open(W+"place.json")); P = D["letters"]; Q = [(p, q) for c, p, q in D["pauses"] if q-p > 40000]; L = dec(LOCK, 2, 0, 62); x = dec(READ, 1)
G = dec(glob.glob("one-offs/second-channel/REDLOC*")[0], 2, 0, 60); xb = bp(x, 100, 1600); Gb = bp(G, 100, 1600); lag = []
for c in "LOCK": a, b = P[c]["a"], P[c]["b"]; k = [ncc(xb[a:b], Gb[int(30*SR):int(42*SR), s]) for s in (0, 1)]; s = int(k[1].max() > k[0].max()); lag.append(int(k[s].argmax())+30*SR-a-P[c]["lag"])
print("REDLOC: distance of each letter from LOCK's, s", np.round(np.array(lag)/SR, 4)); d0 = int(np.median(lag))
for s, w, lo, hi in ((0, "left", 250, 900), (1, "right", 20, 320)):
    l = bp(L[:, s], lo, hi)[::16]; o = []
    for gs in (0, 1):
        g = bp(G[:, gs], lo, hi)[::16]; y = np.concatenate([l[p//16:q//16] for p, q in Q]); f = lambda d: abs(cor(y, np.concatenate([g[p//16+d:q//16+d] for p, q in Q])))
        o.append((round(max(f(d0//16+j) for j in range(-6, 7)), 3), round(max(f(int(d)) for d in np.linspace(-20*3000, 20*3000, 2600)), 3)))
    print("  ", w, "pauses against REDLOC (left, right) at that distance, and the best of 2,600 other distances:", o)
J = [CUT[c][0]+P[c]["lag"]/SR for c in "OCK"]
for s, w in ((0, "left"), (1, "right")):
    y = L[:, s]; f = lambda t: db(rms(y[int(t*SR):int((t+.1)*SR)]))-db(rms(y[int((t-.1)*SR):int(t*SR)])); q = [t for p, r in Q for t in np.linspace(p/SR+.12, r/SR-.12, 50)]; n = np.abs([f(t) for t in q]); print("step of loudness at the joins,", w, "dB", [round(float(f(t)), 1) for t in J], "| 95% of 200 places inside the pauses under", round(float(np.percentile(n, 95)), 1))
for c in "LOCK":
    i, j = P[c]["a"]+P[c]["lag"], P[c]["b"]+P[c]["lag"]; print("largest values in", c, "left, right:", np.abs(L[i:j]).max(0).round(2), "| share of samples over 0.95:", (np.abs(L[i:j]) > .95).mean(0).round(3))
print("LOCK's own sound, largest", np.abs(L[36*SR:58*SR]).max(0).round(2), "pauses", np.max([np.abs(L[p:q]).max(0) for p, q in Q], 0).round(2))
A = dec("viewer/mp4/one-offs/lock.mp4", 2, 0, 62)
for p, q in Q[1:]: print("conversion less held copy, pause at", round(p/SR, 2), "left, right, dB:", (db(np.array([rms(A[p:q, s]) for s in (0, 1)]))-db(np.array([rms(L[p:q, s]) for s in (0, 1)]))).round(2))
