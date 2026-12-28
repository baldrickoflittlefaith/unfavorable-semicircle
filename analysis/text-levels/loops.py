"""loops.py SCANDIR ITEMS OUT.tsv [k n]: search B. Every repeating stretch found by scan.py is averaged over its rounds. The number of characters N is
asked of the overtones alone. For N steps of equal length, blurred evenly, overtones k and N-k (and N+k) have phases whose sum (difference) is one
constant: R(N) = 1 at the right N, and the constant gives the start. For text without steps the overtones stop at N/2 and the start is free.
Then the N values are laid on whole numbers. Marks in CHECKS.txt."""
import sys, subprocess, pathlib, json, resource, collections, numpy as np, numba as nb
resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
P = pathlib.Path(__file__).resolve().parents[2]; rng = np.random.default_rng(5)
def load_all(it, want):
    """want: list of (start, length) in seconds; the soundtrack is decoded once from start to end and the wanted parts are kept"""
    path = it[6]; fp = pathlib.Path(path) if path.startswith("/") else P/path; sr, ch = int(it[1]), int(it[2]); S = 30*sr
    raw = ["-f", "s16le", "-ar", str(sr), "-ac", str(ch)] if fp.suffix == ".s16" else []
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin"]+raw+["-i", str(fp), "-map", "0:a:0", "-f", "f32le", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
    R = [(int(a*sr), int((a+d)*sr)) for a, d in want]; out = [[] for _ in want]; o = 0; end = max(b for _, b in R)
    while o < end:
        b = p.stdout.read(S*ch*4); z = np.frombuffer(b[:len(b)//(4*ch)*4*ch], "<f4").reshape(-1, ch)
        if not len(z): break
        for i, (u, v) in enumerate(R):
            if u < o+len(z) and v > o: out[i].append(z[max(0, u-o):v-o].copy())
        o += len(z)
    p.kill(); p.wait(); return [np.concatenate(a).astype(float) if a else np.zeros((0, ch)) for a in out]
def lin(x, t): i = np.minimum(t.astype(int), len(x)-2); return x[i]+(t-i)*(x[i+1]-x[i])
def rounds(x, per, K, cs=None):
    """overtones 0..K of each round of length per (samples, not whole)"""
    n = int((len(x)-2)/per); M = 2*K+2; t = (np.arange(n)[:, None]+np.arange(M)[None]/M)*per
    if per/M > 1.02:   # more samples than wanted: average instead of picking
        cs = np.r_[0, np.cumsum(x)] if cs is None else cs; e = (np.arange(n)[:, None]+(np.arange(M+1)[None]-.5)/M)*per+.5; e = np.clip(e, 0, len(x)-1e-6); i = e.astype(int); E = cs[i]+(e-i)*(cs[np.minimum(i+1, len(cs)-1)]-cs[i]); y = np.diff(E, axis=1)/(per/M); F = np.fft.rfft(y, axis=1)/M; F[:, 1:] /= np.sinc(np.arange(1, F.shape[1])/M)
    else: F = np.fft.rfft(lin(x, t), axis=1)/M
    return F[:, :K+1]
def refine(x, per, dv=1):
    x = x-x.mean()
    for span in (8, 25, 80, 250, 1000):
        n = min(span, int((len(x)-2)/per)); m = int(n*per)+2; o = max(0, (len(x)-m)//2); X = x[o:o+m]; w = min(1.3*dv/per if span == 8 else 1, .25/n)
        cs = np.r_[0, np.cumsum(X)]
        for z in (w, w/13, w/170):
            cand = []
            for q in per*(1+np.linspace(-1, 1, 27)*z):
                if int((len(X)-2)/q) < 2: continue
                F = rounds(X, q, max(1, min(60, int(q/2.2))), cs); cand.append(((np.abs(F[:, 1:].mean(0))**2*np.arange(1, F.shape[1])**(z != w)).sum(), q))
            if not cand: return per
            per = max(cand)[1]
        if n < span: break
    return per
UF = np.exp(np.arange(np.log(.2/128), np.log(1.05/128), 1e-3)); U1 = np.array([1/128.])
@nb.njit(cache=True)
def lat(V, U, zmode, lim):
    """V (starts, N): least rms distance to whole numbers from 9 to 126 over starts, units U and zero (128 at height 0, or free); only if below lim"""
    N = V.shape[1]; b = lim*lim*N; bs = -1; bu = 0.; bz = 0.
    for s in range(V.shape[0]):
        lo = V[s].min(); hi = V[s].max()
        for u in U:
            if (hi-lo)/u > 117.5: continue
            if zmode == 0:
                for sg in (0, 128):
                    if sg+lo/u < 8.5 or sg+hi/u > 126.5: continue
                    e = 0.
                    for v in V[s]:
                        q = v/u; e += (q-np.floor(q+.5))**2
                        if e >= b: break
                    if e < b: b = e; bs = s; bu = u; bz = sg
            else:
                a0 = V[s][0]/u   # zero such that the first value is whole, then moved by the mean miss
                for d in (-.18, -.06, .06, .18):
                    e = 0.; m = 0.
                    for v in V[s]:
                        q = v/u-a0-d; r = q-np.floor(q+.5); e += r*r; m += r
                        if e > 4*b+.2*N: break
                    e -= m*m/N
                    if e < b and e >= 0:
                        a = a0+d+m/N; f = 0.
                        for v in V[s]: q = v/u-a; f += (q-np.floor(q+.5))**2
                        if f < b: b = f; bs = s; bu = u; bz = -a
    return (b/N)**.5, bs, bu, bz
def values(c, N, ph, h, step):
    """N values from overtones up to N/2, start ph (in characters), blur h"""
    H = N//2; k = np.arange(H+1); V = np.zeros(H+1, complex); m = min(H, len(c)-1); V[:m+1] = c[:m+1]/h[:m+1]*np.exp(2j*np.pi*k[:m+1]*ph/N)
    if N % 2 == 0: V[H] = V[H].real*(1 if step else 2)
    return np.fft.irfft(V, N)*N
def analyse(c, se):
    """c: mean overtones, se: their errors. Returns [(kind, N, evidence, starts, h)]"""
    K = len(c)-1; good = np.abs(c) > 5*se; good[0] = False; out = []
    if good.sum() < 1: return out, 0
    pw = np.abs(c)**2; big = np.flatnonzero(good & (pw > 1e-5*pw[1:].max())); H = int(big.max())
    for N in range(3, 61):
        z = 0; w = 0; n = 0
        for k in range(1, K+1):
            if not good[k] or k % N == 0: continue
            for j, sg in ((N-k, 0), (N+k, 1), (2*N-k, 2)):
                if j <= k or j > K: continue
                if sg == 2: q = -c[k]*c[j]  # phase twice
                elif sg == 0: q = c[k]*c[j]
                else: q = -c[j]*np.conj(c[k])
                if not good[j]: continue
                a = np.abs(c[j]/se[j])**.5 if se[j] else 9; a = min(a, 9.)
                if sg == 2: continue
                z += a*q/np.abs(q); w += a; n += 1
        if n >= 4:
            R = abs(z)/w
            if R > .93: out.append(["step", N, round(float(R), 3), n, float(-np.angle(z)/2/np.pi)])
    for N in (2*H, 2*H+1, 2*H+2):
        if 3 <= N <= 60: out.append(["smooth", N, 0, H, 0.])
    return out, H
def stepblur(c, good, N):
    """even blur exp(-a k^2) from the ratio of images only"""
    A = []; B = []
    for k in range(1, (N+1)//2):
        for j, s in ((N-k, 1), (N+k, 1)):
            if j < len(c) and good[k] and good[j]: A.append(j*j-k*k); B.append(-np.log(abs(c[j])/abs(c[k])*(np.sinc(k/N)/abs(np.sinc(j/N)))))
    return max(0., float(np.median(np.array(B)/np.array(A)))) if A else 0.
BOOST = (1, 1.6, 2.7)   # smooth text of 12 characters or more: its last overtone may have been weakened when the rate was raised (CLEAN)
def shifted(F, N, ns):
    q = np.arange(len(F)); E = np.exp(2j*np.pi*q[None]*np.arange(ns)[:, None]/ns/N); out = []
    for b in (BOOST if N >= 12 else (1,)): G = F.copy(); G[-1] *= b; out.append(np.fft.irfft(G[None]*E, N, axis=1))
    return np.concatenate(out)
def distinct(v, u): w = np.sort(v); return np.array([z.mean() for z in np.split(w, np.flatnonzero(np.diff(w) > .3*u)+1)])
def null(N, ns, U, zm, got, rg, T):
    k = 0
    for i in range(T):
        v = rng.uniform(*rg, N); V = shifted(np.fft.rfft(v), N, 200) if ns > 1 else v[None]
        k += lat(V, U, zm, got)[1] >= 0
        if k >= (10 if T > 60 else 3): return k/(i+1)
    return (k+1)/(T+1)
def judge(c, se, T=10000):
    c = c.copy(); good = np.abs(c) > 5*se; res = []; cand, H = analyse(c, se)
    for kind, N, R, n, ph in cand:
        if kind == "step":
            h = np.sinc(np.arange(N//2+1)/N)*np.exp(-stepblur(c, good, N)*np.arange(N//2+1)**2); V = values(c, N, ph, h, 1)[None]
        else: h = np.ones(N//2+1); V = shifted(np.fft.rfft(values(c, N, 0., h, 0)), N, 200)
        for nm, U, zm in (("gain 1", U1, 0), ("free gain", UF, 0), ("free gain and zero", UF, 1)):
            if zm and (N < 8 or kind == 'smooth' and not 20 <= N <= 42): continue
            if kind == 'smooth' and nm == 'free gain' and N < 12: continue   # with start and gain free, so few values always fit something
            e, s, u, z = lat(V, U, zm, .2)
            if s < 0: continue
            v = V[s]; g = max(e, 1e-4)*(1+1e-9); r0 = (v.min(), v.max())
            if e >= .12: p = 1.
            else: p = null(N, len(V), U, zm, g, r0, 100 if len(V) == 1 else 20); p = null(N, len(V), U, zm, g, r0, 2000 if len(V) == 1 else 300 if not zm else 60) if p < (.02 if len(V) == 1 else .06) else p
            dl = distinct(v, u)
            if e < .12 and len(dl) < N: p = max(p, null(len(dl), 1, U, zm, max(1e-4, float(np.sqrt(np.mean((dl/u+z-np.floor(dl/u+z+.5))**2)))), (dl.min(), dl.max()), 2000)) if len(dl) > 3 else 1.
            q = np.floor(v/u+z+.5)
            if zm == 1: q = q-q.min()+65
            res.append((p, kind, N, R, n, nm, round(e, 3), round(u*128, 4), "".join(chr(int(a)) if 32 <= a < 127 else "." for a in q)))
    if not res and cand: res = [(1., k, N, R, n, "no fit", "", "", "") for k, N, R, n, _ in cand[:3]]
    return sorted(res, key=lambda r: r[0]), H
def clusters(d, q):
    L = sorted(d["loops"][q]); g = []; op = collections.defaultdict(list)
    for w, t, wl, per, r in sorted(L, key=lambda a: (a[0], a[1])):
        for c in op[w]:
            if t-c[1] < 1.6*wl and abs(per/c[2]-1) < .004: c[1] = t; c[3] += 1; break
        else: op[w].append([t, t, per, 1, wl])
        op[w] = [c for c in op[w] if t-c[1] < 1.6*c[4] or g.append((w, *c))]
    for w in op: g += [(w, *c) for c in op[w]]
    by = collections.defaultdict(list)
    for w, a, b, per, n, wl in g: by[(w, round(np.log(per)/.01))].append((b+wl-a, a, b+wl, per))
    return [(w, *x) for (w, _), v in by.items() for x in sorted(v, reverse=True)[:2]]
if __name__ == "__main__":
    D = pathlib.Path(sys.argv[1]); its = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(sys.argv[2], encoding="utf-8")}; k0, n0 = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
    out = open(sys.argv[3], "w"); print("p\tname\tch\tfrom\tto\tround_ms\trounds\tlast_overtone\tkind\tN\tR\tpairs\tscale\tmiss\tgain\ttext\tmean\tsd", file=out)
    for f in sorted(D.glob("*.json"))[k0::n0]:
        d = json.load(open(f)); it = its[d["id"]]
        if "DUAL" in d["name"] and "test" not in str(D): continue   # known
        for q in range(1 if d["same"] else d["ch"]):
            cl = clusters(d, q); cl = sorted(cl, key=lambda c: -c[1]/c[4])[:50]
            job = []
            for w, du, a, b, per in cl:
                if du/per < (3 if per > .4 else 5): continue
                m = (a+b)/2; du = min(du, max(2, min(12*per, 60))); job.append((w, a, b, per, max(0, m-du/2), du))
            if not job: continue
            for (w, a, b, per, _, _), x in zip(job, load_all(it, [j[4:] for j in job])):
                if len(x) < 100: continue
                x = x[:, q]; pp = refine(x, per*d["sr"], dict(s=1, m=4, l=4, x=11)[w]); K = int(min(130, pp/2.2))
                if K < 1: continue
                F = rounds(x, pp, K); n = len(F)
                if n < 3: continue
                # rounds may drift a little: keep those like the mean
                c = F.mean(0); se = F.std(0)/np.sqrt(n); r, H = judge(c, se)
                sd = float(np.sqrt(2*(np.abs(c[1:])**2).sum())); base = (d["name"], q, round(a, 2), round(b, 2), round(pp/d["sr"]*1000, 5), n, H)
                if not r: print("", *base, "none", "", "", "", "", "", "", "", round(float(c[0].real), 4), round(sd, 4), sep="\t", file=out)
                for z in r[:4]: print(round(z[0], 6), *base, *z[1:8], repr(z[8]), round(float(c[0].real), 4), round(sd, 4), sep="\t", file=out)
            out.flush()
