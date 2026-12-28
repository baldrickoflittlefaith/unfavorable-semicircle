"""read.py NAME SIDE START ROWS ROW_MS COL [OUT.npz] : one piece of an export table read as bytes. START in s, COL: where the low byte of the size stands after START, in bytes.
Step A: row length, start and loudness by the rule on the low bytes. B: a short linear filter (33 taps, half a byte apart) that turns the wave into bytes, trained on the size and position the rule gives and on the places that are zero, tested on rows left out (five parts).
C: sizes and positions of all rows solved together; repeated until still. Prints the error of every byte on left-out rows."""
from lib import *
import sys
L = np.arange(-16, 17); SLOW = 1.; W0 = np.zeros(len(L)+4); W0[16] = 1.; W0[33:36] = -1/3   # start: the height itself, less the level of the zero places round it
def solve2(o, sig, prior=None, beam=700, back=False):
    """o: n x 5 heights in units (size 0, size 1, position 0, 1, 2)"""
    n = len(o); c = lambda d, s: np.minimum((d/s)**2, 30.); obs = lambda p, k: c(w8((p & 255)-o[k, 2]), sig[2])+c(w8((p >> 8 & 255)-o[k, 3]), sig[3])+c(w8((p >> 16 & 255)-o[k, 4]), sig[4])
    A = np.arange(-9, 10); p = (np.arange(256)[:, None, None]+(np.round(o[0, 3]).astype(int)+A)[None, :, None] % 256*256+(np.round(o[0, 4]).astype(int)+np.arange(-4, 5))[None, None] % 256*65536).ravel(); C = obs(p, 0); H = []
    for k in range(n-1):
        f = np.argsort(C)[:beam]; p, C = p[f], C[f]; s0 = np.unique(np.r_[np.arange(round(o[k, 0])-9, round(o[k, 0])+10), round(o[k, 0])+w8(round(o[k+1, 2]-o[k, 2]-o[k, 0]))+np.arange(-5, 6)]); s1 = np.arange(max(0, round(o[k, 1])-4), max(0, round(o[k, 1]))+6)
        s = ((s0 % 256)[:, None]+256*s1[None]).ravel(); cs = (c(s0-o[k, 0], sig[0])[:, None]+c(s1-o[k, 1], sig[1])[None]).ravel()
        if prior is not None: cs = cs-2*np.log(prior.get(s))
        m = s > 0; s, cs = s[m], cs[m]; g = np.argsort(cs)[:200]; s, cs = s[g], cs[g]; q = (p[:, None]+s).ravel(); cc = (C[:, None]+cs).ravel(); d = np.lexsort((cc, q)); d = d[np.r_[True, q[d][1:] != q[d][:-1]]]; cc2 = cc[d]+obs(q[d], k+1); g = np.argsort(cc2)[:beam]; H.append((p, s, d[g])); p, C = q[d[g]], cc2[g]
    j = int(np.argmin(C)); P = [int(p[j])]; S = []; best = C[j]
    for pp, s, d in H[::-1]: i, l = divmod(int(d[j]), len(s)); S.append(int(s[l])); P.append(int(pp[i])); j = i
    return np.array(S[::-1]), np.array(P[::-1]), best
class Prior:
    """sizes that occur often are likelier; narrow heaps of width 1"""
    def __init__(s, S): s.h = np.bincount(S, minlength=70000).astype(float); s.h = np.convolve(s.h, [.25, .5, .25], "same"); s.n = len(S)
    def get(s, v): return .5*s.h[v]/s.n+.5/3000
def tune(x, sr, t0, n, T, col=None, top=4):
    """best row lengths, starts and loudness by the rule on the low bytes; the loudness from 0.8 to 1.7 times the highest height (128 units)"""
    C = []
    if col is None:
        V = grid(x, sr, t0, T, n+1, sub=3).ravel(); I = np.arange(n)[:, None]*204+np.arange(204)[None]+0; J = lambda k: V[np.minimum(I+k, len(V)-1)]; q = np.percentile(abs(V), 99.7); s, p = J(0), J(12); b = None
        for h in np.geomspace(.8, 1.7, 16)*q:
            d = np.exp(1j*np.pi*(p[1:]-p[:-1])/h); g = abs((d*np.exp(-1j*np.pi*s[:-1]/h)).mean(0))-abs(d.mean(0)); g = np.where(np.median(np.roll(s, 72, 1), 0) < -.06*q, g, -1); k = g.argmax(); b = max(b or (-9,), (g[k], k/3))
        col = b[1]
    for t in T*(1+np.linspace(-1, 1, 9)*.35/68/n):
        for fr in np.arange(-.5, .51, .125):
            V = grid(x, sr, t0+(col+fr-47)/68*t, t, n); q = np.percentile(abs(V), 99.7)
            for h in np.geomspace(.8, 1.7, 24)*q: e = abs(np.exp(1j*np.pi*(V[1:, 51]-V[:-1, 51]-V[:-1, 47])/h).mean())-abs(np.exp(1j*np.pi*(V[1:, 51]-V[:-1, 51])/h).mean()); C.append((e, t, t0+(col+fr-47)/68*t, h/128))
    C.sort(reverse=True); out = []
    for c in C:
        if all(abs(np.log(c[3]/o[3])) > .08 for o in out): out.append(c)
        if len(out) == top: break
    return out
def feats(x, sr, s0, T, n, u):
    V = grid(x, sr, s0, T, n)/u; g = grid(x, sr, s0-T/2, T, n+1, sub=2).ravel()/u; near = np.c_[np.median(V[:, 0:20], 1), np.median(np.r_[V[1:, 0:20], V[-1:, 0:20]], 1), np.median(V[:, 58:], 1)]*SLOW; b = np.arange(n)[:, None]*136+68
    return V, lambda k: np.c_[g[b+k*2+L[None]], near, np.ones(n)]
def carry(O):
    """misfit of the rule on both bytes with the carry, 0 to 18: the size and the position of a row against the position of the next"""
    a, s1, p, p1 = O[:-1, 0], O[:-1, 1], O[:, 2], O[:, 3]; r0 = w8(p[1:]-p[:-1]-a); c = (p[:-1] % 256+a % 256 >= 256); r1 = w8(p1[1:]-p1[:-1]-s1-c); return np.minimum((r0/6)**2, 9).mean()+np.minimum((r1/8)**2, 9).mean()
def tune2(x, sr, t0, n, T, top=4):
    """as tune, with the start filter and the carry; the loudness is free from 0.7 to 1.8 times the highest height"""
    c0 = tune(x, sr, t0, n, T, None, 1)[0]; C = []
    for t in c0[1]*(1+np.linspace(-1, 1, 5)*.3/68/n):
        for ph in np.arange(-1, 1.01, .125):
            s0 = c0[2]+ph*t/68; V, F = feats(x, sr, s0, t, n, 1.); q = np.percentile(abs(V), 99.7); X = [F(k) for k in (47, 48, 51, 52)]; cl = F(23)[:, :-1]@W0[:-1]
            for h in np.geomspace(.8 if n > 50 else .7, 1.35 if n > 50 else 1.8, 36)*q:
                O = np.stack([(f[:, :-1]@W0[:-1])*128/h+W0[-1] for f in X], 1); C.append((carry(O)+100*(O[:, 2].std() < 45)+100*(np.median(cl)*128/h > -12), t, s0, h/128))
    C.sort(); out = []
    for c in C:
        if all(abs(np.log(c[3]/o[3])) > .1 for o in out): out.append(c)
        if len(out) == top: break
    return out
def read(x, sr, t0, n, T, col=None, rounds=8, verbose=1, say=print):
    R = [fit(x, sr, n, c, 4, 0, say) for c in (tune(x, sr, t0, n, T, col) if W0 is None or col is not None else tune2(x, sr, t0, n, T))]; k = min(range(len(R)), key=lambda i: carry(R[i]["O"])+100*(R[i]["spread"] < 45)+100*(np.median(R[i]["D"][:, 23]) > -12)+40*max(0, abs(R[i]["w"][:33].sum()-1)-.12)); r = R[k]; return fit(x, sr, n, (r["rule"], r["T"], r["s0"], r["u"]*r["gain"]), rounds, verbose, say)
def fit(x, sr, n, start, rounds, verbose, say):
    e, T, s0, u = start
    if verbose: say("row %.5f ms, start of row %.6f s, one unit 1/%.0f, rule %.2f" % (T*1e3, s0, 1/u, e))
    V = grid(x, sr, s0, T, n)/u; G = grid(x, sr, s0-T/2, T, n+1, sub=2)/u; g = G.ravel(); ix = lambda k: 68+np.arange(n)[:, None]*136+k*2+L[None]
    flat = np.r_[0:20, 58:68]; base = np.median(V[:, flat], 1); near = np.c_[np.median(V[:, 0:20], 1), np.median(np.r_[V[1:, 0:20], V[-1:, 0:20]], 1), np.median(V[:, 58:], 1)]; F = lambda k: np.c_[g[ix(k)], near*SLOW, np.ones(n)]; zero = [*range(0, 23), 27, 28, 29, 30, 37, 38, 41, 42, 44, 45, 46, 49, 50, 54, *range(55, 68)]; fold = np.arange(n) % 5; O = V[:, [47, 48, 51, 52, 53]].copy() if W0 is None else np.stack([F(k)@W0 for k in (47, 48, 51, 52, 53)], 1); sig = [5, 3, 5, 5, 3]; pr = None; K = (47, 48, 51, 52, 53); cl = None
    for it in range(rounds):
        S, P, c = solve2(O, sig, None); tr = np.c_[np.r_[S & 255, 0], np.r_[S >> 8, 0], P & 255, P >> 8 & 255, P >> 16 & 255]; tr = tr.astype(float); far = 0*tr
        for j in (0, 2, 3): tr[:, j] = O[:, j]+w8(tr[:, j]-O[:, j]); far[:, j] = abs(w8(tr[:, j]))+abs(tr[:, j]) > 240
        # the true signed byte
        T8 = tr.copy()
        for j in (0, 2, 3): T8[:, j] = w8(tr[:, j])
        ok = np.ones((n, 5), bool); ok[-1, :2] = 0; ok[:, 4] = False
        for j in (0, 2, 3): ok[:, j] &= abs(T8[:, j]-O[:, j]) < 60
        out = np.zeros((n, 5)); lam = [3e5, 1e5, 3e4, 1e4, 1e4, 1e4, 5e3, 5e3][min(it, 7)]
        for f in [0, 1, 2, 3, 4, -1]:
            A = [F(k)[ok[:, j] & (fold != f)] for j, k in enumerate(K)]+[F(k)[fold != f]*.6 for k in zero]; B = [T8[ok[:, j] & (fold != f), j] for j in range(5)]+[np.zeros((fold != f).sum()) for k in zero]; A = np.concatenate(A); B = np.concatenate(B); w = W0+np.linalg.solve(A.T@A+np.diag(np.r_[np.full(len(L), lam), np.full(3, lam), 1e-3]), A.T@(B-A@W0))
            if f >= 0:
                for j, k in enumerate(K): out[fold == f, j] = (F(k)@w)[fold == f]
        d = np.array([w8(out[:, j]-T8[:, j])[:n-1] for j in range(5)]); err = 1.4826*np.median(abs(d-np.median(d, 1)[:, None]), 1); O = out; sig = list(np.clip(err*1.3, 1., 6.)); sig[4] = 3; 
        if verbose > 1: say("  round", it, "cost %.0f" % c, "errors", err.round(1))
    S, P, c = solve2(O, sig, None); D = np.stack([F(k)@w for k in range(68)], 1); d = np.array([w8(O[:, j]-t)[:n-1] for j, t in enumerate((np.r_[S & 255, 0], np.r_[S >> 8, 0], P & 255, P >> 8 & 255, P >> 16 & 255))])
    if verbose: say("error of one byte on rows left out (size 0, 1, position 0, 1, 2):", (1.4826*np.median(abs(d), 1)).round(1), "| within 8 units:", (abs(d) <= 8).mean(1).round(2), "cost a row %.1f" % (c/n))
    return dict(S=S, P=P, D=D, err=1.4826*np.median(abs(d), 1), within=(abs(d) <= 8).mean(1), T=T, s0=s0, u=u, c=c/n, rule=e, w=w, gain=1., spread=O[:, 2].std(), O=O)
if __name__ == "__main__":
    np.set_printoptions(linewidth=230, suppress=True); a = sys.argv; x, sr = sound(a[1]); r = read(side(x, a[2]), sr, float(a[3]), int(a[4]), float(a[5])/1e3, float(a[6]) if a[6] != "-" else None, verbose=2); D = r["D"]
    print("sizes", r["S"]); print("positions", r["P"]); print("middle of the zero places", np.median(D, 0).round().astype(int))
    for nm, k in (("class", 23), ("outer", 31), ("name", 35), ("number", 39), ("flags", 43)): print(nm, "low", D[:, k].round().astype(int), "high", D[:, k+1].round().astype(int))
    if len(a) > 7: np.savez(a[7], **r)
