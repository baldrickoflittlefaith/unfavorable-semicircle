"""Do known sounds, damaged as RAPID is, show strokes like RAPID's?  PY -B analysis/rapid-words/known_strokes.py WORK > analysis/rapid-words/known_strokes.txt"""
import sys, json, collections; sys.path.insert(0, "analysis/rapid-words"); from strokes import *
W = sys.argv[1]; J = json.load(open(W + "/strokes.json")); C = collections.defaultdict(list)
def one(x):
    t = np.sort([p[0] for p in peaks(curve(low(x), J["shape"]), over=J["bound"])]); return (len(t), np.nan, 0) if len(t) < 5 else (len(t), float(np.median(pairs(x, t, 80, 300))), float(np.quantile(np.concatenate([pairs(x, t, 80, 300, s) for s in (.2, .4)]), .95)))
r = one(rapid(W)); print(f"RAPID: {r[0]} strokes, pairs {r[1]:.3f}, shifted 95% below {r[2]:.3f}\nname\tkind\tspeed\tstrokes\tpairs\tshifted")
for l in open(W + "/list.tsv"):
    n, k, h, sp = l.rstrip("\n").split("\t")[:4]; o = one(np.load(f"{W}/d/{n}.npy").astype(float)); C[k].append(o); print(n, k, sp, o[0], f"{o[1]:.3f}", f"{o[2]:.3f}", sep="\t", flush=True)
print("\nkind: pieces; strokes 10, 50, 90%; likeness of pairs 50, 90%, highest; as many strokes as RAPID; as alike; both")
for k, v in C.items(): a = np.array(v); p = np.nan_to_num(a[:, 1]); print(f"{k}: {len(a)}; {np.quantile(a[:, 0], (.1, .5, .9)).round().astype(int).tolist()}; {np.quantile(p, .5):.2f}, {np.quantile(p, .9):.2f}, {p.max():.2f}; {(a[:, 0] >= r[0]).sum()}; {(p >= r[1]).sum()}; {((a[:, 0] >= r[0]) & (p >= r[1])).sum()}")
