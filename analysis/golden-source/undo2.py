"""undo2.py DIR [RUN ...] : the repeats taken out with SoundTouch's own rule for the next place. -> DIR/src_RUN.npy (bytes, 4,410 a second)"""
import sys; from undo import *
ST = .25; NO = 139; OG = np.arange(NO)*ST; HALF = 34.51/2; GG = np.arange(0, 124, ST)
def lay(c, o):
    s = np.arange(len(o))*ADV+o; N = int(s[-1]+PP)+2; sm = np.zeros(N); ct = np.zeros(N); q2 = np.zeros(N)
    for k in range(len(o)):
        j = np.arange(int(np.ceil(s[k]+.09*PP)), int(s[k]+.95*PP)); v = c[k]*fs+j-s[k]; h = v.astype(int); g = v-h; y = (X[h]*(1-g)+X[h+1]*g)/100; w = np.minimum(1, np.minimum(j-j[0]+1, j[-1]-j+1)/8.); sm[j] += w*y; q2[j] += w*y*y; ct[j] += w
    ok = ct > 0; m = sm/np.maximum(ct, 1e-9); e = np.sqrt(np.maximum(q2/np.maximum(ct, 1e-9)-m*m, 0)); return np.interp(np.arange(N), np.flatnonzero(ok), m[ok]), e
def rule(y, k, dc=128.):
    """for every place of piece k: the place SoundTouch gives piece k+1"""
    g = np.arange(11.); f = lambda z: np.interp(z, np.arange(len(y)), y)-dc; M = f(k*ADV+OG[:, None]+PP+g[None]); B = f((k+1)*ADV+OG[:, None]+g[None]); r = M@B.T/np.sqrt((B*B).sum(1)+1e-9)[None]*(np.sqrt(32)/128)
    tm = (OG-HALF)/HALF; r = (r+.1)*(1-.25*tm*tm)[None]; i = r.argmax(1); return np.where(r.max(1) > 0, OG[i], 0.)
def way(E, sd, y, lam):
    C, n = costs(E, sd); C = np.c_[C, np.full(len(C), 9.)]; o = np.arange(NO); base = o[None]-o[:, None]; v = np.zeros(NO); K = np.empty((len(E), NO), "u1"); Q = np.empty((len(E), NO), "f4")
    for k in range(len(E)):
        J = base+round(ADV*(k+1)/ST)-round(ADV*k/ST); J[(J < 0) | (J >= E.shape[1])] = E.shape[1]; w = v[:, None]+C[k][J]
        if lam: Q[k] = rule(y, k); w = w+lam*np.minimum(np.abs(OG[None]-Q[k][:, None])/.75, 2.)
        i = w.argmin(0); v = w[i, o]; K[k] = i
    p = [int(v.argmin())]
    for i in K[::-1]: p.append(int(i[p[-1]]))
    p = np.array(p[::-1]); d = np.abs(OG[p[1:]]-Q[np.arange(len(E)), p[:-1]]) if lam else np.array([9.]); return OG[p], d
def undo2(a, b, n=2, lam=.6, say=None):
    c = cuts(a, b, FF); E, sd = table(c, PP, G=GG, n=40); o, _ = way(E, sd, None, 0); y, e = lay(c, o)
    for i in range(n):
        o, d = way(E, sd, y, lam); y, e = lay(c, o)
        if say: print("   round %d: the rule names %.3f of the places within 10 samples, %.3f within 5; left over %.2f %.2f %.2f" % (i+1, (d <= 1).mean(), (d <= .5).mean(), *np.percentile(e, [50, 90, 99])), flush=True)
    return y, e, o, c, d
if __name__ == "__main__":
    for a, b in zip(np.r_[0, br], np.r_[br, len(t)]):
        g = "%05d" % t[a]
        if b-a < 8 or (len(sys.argv) > 2 and g not in sys.argv[2:]): continue
        y, e, o, c, d = undo2(a, b, say=len(sys.argv) > 2); np.savez(D+"/src_%s.npz" % g, y=y.astype("f4"), e=e.astype("f4"), o=o, c=c, d=d); print("run %s: %6d pieces, %7.2f s; the rule names %.3f of the places within 10 samples; left over %.2f %.2f %.2f; at 0: %.2f, middle %.2f" % (g, len(o), len(y)/fs, (d <= 1).mean(), *np.percentile(e, [50, 90, 99]), (o < .3).mean(), (np.abs(o-HALF) < .4).mean()), flush=True)
