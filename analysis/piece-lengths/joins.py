"""joins.py WORK NAME... : exact distance of the joins and width of the fade, fitted from the waves. WORK = scratch of analysis/unstretched (raw_*.npz, path_*.npz, restored *.npy).
At a join the video passes from piece k (restored sound at pos[k]) to piece k+1. For every start t and width w of a straight fade, the misfit to the video is added up over the pieces of a part."""
import sys, numpy as np; W = sys.argv[1] if len(sys.argv) > 1 else "."; S, OV = 5160, 352; n = S-OV
WID = [0, 128, 256, 304, 328, 352, 376, 400, 464, 528, 640, 800, 1000, 1200, 1500]; T0 = np.arange(-1000, 1001, 20)
def load(name):
    z = np.load(f"{W}/path_{name}.npz"); p, pos = int(z["p"]), z["pos"]-z["pos"].min(); q = ("neo-left", "neo-right") if name == "neo" else (name,)
    xs = [np.load(f"{W}/raw_{i}.npz")["x"].astype(float) for i in q]; return p, pos, z["q"], float(z["D"]), np.array([put(x, p, pos) for x in xs]), xs
def put(x, p, pos, S=5160, keep=(1300, 1300)):
    """restored sound: the average of all pieces at their places, with the outer 1,300 samples of each piece used only where nothing else covers"""
    n = S-352; o = np.zeros(pos.max()+S); w = np.zeros_like(o); h = np.full(n, 1.); h[:keep[0]] = h[-keep[1]:] = 1e-4
    for k in range(len(pos)): b = x[k*S+p+352:(k+1)*S+p]; o[pos[k]:pos[k]+n] += b*h; w[pos[k]:pos[k]+n] += h
    return o/np.maximum(w, 1e-9)
def part(p, pos, r, xs, ks, T0, M=1800):
    """misfit for t (centre of the fade, relative to the expected one) and w; summed over pieces and sides"""
    c = OV//2; g = np.arange(-M, M); E = np.zeros((len(T0), len(WID)))
    for k in ks:
        j = (k+1)*S+p+c                                            # expected centre of the fade in the video
        a0, b0 = pos[k]+n+c, pos[k+1]-OV+c                         # the same moment in the restored sound: by piece k, by piece k+1
        if min(a0, b0)-M < 0 or max(a0, b0)+M > r.shape[1] or j+M > len(xs[0]): continue
        for i, x in enumerate(xs):
            y = x[j-M:j+M]; a = r[i, a0-M:a0+M]; b = r[i, b0-M:b0+M]; e = y.std()
            if e < 1e-3: continue
            d = b-a; u = y-a; dd, ud = d*d/e**2, u*d/e**2; cdd = np.r_[0, np.cumsum(dd)]; cud = np.r_[0, np.cumsum(ud)]
            for m, w in enumerate(WID):
                for l, t in enumerate(T0):
                    s = t+M-w//2; f = (np.arange(w)+.5)/w if w else np.zeros(0)      # |u - f d|^2 = u^2 - 2 f u d + f^2 d^2
                    E[l, m] += (f*f*dd[s:s+w]-2*f*ud[s:s+w]).sum()+(cdd[-1]-cdd[s+w])-2*(cud[-1]-cud[s+w])
    return E
if __name__ == "__main__":
    for name in sys.argv[2:]:
        p, pos, q, D, r, xs = load(name); K = len(pos)-1; print(name, K, "joins"); C = []; tot = 0
        H = [h[::max(1, len(h)//300)] for h in np.array_split(np.arange(2, K-2), 12)]
        E = sum(part(p, pos, r, xs, h[::6], T0) for h in H); t0 = T0[np.unravel_index(E.argmin(), E.shape)[0]]; T = np.arange(t0-160, t0+161, 4); print("   middle of the fade, coarse: %+d" % t0)
        for h in H:
            E = part(p, pos, r, xs, h, T); tot = tot+E; l, m = np.unravel_index(E.argmin(), E.shape); C.append((h.mean(), T[l], WID[m]))
        A = np.array(C); f, cv = np.polyfit(A[:, 0], A[:, 1], 1, cov=True); E = tot-tot.min()
        print("   middle of the fade against 5,160 x k, by twelfths:", " ".join("%+d" % a for a in A[:, 1]), "| distance %.4f +- %.4f" % (S+f[0], max(cv[0, 0]**.5, 1/K)))
        print("   best width by twelfths:", " ".join("%d" % a for a in A[:, 2]), "| misfit above the best, all together:", " ".join("%d:%.0f" % (w, E[:, m].min()) for m, w in enumerate(WID)), flush=True)
