"""rows.py DIR [FROM TO] : mean, spread and drift of each place in the rows of BROAD, heights from -1 to 1 = 0 to 255, local starts. Run: PYTHON -B rows.py DIR 1355 1468"""
import sys; from solver import *
x = np.load(sys.argv[1]+"/broad.npy", mmap_mode="r"); R = 4419.19; a0, a1 = (float(q) for q in sys.argv[2:4]) if len(sys.argv) > 3 else (1355, 1468); n = 720; old = None
for t in np.arange(a0, a1, .5):
    z = cuts(x, [t+q/10/R for q in range(10)], R, n*3, 1).cpu().numpy(); y = np.asarray(x[int(t*FS):int((t+n*3/R)*FS)])/128.+128
    d = np.array([np.abs(np.diff(cuts(x, [t+(q/10-.12)/R, t+(q/10+.12)/R], R, n*3, 1).cpu().numpy(), axis=0)).mean() for q in range(10)]); v = z[d.argmin()].clip(0, 255); g = v.var(); best = (0,)
    for L in range(5, 80):
        m = v[:len(v)//L*L].reshape(-1, L); s = 1-m.var(0).mean()/g-(L-1)/m.size*L/ m.shape[0]*0; s -= L/m.shape[0]/L; c = np.corrcoef(v[:-L], v[L:])[0, 1]
        if c > best[0]+.03: best = (c, L)
    if best[0] < .4: old = None; continue
    L = best[1]; m = v[:len(v)//L*L].reshape(-1, L); 
    if L == old: continue
    old = L; print("%7.1f s rows of %2d (likeness %.2f): means %s | spread %s" % (t, L, best[0], " ".join("%.0f" % q for q in m.mean(0)), " ".join("%.0f" % q for q in m.std(0))), flush=True)
