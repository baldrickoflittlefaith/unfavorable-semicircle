"""row.py KINDS.npz : is the row of 34 signs a written text? Statistics, a solver that does not know the poem, and the poem laid against the row."""
import sys, re, pathlib, random, collections, difflib, numpy as np
P = pathlib.Path(__file__).resolve().parents[2]; lab = np.load(sys.argv[1])["lab"]; K = len(lab); n = lab.max()+1; rng = np.random.default_rng(1)
# 1, 2 statistics
top = np.bincount(lab).argmax(); print("commonest sign: no. %d, %.1f %%, beside itself %d times" % (top, 100*np.mean(lab == top), np.sum((lab[1:] == top) & (lab[:-1] == top))))
starts = np.flatnonzero(lab == 0); row = lab[starts[1]:starts[2]]; print("sign 0 stands at", starts, "; one turn =", len(row), "signs, distinct", len(set(row)))
def H2(a):
    j = np.zeros((n, n)); np.add.at(j, (a[:-1], a[1:]), 1); q = j/j.sum(); r = q.sum(1); return -np.sum(q[q > 0]*np.log2(q[q > 0]))+np.sum(r[r > 0]*np.log2(r[r > 0]))
s = [H2(rng.permutation(row)) for _ in range(20)]; g = [len(w) for w in "".join(chr(65+v) for v in row).split(chr(65+top)) if w]
print("groups between: %d, mean length %.2f, longest %d; entropy after the sign before %.2f bit, shuffled %.2f to %.2f" % (len(g), np.mean(g), max(g), H2(row), min(s), max(s)))
# 3 solver without the poem
AL = " abcdefghijklmnopqrstuvwxyz.,"; ix = {c: i for i, c in enumerate(AL)}; txt = []; size = 0
for f in sorted([*pathlib.Path("/usr/share/licenses").rglob("*"), *pathlib.Path("/usr/share/doc").rglob("*.html"), *pathlib.Path("/usr/share/doc").rglob("*.txt")]):
    if not f.is_file() or f.stat().st_size > 2e6: continue
    t = re.sub(r"<[^>]*>|&\w+;", " ", f.read_text(errors="ignore")).lower()
    if "seawater" in t or "murkiness" in t: continue
    t = re.sub(r"[^a-z., ]+", " ", t); t = re.sub(r" +", " ", t); txt.append(t); size += len(t)
    if size > 2.5e7: break
a = np.array([ix[c] for c in "".join(txt)]); m = len(AL); q = np.bincount(a[:-3]*m**3+a[1:-2]*m*m+a[2:-1]*m+a[3:], minlength=m**4).astype(float); LM = np.log10(q+.01); LM -= np.log10(q.sum()); print("language texts: %d characters" % size)
words = set(w.strip().lower() for w in open(P/"analysis/ramps/data/english-words.txt")); words = {w for w in words if len(w) > 1} | {"a", "i"}
def solve(r, tries=12, steps=25000):
    """a sign may stand for any character; several signs may stand for one (capitals). The commonest sign is the space."""
    best = (-1e9, None); I = [r[i:len(r)-3+i] for i in range(4)]; pres = np.unique(r)
    fr = np.bincount(a, minlength=m)/len(a); 
    for t in range(tries):
        k = np.zeros(n, int); o = np.argsort(-np.bincount(r, minlength=n)); fo = [c for c in np.argsort(-fr) if c != 0]; k[o[0]] = 0
        for i, g in enumerate(o[1:]): k[g] = fo[i] if i < len(fo) else rng.integers(1, m)
        f = lambda k: LM[k[I[0]]*m**3+k[I[1]]*m*m+k[I[2]]*m+k[I[3]]].sum()-3.*sum(max(0, c-1) for c in np.bincount(k[pres], minlength=m)[1:])
        c = f(k); T = 20.
        for z in range(steps):
            T = 20*(1-z/steps)**2+.3; k2 = k.copy(); g, h = rng.choice(pres, 2, replace=False)
            if top in (g, h): continue
            if rng.random() < .75: k2[g], k2[h] = k[h], k[g]
            else: k2[g] = rng.integers(1, m)
            d = f(k2)
            if d > c or rng.random() < np.exp((d-c)/T): k, c = k2, d
            if c > best[0]: best = (c, k.copy())
    t = "".join(AL[c] for c in best[1][r]); w = [re.sub("[^a-z]", "", v) for v in t.split()]; tot = sum(map(len, w)); return best[0]/len(r), sum(len(v) for v in w if v in words)/max(1, tot), t
sc, sh, t = solve(row); print("SOLVER: score %.3f a sign, %.1f %% of the letters in listed words\n  %s" % (sc, 100*sh, t))
for _ in range(5):
    p = rng.permutation(np.flatnonzero(row != top)); r = row.copy(); r[np.flatnonzero(row != top)] = row[p]; sc, sh, t = solve(r, 6); print("  luck: score %.3f, %.1f %%   %s" % (sc, 100*sh, t[:60]))
