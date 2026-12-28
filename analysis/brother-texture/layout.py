"""The corrected layout. 262,160 colours are held and 512 x 512 is 262,144: 16 are counted twice, at the joins between videos (joins.txt), so without a correction the picture leans 16 pixels from top to bottom.
Which joins is not known; one colour is dropped at every second join, which keeps every pixel within about a pixel or two of its place.   python -B -I layout.py OUT.npy > layout.txt"""
import numpy as np
JOIN = list(range(2, 33, 2))
def even(v):
    """v: list of 32 blocks. The last colour of blocks 2, 4, ... 32 is dropped"""
    return np.concatenate([b[:-1] if i + 1 in JOIN else b for i, b in enumerate(v)])
def drift(p, seed):
    """for the controls: 262,144 colours -> one doubled at 16 joins drawn at random, then the same even correction"""
    r = np.random.default_rng(seed); j = set(r.choice(np.arange(1, 33), 16, replace=False)); b = np.array_split(p, 32); return even([np.concatenate([x, x[-1:]]) if i + 1 in j else x for i, x in enumerate(b)])
def exact(v):
    """THE EXACT LAYOUT (surplus.py, lead_check.py): one colour too many at each of the 16 joins 15-16 to 30-31, none elsewhere. The first colour of videos 16 to 31 is dropped"""
    return np.concatenate([b[1:] if i > 15 else b for i, b in enumerate(v)])
def fault(p):
    """for the controls: 262,144 colours -> 32 blocks with BROTHER's lengths and BROTHER's surplus, one colour doubled at the start of blocks 16 to 31"""
    b = [p[8196 * i:8196 * (i + 1)] for i in range(32)]; return [np.concatenate([x[:1], x]) if i > 15 else x for i, x in enumerate(b)]
def remake(p, how, seed):
    """how: exact = BROTHER's fault and the exact correction; even = BROTHER's fault and the correction of the second run; drift = the second run's controls"""
    x = drift(p, seed) if how == "drift" else (exact if how == "exact" else even)(fault(p)); assert len(x) == 262144; return x.reshape(512, 512, 3)
def blocks():
    """BROTHER 0 to 31, repeated frames taken out"""
    import re, sys; from pathlib import Path; P = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(P / "analysis/pictures-study"))
    from pic import load; from unrate import fit, source_index
    F = sorted((f for f in (P / "viewer/composites/series").glob("brother-*.rgb") if f.stem != "brother-2b"), key=lambda f: int(re.search(r"\d+", f.stem)[0])); V = []
    for f in F: x = load([f]); w, ph, _ = fit(x, 23); s = source_index(len(x), 23, ph); s -= s[0]; m = np.bincount(s); V.append(np.stack([np.bincount(s, x[:, c]) / m for c in range(3)], 1))
    return V
if __name__ == "__main__":
    import sys; V = blocks(); c = lambda a, b: float(np.corrcoef(a, b)[0, 1])     # python -B -I layout.py OUT.npy [even|exact]
    x = (exact if sys.argv[2:] == ["exact"] else even)(V); print(*sys.argv[2:], len(x)); I = x.reshape(512, 512, 3).astype(np.float32); np.save(sys.argv[1], I); g = np.log1p(I.sum(2))
    for n, a in (("top-bottom", g), ("left-right", g.T)):
        s = np.array([c(a[-1], np.roll(a[0], k)) for k in range(512)]); print(n, "likeness of the edges, slide -4..4:", [round(float(s[k]), 3) for k in range(-4, 5)], "| lines inside %.3f" % np.median([c(a[i], a[i + 1]) for i in range(511)]), "| slides as good as the best of these: %.3f" % np.mean(s >= max(s[k] for k in range(-4, 5))))
