"""track.py DIR : follows the reader through runs of one phase; mean advance, its rival values, width of the band, length of the joins."""
import sys, numpy as np
D = sys.argv[1]; fs = 4410.; F0 = 27.292217
t, s, r = np.load(D+"/ph.npy").T; X = np.load(D+"/low.npy", mmap_mode="r")
br = np.flatnonzero(np.abs((np.diff(s)+.5) % 1-.5) > .03)+1; R = [(a, b) for a, b in zip(np.r_[0, br], np.r_[br, len(t)]) if b-a >= 45]
def slope():
    n = d = 0
    for a, b in R:
        p = np.unwrap(s[a:b]*2*np.pi)/2/np.pi; u = t[a:b]-t[a:b].mean(); n += (u*p).sum(); d += (u*u).sum()
    return n/d
def cuts(a, b, F): # seconds of the joins in run a..b
    z = s[a:b]+(F-F0)*0+(F0-F)*0; z = np.unwrap(s[a:b]*2*np.pi)/2/np.pi+(F-F0)*(t[a:b]+6); ph = np.median(z); k0 = np.ceil((t[a]+1)*F-ph); k1 = np.floor((t[b-1]+11)*F-ph); return (np.arange(k0, k1)+ph)/F
def table(c, P, lo=.12, hi=.90, G=np.arange(0, 1220//10+1, .5), n=60):
    """cost of each advance (in samples at 4,410) for each piece: this piece moved on by g against the next"""
    u = np.linspace(lo, hi, n)*P; E = np.empty((len(c)-1, len(G)), "f4"); a = c[:, None]*fs+u; q = lambda v: (lambda h: X[h]*(1-(v-h))+X[h+1]*(v-h))(v.astype(int))
    B = q(a[1:])
    for i, g in enumerate(G):
        k = u+g < .97*P; d = q(a[:-1][:, k]+g)-B[:, k]; E[:, i] = np.sqrt((d*d).mean(1))
    return E/100, B.std(1)/100
def costs(E, sd): return np.log(np.maximum(E/np.maximum(sd, 3)[:, None], .02))*(sd > 3)[:, None], (sd > 3).sum()
def scan(E, sd, advs, W, st=.5):
    """cost of the best way of the reader inside a band W wide, for many steady advances at once"""
    C, n = costs(E, sd); C = np.c_[C, np.full(len(C), 9.)]; o = np.arange(int(W/st)+1); base = o[None, :]-o[:, None]; advs = np.asarray(advs); v = np.zeros((len(advs), len(o)))
    for k in range(len(E)):
        f = np.round(advs*(k+1)/st).astype(int)-np.round(advs*k/st).astype(int); J = base[None]+f[:, None, None]; J[(J < 0) | (J >= E.shape[1])] = E.shape[1]; v = (v[:, :, None]+C[k][J]).min(1)
    return v.min(1)/n
def path(E, sd, adv, W, st=.5):
    C, n = costs(E, sd); C = np.c_[C, np.full(len(C), 9.)]; o = np.arange(int(W/st)+1); base = o[None, :]-o[:, None]; v = np.zeros(len(o)); K = []
    for k in range(len(E)):
        J = base+round(adv*(k+1)/st)-round(adv*k/st); J[(J < 0) | (J >= E.shape[1])] = E.shape[1]; w = v[:, None]+C[k][J]; i = w.argmin(0); v = w[i, o]; K.append(i)
    p = [int(v.argmin())]
    for i in K[::-1]: p.append(int(i[p[-1]]))
    return np.array(p[::-1])*st
if __name__ == "__main__":
    F = F0+slope(); P = fs/F; print("pieces a second %.6f, piece %.4f samples at 44,100; 5,160 / piece = %.5f; advance expected 5,160 / p^2 = %.3f" % (F, P*10, 516/P, P*P/516*10))
    for a, b in sorted(R, key=lambda q: q[0]-q[1])[:8]:
        c = cuts(a, b, F)[:3000]; E, sd = table(c, P); g = np.arange(490, 526, 1.)/10; v = scan(E, sd, g, 34.5); i = v.argmin(); h = np.arange(g[i]-.1, g[i]+.101, .01); w = scan(E, sd, h, 34.5); x = h[w.argmin()]; near = h[w < w.min()+.005]
        o = path(E, sd, x, 60); u = np.unique(np.round(o*10), return_counts=True); m = u[0][u[1].argsort()[::-1][:6]]
        print("%6.0f s, %5d pieces: advance %.1f (within .005 of it: %.1f to %.1f; cost %.3f, at -5, -1, +1, +5: %s) piece^2/advance %.0f | band 600 free: 1, 5, 50, 95, 99%% of the offset %s, commonest %s" % (t[a], len(c), x*10, near.min()*10, near.max()*10, w.min(), " ".join("%.3f" % q for q in scan(E, sd, x+np.array([-.5, -.1, .1, .5]), 34.5)), P*P/x*10, (np.percentile(o, [1, 5, 50, 95, 99])*10).astype(int), m.astype(int)), flush=True)
