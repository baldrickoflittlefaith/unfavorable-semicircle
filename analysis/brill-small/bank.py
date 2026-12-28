"""All predictions, made once and kept outside the project (1 GB):  python3 -B analysis/brill-small/bank.py WORKFOLDER"""
import sys, numpy as np; sys.path.insert(0, "analysis/brill-small")
from model import *
W = sys.argv[1]; K, T = [], []
for N in range(200, 2001):
    for m in METHODS:
        k, t = templates(N, m); K += k; T.append(clean(t).astype(np.float32))
np.save(W + "/bank.npy", np.concatenate(T)); np.save(W + "/keys.npy", np.array([(a, b, list(METHODS).index(c), d) for a, b, c, d in K]))
print(len(K), "predictions")
