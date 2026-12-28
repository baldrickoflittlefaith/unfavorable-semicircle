"""sure.py DIR LIST : rates, orders of words, and the JSON signs of the opening. Run: PYTHON -B sure.py DIR LIST"""
import sys, re; from solver import *
D = sys.argv[1]; x = np.load(D+"/hull.npy"); R = 1829.725; per = 3; rng = np.random.default_rng(9); al = b"".join(open(f, "rb").read() for f in open(sys.argv[2]).read().split())
def text(start): i = al.index(start); return al[i:al.index(b"\0", i)]
def mod(T, g):
    n = T.shape[1]; pos = torch.arange(1.5, n-1.5, 1/per, device=dev); K = kern(pos[:, None]-torch.arange(n, device=dev, dtype=torch.float32)[None], .955, 60); return torch.clamp((torch.tensor(T, device=dev)@K.T-128)*g+128, 0, 255)
def best(m, a, b, f, g):
    """lowest misfit of the models m at every place from a to b seconds, eight starts to a value"""
    r = []
    for q in range(8):
        F = cuts(x, [a+q/8/R], R*f, int((b-a)*R*f), per)[0].clamp(0, 255).unfold(0, m.shape[1], 1); r.append(min(((((F**2).sum(1)[None]-2*w@F.T+(w**2).sum(1)[:, None])/m.shape[1]).clamp(min=0).sqrt().min().item()) for w in m.split(100)))
    return min(r)
for s, a, b, g in ((b"Sweep\nBoolean\n\nWhether to sweep to the destination location, stopping short of the target ", 8.3, 8.8, 1.), (b"Construction script, the place to spawn components", 19.3, 19.75, 2.85), (b"Construction script, the place to spawn components", 19.7, 20.1, 2.85), (b"This node is disabled and will not be called", 18.2, 18.45, 2.85), (b"This node is disabled and will not be called", 18.42, 18.7, 2.85)):
    s = text(s); m = mod(np.frombuffer(s, "u1").astype("f4")[None], g); w = s.split(b" "); q = mod(np.array([np.frombuffer(b" ".join([w[i] for i in rng.permutation(len(w))]), "u1") for _ in range(1000)]).astype("f4"), g)
    print("%3d letters, %.1f to %.1f s: misfit %.2f | rates x %s | words in 1,000 other orders: lowest %.1f" % (len(s), a, b, best(m, a, b, 1, g), "  ".join("%.3f %.1f" % (f, best(m, a, b, f, g)) for f in (.98, .99, .995, 1.005, 1.01, 1.02)), best(q, a, b, 1, g)), flush=True)
z = cuts(x, [.09], R, int(.65*R), per)[0]; Z = [cuts(x, [.09+q/8/R], R, int(.65*R), per)[0] for q in range(8)]
for w in ('":false,', '":false}', '":true,"', '"},{"', '<xml ver', 'function', 'Microsof', 'HKEY_LOC'):
    def pat(c): return np.c_[np.frombuffer(c.encode(), "u1"), np.zeros(len(c), "u1")].ravel().astype("f4")
    l = list(w); S = np.array([pat(w)]+[pat("".join(rng.permutation(l))) for _ in range(1000)]); m = mod(S, 1.); E = torch.stack([torch.stack([((z.unfold(0, m.shape[1], per)-a)**2).mean(1).sqrt() for a in m[j:j+100]]).cpu() if False else torch.cat([((z.unfold(0, m.shape[1], per)[None]-m[j:j+50, None])**2).mean(2).sqrt() for j in range(0, 1001, 50)]).cpu() for z in Z]).amin(0)
    a = E[0]; lo = E[1:].min().item(); print("opening: %-10s lowest %.2f %s | 1,000 orders of its characters: lowest %.2f | places under that: %d" % (w, a.min(), "", lo, int((a < lo).sum())), flush=True)
