"""average.py DIR GENUINE_LIST WORDLIST : groups of letters in HULL that return, averaged, against a pooled vocabulary. GENUINE_LIST: text file of paths. Run: PYTHON -B average.py DIR LIST en_US.dic"""
import sys, re, glob; from solver import *
D = sys.argv[1]; x = np.load(D+"/hull.npy"); A, R, P0 = .75, 1829.72, .70; per = 3; N = int(11.37*R)-2; z = cuts(x, [A+P0/R], R, N, per)[0].cpu().numpy(); v = np.load(D+"/hull_values.npz")["v75"][:N]
# vocabulary: string -> sources
V = {}
def add(s, src):
    if 3 <= len(s) <= 40: V.setdefault(s, set()).add(src)
for f in open(sys.argv[2]).read().split("\n"):
    if f:
        b = open(f, "rb").read()
        for m in re.finditer(rb"(?=([\x04-\x29])\0\0\0([\n -~]{3,40})\0)", b):
            if m.group(1)[0] == len(m.group(2))+1: add(m.group(2).decode(), "UE")
H = __import__("os").path.dirname(__import__("os").path.abspath(__file__))
for f in glob.glob(H+"/../season15/names*.txt"): [add(s, "UE") for s in open(f).read().split()]
import ast; src = open(H+"/words.py").read(); exec(re.search(r"^OTHER = \"GameObject.*$", src, re.M).group()); [add(s, "other") for s in OTHER]
for l in open(sys.argv[3], errors="ignore").read().split("\n")[1:]: w = l.split("/")[0]; add(w, "English"); add(w.capitalize(), "English")
print("vocabulary: %d strings, of which in Unreal packages %d" % (len(V), sum("UE" in s for s in V.values())))
# groups
r = []; i = 0; h = v > 28
while i < N:
    if h[i]:
        j = i
        while j < N and h[j]: j += 1
        if 4 <= j-i <= 32 and i > 20 and j < N-20 and np.median(v[i:j]) < 128: r.append((i, j-i))
        i = j
    else: i += 1
PRE, POST = 1, 1; W = lambda i, L: z[(i-PRE)*per:(i+L+POST)*per]; used = set(); G = []
def wide(i, L): return np.clip(W(i, L), 0, 255)
for a in range(len(r)):
    if a in used: continue
    ref = wide(*r[a]); L = r[a][1]; g = [a]
    for _ in range(3):
        c = [(b, s) for b in range(len(r)) for s in (-1, 0, 1) if abs(r[b][1]-L) <= 2 and r[b][0]+s+L+3 < N and np.sqrt(((wide(r[b][0]+s, L)-ref)**2).mean()) < 7]; d = {}
        for b, s in c:
            e = ((wide(r[b][0]+s, L)-ref)**2).mean()
            if b not in d or e < d[b][0]: d[b] = (e, s)
        if not d: break
        ref = np.mean([wide(r[b][0]+q[1], L) for b, q in d.items()], 0)
    if len(d) >= 4: used |= set(d); G.append((len(d), [r[b][0]+q[1] for b, q in d.items()], L))
G.sort(key=lambda g: -g[0]); print("groups of letters %d; shapes that return four times or more: %d" % (len(r), len(G)))
cache = {}
def models(L):
    if L not in cache:
        S = [s for s in V if len(s) == L]; T = np.zeros((len(S), 26+L), "f4")
        for i, s in enumerate(S): T[i, 12:12+L] = np.frombuffer(s.encode(), "u1"); T[i, 8] = L+1
        pos = torch.arange(12-PRE, 12+L+POST, 1/per, device=dev); K = kern(pos[:, None]-torch.arange(26+L, device=dev, dtype=torch.float32)[None], .955, 60); cache[L] = S, torch.clamp(torch.tensor(T, device=dev)@K.T, 0, 255).cpu().numpy()
    return cache[L]
out = []
for n, p, L0 in G:
    q = []
    for L in range(max(3, L0-2), L0+3):
        for s in (-1, 0, 1, 2):
            S, M = models(L); P = [i+s for i in p if i+s > PRE and i+s+L+POST < N]
            if not S or not P: continue
            y = np.mean([np.clip(W(i, L), 0, 255) for i in P], 0); e = np.sqrt(((M-y)**2).mean(1)); q += [(e[k], S[k], s, y) for k in np.argsort(e)[:6]]
    q.sort(key=lambda t: t[0]); b = {}
    for t in q: b.setdefault(t[1], t)
    b = list(b.values())[:5]; out.append((n, L0, [(t[1], round(float(t[0]), 2)) for t in b], p, b[0][2])); print("%3d places: %s" % (n, "  ".join("%s [%s] %.2f" % (repr(t[1]), "+".join(sorted(V[t[1]])), t[0]) for t in b)), flush=True)
np.save(D+"/groups.npy", np.array(out, dtype=object), allow_pickle=True)
