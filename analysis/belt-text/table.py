"""table.py WORK : step 8. Whole strings against the public names of words.txt and words2.txt. Only names of the lists, numbers and places are printed."""
import sys, os, pickle, warnings, collections, numpy as np
warnings.simplefilter("ignore"); W = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(6)
N = sorted({x for f in ("words.txt", "words2.txt") for l in open(f"{H}/{f}") if l[0] != "#" for x in l.split() if len(x) >= 8}); by = collections.defaultdict(list)
for w in N: by[len(w)].append(w)
ST = []
for n, s in enumerate(pickle.load(open(f"{W}/strands.pkl", "rb"))):
    M = s["M"]; m = np.nanmedian(M, 0); p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); o = m[p::2]; f = np.isfinite(o); b = (np.where(f, o, 0) > .2) & f; e = np.flatnonzero(np.diff(np.r_[False, b, False].astype(int)))
    for a, z in zip(e[::2], e[1::2]):
        if 8 <= z-a <= 45: ST.append((n, len(M), int(a), o[a:z]))
def mis(h, w):
    c = np.array(list(w.encode()), float); q = h-h.mean(); g = np.clip(q@c/(q@q+1e-9), 105, 145); b = np.clip(c.mean()-g*h.mean(), -6, 6); return float(np.sqrt(((g*h+b-c)**2).mean()))
F = []
for n, k, a, h in ST:
    r = sorted((mis(h, w), w) for w in by[len(h)])
    if r and r[0][0] < 7: F.append((n, k, a, len(h), r[0][0], r[0][1], r[1][0] if len(r) > 1 else 99))
sh = []
for _ in range(20):                                                           # control: each string laid against names whose letters are shuffled
    P = {L: ["".join(rng.permutation(list(w))) for w in v] for L, v in by.items()}; sh.append(sum(min((mis(h, w) for w in P.get(len(h), ())), default=99) < 7 for _, _, _, h in ST))
moved = sum(min((mis(np.interp(np.arange(len(h)), np.arange(len(h)), np.roll(h, 1)), w) for w in by.get(len(h), ())), default=99) < 7 for _, _, _, h in ST)
print(len(ST), "strings of 8 to 45 letters; filled whole by a public name under 7 steps:", len(F), "| names with shuffled letters:", np.mean(sh), "in the middle, at most", max(sh), "| strings turned by one letter:", moved)
c = collections.defaultdict(list)
for x in F: c[x[5]].append(x)
for w, v in sorted(c.items(), key=lambda q: -len(q[1])): b = min(v, key=lambda x: x[4]); print(f"  {w:28s} {len(v):3d} places in {len({x[0] for x in v}):2d} strands, at most {max(collections.Counter(x[0] for x in v).values())} in one | best {b[4]:.1f}, next name of equal length {b[6]:.1f}")
print("strands with two names or more, in their order (place, name, letters, places to the next):")
g = collections.defaultdict(list)
for x in F: g[x[0]].append(x)
for n, v in sorted(g.items()):
    v.sort(key=lambda x: x[2])
    if len({x[5] for x in v}) > 1: print("  strand", n, [(x[2], x[5], (v[i+1][2]-x[2]-x[3]) if i+1 < len(v) else None) for i, x in enumerate(v)][:40])
