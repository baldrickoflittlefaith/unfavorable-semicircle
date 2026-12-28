"""entries.py POINTS.tsv NAMES.txt : reads HOLDOUT's points as the "Find in Blueprints" list of an Unreal Editor 4 package. Entry = number (4 bytes), flags (4), kind (1), then two empty strings or two keys, then length (4) and text; every byte raised by one and followed by 0.
NAMES.txt: names from such lists in public packages, one a line, made outside this folder. Prints numbers, lengths and the best public name only; a text without a public name is printed as its length."""
import sys, numpy as np
P = np.array([float(l.split("\t")[1]) for l in open(sys.argv[1]) if l[0].isdigit()]); C = sorted({l.rstrip("\n") for l in open(sys.argv[2], encoding="utf-8")}); SG = 9.5; g0 = np.random.default_rng(0)
F = ["Name", "ClassName", "NodeGuid", "SchemaName", "Glyph", "GlyphColor", "Comment", "Properties", "Tooltip", "PinCategory", "SubCategory", "ObjectClass", "IsArray", "IsReference", "IsSCSComponent", "DefaultValue", "Pins", "Nodes", "Functions", "Macros", "Uber", "Description", "Components", "EventGraph", "Native Name", "ConstructionScript"]
I4 = lambda n: [n & 255, n >> 8 & 255, 0, 0]; T = lambda w: I4(len(w)+1)+[ord(c) for c in w]+[0]; KEY = {w: np.array(I4(8)+[0]+T("FindInBlueprintManager")+T(w.replace("Native Name", "NativeName"))+T(w)) for w in F}
lp = lambda y, m, s=SG: -.5*np.minimum(((y-m)/s)**2, 16)-np.log(s)
def parse(y):
    n = len(y)//2; lo, hi = y[:2*n:2]-1, y[1:2*n:2]; ok = np.isfinite(lo) & np.isfinite(hi); lo = np.where(ok, lo, 0); hi = np.where(ok, hi, 0); z = lambda a: np.where(ok, a, 0)
    H = z(lp(hi, 0)); J = z(lp(lo, 40, 48)+lp(hi, 10, 25)-1); U = z(lp(lo, 88, 24))+H; X = np.where(ok[:, None], np.array([lp(lo, v) for v in range(256)]).T, 0)+H[:, None]; N = z(lp(lo, 70, 70))+H; K1 = X[:, :12].max(1); cU = np.r_[0, np.cumsum(U)]; best = np.full(n+1, -1e18); best[0] = 0; back = [None]*(n+1)
    for i in range(n):
        s0 = best[i]
        def upd(e, s, w):
            if e <= n and s > best[e]: best[e] = s; back[e] = (i, w)
        upd(i+1, s0+J[i], None)
        if i+22 > n: continue
        k = s0+N[i]+K1[i+1]+X[i+2, 0]+X[i+3, 0]
        for w, t in KEY.items():
            if i+4+len(t) <= n: upd(i+4+len(t), k+X[np.arange(i+4, i+4+len(t)), t].sum()-3, w)
        upd(i+9, k+X[i+4:i+8, 0].sum()+X[i+8, 255]-3, ""); h = k+X[i+4:i+17, 0].sum()+X[i+18:i+21, 0].sum()
        upd(i+21, k+X[i+4:i+21, 0].sum()-3, "")
        for ln in range(2, min(130, n-i-20)): upd(i+21+ln, h+X[i+17, ln]+cU[i+20+ln]-cU[i+21]+X[i+20+ln, 0]-4, ln)
    e = n; path = []
    while e > 0: i, w = back[e]; path.append((i, w)); e = i
    return path[::-1], lo, best[n]-J.sum()
def names(y):
    W = [w for w in C if len(w) == len(y)]
    if len(W) < 2: return "no public name of this length"
    X = np.array([[min(ord(c), 255) for c in w] for w in W], float); X = np.where(X > 127, X-256, X); f = lambda X: -.5*np.minimum(((y-X)/SG)**2, 16).sum(1); s = f(X); o = np.argsort(-s); l = f(np.array([g0.permutation(x) for x in X])).max(); m = s[o[0]]-s[o[1]]; return "%s; better than the next by %.1f, than all with letters in another order by %.1f; %d names  %s" % (W[o[0]] if m >= 6 and s[o[0]]-l >= 6 else "(open)", m, s[o[0]]-l, len(W), "COUNTS" if m >= 6 and s[o[0]]-l >= 6 else "")
if __name__ == "__main__":
    for a, b in ((3452, 5336), (8842, 9480)):
        y = P[a:b]; m = len(y)//40*40; c = max(parse(y[::-1])[2], parse(y[::-1][1:])[2]); d = max(parse(np.array([g0.permutation(q) for q in y[:m].reshape(-1, 40)]).ravel())[2] for _ in range(3)); path, lo, s = parse(y); q = np.isfinite(y).sum()
        print("points %d to %d: gain over no list %.2f a point; backwards %.2f; in another order %.2f" % (a, b, s/q, c/q, d/q))
        for i, w in path:
            if w is not None: print("  %5d number %3.0f  %s" % (a+2*i, lo[i] % 256, "field "+w if isinstance(w, str) and w else "empty" if w == "" else "text of %d signs: %s" % (w-1, names(lo[i+21:i+20+w]))))
