"""Best base for each kind of order in F7 (added after f7.txt; description only).  PYTHON -B kinds.py > kinds.txt"""
from f7 import *
N32 = [n for n in B if n[:2] != "C4"]; X = r3(29055, 160); M = X.mean((0, 2)).reshape(5, 32, 3); s = noise(X); b = {}
for e, n, k, i, v in f7(M, N32): b.setdefault(k, (round(float(np.sqrt(e / 160) / s), 2), n))
print("best miss, x noise, for each kind of order:", b)
