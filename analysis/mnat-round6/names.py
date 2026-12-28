"""names.py : the public names (texts and keys of 1,387 public indexes), by length; paths, numbers and long texts left out"""
import sys, re, pickle, collections, numpy as np
sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/mnat-round5")
from index import entries
def load(f):
    q = pickle.load(open(f, "rb")); N = collections.defaultdict(set)
    for i, p in enumerate(q):
        for x in entries(p[1]):
            for t in x[4:6]:
                if 2 < len(t) < 61 and max(t) < 127 and min(t) > 31 and not re.search(rb"[/\\:@]", t) and not re.fullmatch(rb"[\d., -]+", t): N[bytes(t)].add(i)
    N[b"FindInBlueprintManager"] |= set(range(len(q))); L = collections.defaultdict(list)
    for t in N: L[len(t)].append(t)
    return q, N, {n: (v, np.frombuffer(b"".join(v), "u1").reshape(len(v), n).astype("f4")) for n, v in L.items()}
def name(y, D, lim, ratio=1.6, shift=2.):
    """nearest public name: text, error, next error; None if it fails"""
    if len(y) not in D: return None
    v, C = D[len(y)]; d = y - C; b = np.clip(d.mean(1), -shift, shift); e = np.sqrt(((d - b[:, None]) ** 2).mean(1)); k = int(e.argmin()); far = (C != C[k]).sum(1) >= 2; nx = float(e[far].min()) if far.any() else 99.
    return (v[k], float(e[k]), nx) if e[k] < lim and nx > ratio * e[k] else None
