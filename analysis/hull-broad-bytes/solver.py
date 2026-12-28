"""solver.py : least squares for values 0 to 255 under the joining filter, many windows at once on the graphics card. Used by the other programs."""
import numpy as np, torch
FS = 44100; dev = "cuda" if torch.cuda.is_available() else "cpu"; LO, HI = -.4, 256.
def kern(d, cut, W): return torch.sinc(cut*d)*cut*torch.where(d.abs() < W, torch.cos(np.pi*d/(2*W))**2, 0*d)
def cuts(x, t, R, n, per):
    """x int16 (half volume); t: seconds of value 0 of each window. Heights in bytes at n*per places of each window."""
    s = (np.asarray(t)[:, None]+np.arange(0, n, 1/per)[None]/R)*FS; h = np.floor(s).astype(np.int64); q = s-h; i0 = max(0, h.min()-2); y = np.asarray(x[i0:h.max()+4]).astype("f4")/16384*128+128; h -= i0; f = lambda k: y[np.clip(h+k, 0, len(y)-1)]; a, b, c, d = f(-1), f(0), f(1), f(2)
    return torch.tensor(b+.5*q*(c-a+q*(2*a-5*b+4*c-d+q*(3*(b-c)+d-a))), device=dev, dtype=torch.float32)
def solve(z, n, per, cut=.955, W=60, pad=16, iters=300, zero=0., pull=.03, vol=1., sh=0.):
    """z: windows x (n*per) heights. Accelerated projected gradient with the cut-off parts counted only where the model stands inside. zero: strength of the wish for zeros (reweighted). -> values, misfit in bytes"""
    pos = torch.arange(0, n, 1/per, device=dev, dtype=torch.float32); k = torch.arange(-pad, n+pad, device=dev, dtype=torch.float32); A = kern(pos[:, None]-k[None], cut, W)*vol; L = torch.linalg.matrix_norm(A, 2)**2*1.02+pull**2; v = torch.clamp((z@A)/per, 0, 255); u = v.clone(); T = 1.; lo = z < LO+.8; hi = z > HI-1.5; w = torch.full_like(v, pull**2)
    def err(m): e = m+sh-z; e = torch.where(lo, torch.clamp(m+sh-LO, min=0)+0*e, e); return torch.where(hi, torch.clamp(m+sh-HI, max=0), e)
    for i in range(iters):
        if zero and i >= iters//4 and i % (iters//12) == 0: w = pull**2+(zero/(v+30*(.05**((i-iters//4)/(iters*.75)))))**2; w = w.clamp(max=2.); T = 1.
        e = err(u@A.T); new = torch.clamp(u-(e@A+w*u)/(L+w), 0, 255); t2 = (1+(1+4*T*T)**.5)/2; u = new+(T-1)/t2*(new-v); v, T = new, t2
    e = err(v@A.T); g = slice(5*per, -5*per); return v[:, pad:pad+n], (e[:, g]**2).mean(1).sqrt()
def starts(x, t, R, n=120, per=2, k=20, **o):
    """misfit for k starts of each window -> windows x k"""
    return torch.stack([solve(cuts(x, np.asarray(t)+p/k/R, R, n, per), n, per, iters=o.get("iters", 150))[1] for p in range(k)], 1).cpu().numpy()
