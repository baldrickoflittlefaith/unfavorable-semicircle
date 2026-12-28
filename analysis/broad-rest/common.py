"""common.py : BROAD's wave in bytes, the files, and a file laid on it by the joining filter. Used by the other programs. Bytes only: no text is read or printed."""
import os, sys, csv, numpy as np, torch
sys.path.insert(0, __file__.rsplit("/", 2)[0]+"/hull-broad-bytes"); from solver import kern
dev = "cuda"; FS = 44100; R = 4419.19
def rows(p): return [(float(a), float(b), f, int(p0), int(p1), float(l)) for a, b, _, f, p0, p1, l in csv.reader(open(p), delimiter="\t")]
def load(folder, back=False): return {f: np.fromfile(os.path.join(folder, f), "u1")[::-1 if back else 1].copy() for f in sorted(os.listdir(folder)) if os.path.isfile(os.path.join(folder, f))}
def wave(x, t, n): i = int(round(t*FS)); return torch.tensor(np.asarray(x[i:i+n]).astype("f4")/16384*128+128, device=dev), i/FS
def lay(b, q, n, r=R, W=40):
    """bytes b, places q (torch, value under each of the first samples) -> len(q) x n heights"""
    q = torch.as_tensor(q, dtype=torch.float64, device=dev).reshape(-1); o = int(q.min())-W-2; m = int(q.max()-q.min()+n*r/FS)+2*W+6
    c = np.zeros(m, "f4"); a0, a1 = max(o, 0), min(o+m, len(b)); 
    if a1 > a0: c[a0-o:a1-o] = b[a0:a1]
    c = torch.tensor(c, device=dev); s = q[:, None]-o+torch.arange(n, device=dev, dtype=torch.float64)[None]*r/FS; h = s.floor().long(); u = (s-h).float(); out = torch.zeros_like(u)
    for k in range(-W+1, W+1): out += c[(h+k).clamp(0, m-1)]*kern(k-u, .955, 60)
    return out
def like(A, y): A = A-A.mean(-1, keepdim=True); z = y-y.mean(-1, keepdim=True); return (A*z).sum(-1)/A.norm(dim=-1).clamp(min=1e-3)/z.norm(dim=-1).clamp(min=1e-3)
def fit(cols, y):
    """least squares with an offset -> coefficients, remainder, share left"""
    A = torch.stack(list(cols)+[torch.ones_like(y)], 1).double(); c = torch.linalg.lstsq(A, y.double()[:, None]).solution[:, 0]; r = (y.double()-A@c).float(); return c.cpu().numpy(), r, float(r.var()/y.var().clamp(min=1e-6))
def place(b, y, q, span=12.):
    """best place within span bytes of q, to 1/20 byte"""
    g = torch.arange(-span, span+.01, .25, dtype=torch.float64); v = torch.cat([like(lay(b, q+k, len(y)), y) for k in g.split(24)]); q = q+float(g[int(v.argmax())]); g = torch.arange(-.3, .301, .05, dtype=torch.float64); v = like(lay(b, q+g, len(y)), y); return q+float(g[int(v.argmax())]), float(v.max())
