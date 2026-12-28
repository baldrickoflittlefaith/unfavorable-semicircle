"""loud.py DIR LIST : strings of genuine Blueprints in HULL's loud parts. Run: PYTHON -B loud.py DIR LIST"""
import sys, re, ast; from solver import *; import os
D = sys.argv[1]; x = np.load(D+"/hull.npy"); R = 1829.725; per = 4; rng = np.random.default_rng(5); V = set()
for f in open(sys.argv[2]).read().split():
    b = open(f, "rb").read()
    for m in re.finditer(rb"(?=([\x09-\x29])\0\0\0([ -~]{8,40})\0)", b):
        if m.group(1)[0] == len(m.group(2))+1: V.add(m.group(2).decode())
exec(re.search(r"^OTHER = \"GameObject.*$", open(os.path.dirname(os.path.abspath(__file__))+"/words.py").read(), re.M).group()); O = {s for s in OTHER if len(s) >= 8}-V
def model(T, g):
    n = T.shape[1]; pos = torch.arange(5, n-5, 1/per, device=dev); K = kern(pos[:, None]-torch.arange(n, device=dev, dtype=torch.float32)[None], .955, 60); return torch.clamp((torch.tensor(T, device=dev, dtype=torch.float32)@K.T-128)*g+128, 0, 255)
def pad(s): return np.r_[np.zeros(6), np.frombuffer(s.encode(), "u1"), np.zeros(6)]
for a, b, g in ((.8, 12.1, 1.), (12.13, 15.9, 1.8), (15.9, 20.33, 2.85)):
    Z = [cuts(x, [a+q/8/R], R, int((b-a)*R)-2, per)[0].clamp(0, 255) for q in range(8)]
    for nm, S in (("Unreal", V), ("others", O)):
        got = {}
        for L in sorted({len(s) for s in S}):
            W = [s for s in S if len(s) == L]; M = model(np.array([pad(s) for s in W]), g)
            for q in range(8):
                F = Z[q].unfold(0, M.shape[1], per); e = ((F**2).sum(1)[None]-2*M@F.T+(M**2).sum(1)[:, None])/M.shape[1]; e = e.clamp(min=0).sqrt(); lo, k = e.min(0)
                for i in torch.nonzero((lo < 12) & (lo < (F**2).mean(1).sqrt()/3))[:, 0].tolist():
                    w = W[k[i]]; sh = model(np.array([pad("".join(rng.permutation(list(w)))) for _ in range(100)]), g); s = ((sh-F[i])**2).mean(1).sqrt().min().item(); flat = (F[i]**2).mean().sqrt().item()
                    if lo[i].item() < s/2 and lo[i].item() < flat/3: t = round(a+i/R, 2); got.setdefault(w, {}); got[w][t] = min(got[w].get(t, (99, 0)), (round(lo[i].item(), 1), round(s, 1)))
        print("%.1f to %.1f s, gain %.2f, %s (%d strings): %d found" % (a, b, g, nm, len(S), len(got)))
        for w, p in sorted(got.items(), key=lambda t: min(t[1].values()))[:25]: print("    %-32s %d places, best misfit %.1f (best shuffled there %.1f)" % (w, len(p), *min(p.values())))
