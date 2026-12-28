"""head.py DIR : HULL 0.09 to 0.74 s as text with two bytes a letter: one free letter (0 to 255) at every second value, 0 between. Run: PYTHON -B head.py DIR"""
import sys, numpy as np, torch; dev = "cuda"; FS = 44100; x = np.load(sys.argv[1]+"/hull.npy")/16384*128+128; a, b = int(.095*FS), int(.735*FS); s = torch.arange(a, b, 6, device=dev, dtype=torch.float64)/FS; y = torch.tensor(x[a:b:6].copy(), device=dev)
def ker(d, cut, W): return torch.sinc(cut*d)*cut*torch.where(d.abs() < W, torch.cos(np.pi*d/(2*W))**2, 0*d)
def go(R, p, cut=.955, W=60, kind="zero", iters=400):
    u = s*R-p; k = torch.arange(int(u[0]//2)-6, int(u[-1]//2)+7, device=dev, dtype=torch.float64); A = ker(u[:, None]-2*k[None], cut, W)
    if kind == "same": A = A+ker(u[:, None]-2*k[None]-1, cut, W)
    H = A.T@A; H += 4e-4*torch.eye(len(k), device=dev); g = A.T@y; L = torch.linalg.eigvalsh(H)[-1]*1.01; v = torch.zeros(len(k), device=dev, dtype=torch.float64); q = v; T = 1.
    for _ in range(iters): n = torch.clamp(q-(H@q-g)/L, 0, 255); t = (1+(1+4*T*T)**.5)/2; q = n+(T-1)/t*(n-v); v, T = n, t
    e = (A@v-y)[100:-100]; return e.std().item(), v
if __name__ == "__main__":
    P = np.arange(0, 2, .1); m = [go(1829.72, p)[0] for p in P]; p = P[int(np.argmin(m))]; print("misfit by start 0 to 1.9:", np.round(m, 2).tolist())
    best = min((go(R, q, c, w)[0], R, q, c, w) for R in (1829.68, 1829.72, 1829.76) for q in p+np.arange(-.1, .11, .05) for c in (.945, .95, .955, .96) for w in (30, 60, 100)); print("best misfit %.3f at rate %.2f start %.2f cut %.3f length %d" % best)
    e, v = go(*best[1:], iters=4000); v = v.cpu().numpy(); np.save(sys.argv[1]+"/head.npy", v); g = v[12:-12]; print("solved to the end %.3f; letters %d; distance from whole numbers %.3f (chance .25)" % (e, len(g), np.abs(g-g.round()).mean()))
    R, q, c, w = best[1:]
    for d in (0, .5, 1, 1.5): print("start +%.1f: zero between %.2f, equal pairs %.2f" % (d, go(R, q+d, c, w)[0], go(R, q+d, c, w, "same")[0]))
    for f in (.98, .99, .995, 1.005, 1.01, 1.02): print("rate x %.3f: best start %.2f" % (f, min(go(R*f, p, c, w)[0] for p in np.arange(0, 2, .1))))
    dg = (g > 46.5) & (g < 58.5); lt = ((g > 64) & (g < 91)) | ((g > 96) & (g < 123)); print("digits %.2f, letters %.2f, other printable %.2f, under 32 %.2f, over 126 %.2f" % (dg.mean(), lt.mean(), ((g >= 31) & (g < 127) & ~dg & ~lt).mean(), (g < 31).mean(), (g >= 127).mean()))
