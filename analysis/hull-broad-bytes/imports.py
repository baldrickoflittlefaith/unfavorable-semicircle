"""imports.py DIR NAMES : names of Windows functions on the whole of BROAD, each with a 0 before and after. Run: PYTHON -B imports.py DIR NAMES"""
import sys; from solver import *
D = sys.argv[1]; x = np.load(D+"/broad.npy", mmap_mode="r"); R = 4419.19; per = 3; A = [s for s in open(sys.argv[2]).read().split("\n") if 10 <= len(s) <= 32]; print("names of 10 letters and more:", len(A)); hits = {"names": [], "reversed": []}; G = {}
for s in A: G.setdefault(len(s), []).append(s)
def model(T): n = T.shape[1]; pos = torch.arange(0, n, 1/per, device=dev); K = kern(pos[:, None]-torch.arange(n, device=dev, dtype=torch.float32)[None], .955, 60); return torch.clamp(torch.tensor(T, device=dev)@K.T, 0, 255)
M = {}
for L, v in G.items(): T = np.zeros((len(v), L+2), "f4"); T[:, 1:-1] = [np.frombuffer(s.encode(), "u1") for s in v]; U = T.copy(); U[:, 1:-1] = T[:, -2:0:-1]; M[L] = {"names": model(T), "reversed": model(U)}
for a in np.arange(.01, 3198.5, 40.):
    N = int(min(40., 3199-a)*R)
    for q in range(8):
        z = cuts(x, [a+q/8/R], R, N+40, per)[0].clamp(0, 255)
        for L, v in G.items():
            P = (L+2)*per; F = z.unfold(0, P, per); f2 = (F**2).sum(1); var = F.var(1)
            for k, m in M[L].items():
                for j in range(0, len(F), 1 << 16):
                    e, w = ((f2[None, j:j+(1 << 16)]-2*m@F[j:j+(1 << 16)].T+(m**2).sum(1)[:, None])/P).min(0)
                    for i in torch.nonzero((e < 100) & (e < var[j:j+(1 << 16)]/9))[:, 0].tolist(): hits[k].append((a+(i+j+q/8)/R, v[w[i]], e[i].clamp(min=0).sqrt().item()))
import pickle; pickle.dump(hits, open(D+"/imports.pkl", "wb"))
for k, h in hits.items():
    b = {}
    for t, s, e in h: b.setdefault(int(t//5), {}); b[int(t//5)][s] = min(b[int(t//5)].get(s, (99, 0)), (e, t))
    r = sorted(b.items(), key=lambda q: -len(q[1])); print("%s: %d different names in all; most in 5 s: %s" % (k, len({s for _, s, _ in h}), [(c*5, len(v)) for c, v in r[:10]]))
    for c, v in r[:2]: print("   from %d s: %s" % (c*5, ", ".join("%s %.1f" % (s, e) for s, (e, t) in sorted(v.items(), key=lambda q: q[1][1])[:60])))
