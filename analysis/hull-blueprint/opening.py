"""opening.py HULL.npy OUT.npy : the letters of the opening, every second byte held at 0; first pass, digits given singly. Run: PYTHON -B opening.py HULL.npy OUT.npy"""
from common import *
x = np.load(sys.argv[1]); per = 4; n = 1360; ab = torch.tensor([float(ord(c)) for c in '0123456789{}[]":,falsetru'], device=dev)
def one(t0):
    z = cuts(x, [t0], R, n, per)[0]; pos = torch.arange(0, n, 1/per, device=dev); k = torch.arange(0, n, 2, device=dev, dtype=torch.float32); A = kern(pos[:, None]-k[None], .955, 60); G = A.T@A+.05*torch.eye(len(k), device=dev); v = torch.linalg.solve(G, A.T@z); e = (A@v-z)[40*per:-60*per]; return (e**2).mean().sqrt().item(), v
r = [(*one(.0855+p/20/R), .0855+p/20/R) for p in range(40)]; e, v, t = min(r, key=lambda q: q[0]); print("start %.6f s, misfit of free letters %.2f; one value later %.2f" % (t, e, min(one(t+1/R)[0], 99)))
d = (v[:, None]-ab[None]).abs(); near = d.min(1); print("distance from the nearest allowed letter: median %.2f, 95%% under %.2f" % (near.values[20:620].median(), near.values[20:620].quantile(.95)))
v = v.cpu().numpy(); np.save(sys.argv[2], np.r_[t, v]); s = "".join('0123456789{}[]":,falsetru'[int(i)] for i in near.indices); print(s); print("half height off:", " ".join("%.0f" % a for a in v[:140]))
