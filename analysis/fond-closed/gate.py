"""Step 2 of CHECKS.txt: does the count rule hold among placed neighbors? Run: python3 gate.py WORK NAME ...  ('.' = FOND as published)"""
from lists import *
from collections import defaultdict
def sides():
    """for every pair of neighboring boxes the (up to four) edges round the wall between them"""
    a = np.sort(np.stack([BOX, np.roll(BOX, -1, 1)], 2).reshape(-1, 2), 1); key = a[:, 0] * n**3 + a[:, 1]; o = np.argsort(key, kind="stable"); u, s, c = np.unique(key[o], return_index=True, return_counts=True); return key.reshape(-1, 4), u, s, c, np.repeat(np.arange(NK), 4)[o]
KEY, U, ST, CT, ED = sides()
def allowed(face, rank):
    on = np.zeros(NK, bool); on[rank] = True; o = np.argsort(rank); r, f = rank[o], face[o]; assert (np.diff(f) > 0).all()
    p = np.searchsorted(r, np.arange(NK)); lo = np.where(p > 0, f[np.maximum(p - 1, 0)], -1); hi = np.where(p < len(f), f[np.minimum(p, len(f) - 1)], 7600); free = (hi - lo > 1) & ~on
    k = np.searchsorted(U, KEY[rank].ravel()); k, c = np.unique(k, return_counts=True); k = k[c == 1]; good = [free[ED[ST[x]:ST[x] + CT[x]]].any() for x in k]
    near = np.unique(np.concatenate([ED[ST[x]:ST[x] + CT[x]] for x in k])); near = near[~on[near]]; return len(k), np.mean(good), free[near].mean()
if __name__ == "__main__":
    W = pathlib.Path(sys.argv[1])
    print("open sides; share of them that the count allows to be closed; share of the single free edges beside them with a free number")
    for name in sys.argv[2:]:
        z = np.load(W / name / "fond-fill.npz"); print("  %-14s squares %d, open sides %5d, allowed %.4f, single edges %.4f" % ("FOND" if name == "." else name, len(z["face"]), *allowed(z["face"], z["rank"])), flush=True)
