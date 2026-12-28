"""Second check of HULL's own name and its numbers, on the solved bytes only: plain distances, no model of the error. coordinator_check.py BYTES.npy WORDS.tsv"""
import sys, numpy as np
b = np.load(sys.argv[1]).ravel(); i = 4030; W = {}
for l in open(sys.argv[2]):
    w = l.split("\t")[0]
    if w.isalpha() and w.isascii(): W.setdefault(len(w), set()).add(w.capitalize())
W[6].add("Paddle"); rms = lambda at, w: float(np.sqrt(np.mean((b[at:at + len(w)] - np.frombuffer(w.encode(), np.uint8)) ** 2)))
print("bytes", np.round(b[i:i + 18], 1)); print("text ", list(b"LPaddle Speed"))
for at, n, t in ((i + 5, 6, "Paddle"), (i + 12, 5, "Speed")):
    z = sorted((rms(at, w), w) for w in W[n]); print(t, "is number", 1 + [w for _, w in z].index(t), "of", len(z), [(w, round(r, 2)) for r, w in z[:4]])
def at(n, k):                          # digits after an optional sign (45), from byte n
    q = b[n - 40:n + 60]; return q
t = "LPaddle Speed"; r = np.array([rms(k, t) for k in range(len(b) - 13)]); o = np.argsort(r)[:3]; print("best places of the whole text in the file", [(int(k), round(float(r[k]), 2)) for k in o])
A = {}
for name, k in (("4.31 s", 7653), ("7.13 s", 12816), ("7.76 s", 13975), ("10.48 s", 18947)):
    q = b[k - 12:k + 14]; j = [x for x in range(len(q) - 3) if (q[x:x + 4] > 44).all() and (q[x:x + 4] < 60).all()]; s = q[j[0]:j[-1] + 4]; A[name] = s; print(name, np.round(s, 1), "->", "".join(chr(int(round(x))) for x in s))
