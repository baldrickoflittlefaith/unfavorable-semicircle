"""Candidates (b, c): is a set of streaks a scaled, flipped, slanted or turned piece of a picture held here?
  PY -B analysis/golden-strip/search.py real I N    (every N-th source from I)    ->  search-I.tsv
  PY -B analysis/golden-strip/search.py planted I N ->  planted-I.tsv"""
import sys, time; sys.path[:0] = ["analysis/golden-strip", "analysis/moved-rows"]
from lib import *; from scipy.optimize import minimize; from scipy.fft import rfft2, irfft2, next_fast_len; from scipy.ndimage import map_coordinates
CELL = 4; PAD = 12; SC = np.round(2**np.linspace(-2, 2, 13), 4); SL = np.arange(-2, 2.01, .5)
def sources():
    from pictures import load
    P = {k: v for k, v in load().items() if k != "GOLDEN" and "strip" not in k}; G = golden(); G[674:] = 0; P["GOLDEN, whole but the strip"] = G
    d = np.concatenate([np.fromfile(f"viewer/composites/series/dual-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(10)]); P["DUAL"] = d[np.minimum(np.arange(769*769)*2+1, len(d)-1)].reshape(769, 769, 3).astype(int); return P
def maps(a):
    "two density maps in cells: mean brightness, and lit places"
    k = (a[..., 0] >= 0).astype(float); m = a.max(2); out = []
    for v in (np.where(k > 0, m, 0)/255., (m >= 200)*k):
        d = dens(v, 3, 4)/(dens(k, 3, 4)+.02); h, w = d.shape; o = map_coordinates(d, np.meshgrid(np.arange(CELL/2, h, CELL)-.5, np.arange(CELL/2, w, CELL)-.5, indexing="ij"), order=1); s = o.std(); out.append(np.pad((o-0)/s if s > 1e-6 else o*0, PAD))
    return dict(brightness=out[0], lit=out[1])
def templates(T, sy, sx, sl):
    "T: densities of sets (46 x 384). In cells: each set warped, and the masks of the two halves of the columns"
    h = int(round(23*sy)); H = 23.*sy; W = 96.*sx; w = int(np.ceil(W+abs(sl)*H)); u, v = np.mgrid[:h, :w]+.5; off = sl*u if sl >= 0 else sl*(u-H); c = (v-off)/sx*CELL-.5; r = u/sy*2-.5; ok = (c >= 0) & (c <= 383)
    return [map_coordinates(t, [r, c], order=1, mode="nearest")*ok for t in T], [ok & (c < 192), ok & (c >= 192)], h, w
def geoms(N, scales=SC, slants=SL):
    for sy in scales:
        for sx in scales:
            for sl in slants:
                if 23*sy >= 6 and 96*sx >= 32 and 23*sy <= N and 96*sx+abs(sl)*23*sy <= N: yield sy, sx, sl
turns = lambda s: [np.rot90(s[:, ::-1] if f else s, t) for f in (0, 1) for t in range(4)]
def search(srcs, T):
    "srcs: name -> map (cells). All of one size N. Returns for each source and set the place chosen on each half, and its score on the other"
    N = next_fast_len(max(max(s.shape) for s in srcs.values()), True); S = []
    for nm, s in srcs.items():
        for t, q in enumerate(turns(s)): p = np.zeros((N, N), np.float32); p[:q.shape[0], :q.shape[1]] = q; S.append((nm, t, q.shape, rfft2(p), rfft2(p*p), q.std()))
    best = {}
    for g in geoms(N):
        t, m, h, w = templates(T, *g); FM = []; FT = []
        for k in m:
            k = k.astype(np.float32); n = k.sum(); FM.append((np.conj(rfft2(k, (N, N))), n)); FT.append([])
            for x in t: z = (x-(x*k).sum()/n)*k; FT[-1].append(np.conj(rfft2((z/np.sqrt((z*z).sum()+1e-9)).astype(np.float32), (N, N))))
        for nm, turn, (a, b), F, F2, sd in S:
            if h > a or w > b: continue
            cc = []
            for i in (0, 1):
                fm, n = FM[i]; A = irfft2(F*fm, (N, N))[:a-h+1, :b-w+1]; B = irfft2(F2*fm, (N, N))[:a-h+1, :b-w+1]; var = B-A*A/n; low = var < n*(.3*sd)**2; f = 1/np.sqrt(np.maximum(var, 1e-3)); cc.append([np.where(low, -.5, irfft2(F*x, (N, N))[:a-h+1, :b-w+1]*f) for x in FT[i]])
            for j in range(len(T)):
                for i in (0, 1):
                    u = cc[i][j]; p = int(u.argmax()); c = float(u.flat[p]); k = (nm, j, i)
                    best.setdefault(k, []).append((c, turn, p//u.shape[1], p % u.shape[1], *map(float, g)))
    return {k: refine(turns(srcs[k[0]]), T[k[1]], k[2], v) for k, v in best.items()}
def refine(tn, t, half, cand):
    "improves the 24 best placings on one half of the columns; returns chosen, held-out, turn, middle of the strip in the source (cells), scales, slant"
    r, c = np.mgrid[:23, :96]+.5; x = map_coordinates(t, [r*2-.5, c*CELL-.5], order=1, mode="nearest"); h = (np.arange(96) < 48) == (half == 0); r -= 11.5; c -= 48
    def at(q, turn, m): s = tn[turn]; y, u, a, b, k = q; return map_coordinates(s, [y+a*r[:, m]-.5, u+b*c[:, m]+k*a*r[:, m]-.5], order=1)
    def score(q, turn, m):
        if not (.2 < q[2] < 5 and .2 < q[3] < 5 and abs(q[4]) < 2.5): return -1.
        v = at(q, turn, m); s = v.std(); return cor(v, x[:, m]) if s > .3*tn[0].std() else -.5
    out = []
    for c0, turn, y, u, a, b, k in sorted(cand, reverse=True)[:24]:
        H = 23*a; q = np.array([y+H/2, u+48*b+abs(k)*H/2, a, b, k]); z = minimize(lambda q: -score(q, turn, h), q, method="Nelder-Mead", options=dict(maxfev=250, initial_simplex=q+np.vstack([np.zeros(5), np.diag([1.5, 2, .12*a, .12*b, .25])]))); out.append((-z.fun, turn, z.x))
    c1, turn, q = max(out, key=lambda o: o[0]); return (c1, score(q, turn, ~h), turn, q[0]-PAD, q[1]-PAD, *q[2:])
def write(f, best, extra=""):
    for (nm, j, i), v in best.items(): f.write(f"{nm}\t{extra or ('even', 'odd')[j]}\t{('left', 'right')[i]}\t" + "\t".join(f"{x:.3f}" for x in v) + "\n")
    f.flush()
HEAD = "source\tset\tchosen_on\tchosen\theld_out\tturn\tmiddle_row\tmiddle_column\tscale_y\tscale_x\tslant\n"
if __name__ == "__main__":
    mode, I, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); P = sources(); names = sorted(P, key=lambda k: (-P[k].size, k)); L = lit(golden())[676:768, :384]; f = open(f"analysis/golden-strip/{mode}-{I}.tsv", "w"); f.write(HEAD); t0 = time.time()
    if mode == "real":
        T = [dens(L[::2], 2, 4), dens(L[1::2], 2, 4)]
        for nm in names[I::N]: m = maps(P[nm]); write(f, search({f"{nm} | {k}": v for k, v in m.items()}, T)); print(nm, round(time.time()-t0), flush=True)
    else:
        rng = np.random.default_rng(100+I); big = [n for n in names if min(P[n].shape[:2]) >= 288 and not n.startswith("DUAL")]
        for q in range(8):
            while 1:
                nm = big[rng.integers(len(big))]; s = maps(P[nm])["lit" if q % 2 else "brightness"]; t = int(rng.integers(8)); a = turns(s)[t]; sy, sx = 2**rng.uniform(-1.5, 1, 2); sl = rng.uniform(-1.8, 1.8); H = 23*sy; W = 96*sx+abs(sl)*H
                if H+1 >= a.shape[0]-2*PAD or W+1 >= a.shape[1]-2*PAD or H < 6 or 96*sx < 32: continue
                y0 = PAD+rng.uniform(0, a.shape[0]-2*PAD-H-1); x0 = PAD+rng.uniform(0, a.shape[1]-2*PAD-W-1); r, c = np.mgrid[:46, :384]; u = (r+.5)/2*sy; v = (c+.5)/CELL*sx+(sl*u if sl >= 0 else sl*(u-H)); d = map_coordinates(a, [y0+u-.5, x0+v-.5], order=1)
                if min(d[:, :192].std(), d[:, 192:].std()) > .4*a.std(): break
            d = np.maximum(d-np.percentile(d, 5), 0); w = L[q//2 % 2::2]; dots = rng.random(d.shape) < np.minimum(d*w.mean()/d.mean(), 1); f.write(f"# true: {nm}, turn {t}, middle row {y0-PAD+H/2:.1f}, column {x0-PAD+W/2:.1f}, scales {sy:.2f} {sx:.2f}, slant {sl:.2f}, ceiling {cor(dens(dots, 2, 4), dens(d, 2, 4)):.2f}\n")
            o = [n for n in ("BROTHER", "BROAD") if n != nm][:1]
            for n in [nm]+o: write(f, search({f"{n} | {k}": v_ for k, v_ in maps(P[n]).items()}, [dens(dots, 2, 4)]), f"planted {q}" if n == nm else f"unrelated {q}")
            print(q, nm, round(time.time()-t0), flush=True)
