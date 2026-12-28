"""index.py OPENING.npy HULL.npy : the opening read as the search index of a Blueprint: marks, false, true and running numbers. A new word gets the next number; an old word keeps its own.
Control: the same reading of the same letters in 20 other orders. Then the text is played again and laid on the sound. Run: PYTHON -B index.py OPENING.npy HULL.npy"""
from common import *
q = np.load(sys.argv[1]); t0 = q[0]; v = q[1:]; x = np.load(sys.argv[2]); SD = 1.5; rng = np.random.default_rng(1)
def costs(v): return {c: np.minimum(((v-ord(c))/SD)**2/2, 40) for c in '0123456789{}[]":,falsetru'}
NEXT = {"{": ('"', "}"), "}": ("}", "]", ",", "$"), "[": ("{", "]"), "]": ("}", ",", "]"), ":": ('"', "[", "false", "true"), ",": ('"', "{"), "S": (":", ",", "}"), "false": (",", "}"), "true": (",", "}")}
def read(v, first, width=400, end=None):
    """beam over places; state: (last mark, counter, key or value, open brackets)"""
    C = costs(v); L = len(v); B = {first: {("{", c, "", 0): (0., "{") for c in range(100, 2000)}} if first is not None else {}
    out = None
    for p in range(first, L+1):
        S = B.pop(p, None)
        if not S: continue
        it = sorted(S.items(), key=lambda k: k[1][0]); it = it[:max(width, 2000 if p == first else 0)]
        for (m, c, kv, _), (w, s) in it:
            if m == "$": out = min(out or (1e9, ""), (w, s, p)); continue
            for y in NEXT[m]:
                if y == '"':
                    for N, pen in [(c+1, .5)]+([(None, 4.)]):
                        if N is None:
                            for d in (2, 3, 4):
                                if p+d+2 > L: continue
                                # old number: the cheapest digits, any value up to the counter
                                g = "".join(min("0123456789", key=lambda a: C[a][p+1+j]) for j in range(d))
                                for alt in {g, *(g[:-1]+a for a in "0123456789")}:
                                    if alt[0] == "0" or int(alt) > c: continue
                                    e = C['"'][p]+C['"'][p+d+1]+sum(C[a][p+1+j] for j, a in enumerate(alt))+pen; k = ("S", c, "", 0); n = p+d+2; o = B.setdefault(n, {})
                                    if k not in o or o[k][0] > w+e: o[k] = (w+e, s+'"'+alt+'"')
                        else:
                            a = str(N); d = len(a)
                            if p+d+2 > L: continue
                            e = C['"'][p]+C['"'][p+d+1]+sum(C[b][p+1+j] for j, b in enumerate(a))+pen; k = ("S", N, "", 0); n = p+d+2; o = B.setdefault(n, {})
                            if k not in o or o[k][0] > w+e: o[k] = (w+e, s+'"'+a+'"')
                elif y == "$":
                    out = min(out or (1e9, "", 0), (w+ (L-p)*8., s, p))
                else:
                    if p+len(y) > L: continue
                    e = sum(C[b][p+j] for j, b in enumerate(y)); k = (y, c, "", 0); n = p+len(y); o = B.setdefault(n, {})
                    if k not in o or o[k][0] > w+e: o[k] = (w+e, s+y)
    return out
# height, floor and a small spill from the neighbours, from the marks alone (numbers stand as their mean in the first round); found by repeating six times
K = 3; import re; cl = '8{}[]":,falsetru'; raw = v*1.057-3.2; n = len(v)
def cls(a): return min(cl, key=lambda c: abs(a-(51 if c == '8' else ord(c)))-(4 if c == '8' and 42.5 < a < 56.5 else 0))
fix = lambda s, b=':': re.sub('(?<=['+b+r'])[fe][a\]e][la][lrsut][efltur](?=[,}])', 'false', s); s = fix("".join(cls(a) for a in raw), "8"); X = np.array([[v[i+d] if 0 <= i+d < n else 0 for d in range(-K, K+1)]+[1] for i in range(n)]); est = None
for it in range(6):
    y = np.array([(np.nan if it == 0 else np.clip(np.round(est[i]), 48, 57)) if c == '8' else ord(c) for i, c in enumerate(s)], float); ok = ~np.isnan(y); ok[:12] = False; ok[620:] = False; I = 2*np.eye(2*K+2); w = np.linalg.lstsq(np.r_[X[ok], I], np.r_[y[ok], I[K]], rcond=None)[0]; est = X@w; s = fix("".join(cls(a) for a in est))
v = est; i0 = [i for i in range(4, 60) if abs(v[i]-123) < 5 and abs(v[i-1]-44) < 5 and abs(v[i-2]-125) < 5][0]
w, s, p = read(v, i0+1); print("read from letter %d to %d, cost %.0f (%.2f a letter)" % (i0, p, w, w/len(s))); print(s)
r = np.array([ord(c) for c in s]); u = v[i0:i0+len(r)]; print("letters off by: median %.2f, 95%% under %.2f" % (np.median(abs(u-r)), np.quantile(abs(u-r), .95)))
T = np.zeros(2*len(r)); T[::2] = r; t = t0+2*i0/R; per = 4; n = len(T); z = cuts(x, [t], R, n, per)[0]; pos = torch.arange(0, n, 1/per, device=dev); M = kern(pos[:, None]-torch.arange(n, device=dev, dtype=torch.float32)[None], .955, 60)@torch.tensor(T, device=dev, dtype=torch.float32); e = (M-z)[40*per:-40*per]; print("played again: misfit %.2f bytes over %d letters" % ((e**2).mean().sqrt().item(), len(r)))
for name, U in (("numbers one higher", [ord(c) for c in __import__("re").sub(r"\d+", lambda m: str(int(m.group())+1), s)]),):
    if len(U) == len(r): T[::2] = U; M = kern(pos[:, None]-torch.arange(n, device=dev, dtype=torch.float32)[None], .955, 60)@torch.tensor(T, device=dev, dtype=torch.float32); e = (M-z)[40*per:-40*per]; print(name+": misfit %.2f" % (e**2).mean().sqrt().item())
k = []
for _ in range(20):
    u = v.copy(); u[i0+1:p] = rng.permutation(u[i0+1:p]); g = read(u, i0+1, 100); k.append(g[0] if g else 9999)
print("the same letters in 20 other orders: cost %.0f at the least" % min(k))
