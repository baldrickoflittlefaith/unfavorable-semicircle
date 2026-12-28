"""core.py : blind search for short texts played as sound. Method and marks in CHECKS.txt. Heights are in steps of a byte (1/128), silence = 0."""
import re, glob, os, subprocess, math, threading, numpy as np, torch
torch.set_num_threads(1); torch.set_grad_enabled(False); dev = "cuda"; torch.cuda.set_per_process_memory_fraction(.23); SR = 44100; BL = 16
def _guard():      # stop at 2.9 GB of memory
    while True:
        m = sum(int(l.split()[1]) for l in open("/proc/self/status") if l.startswith("RssAnon"))
        if m > 2.9e6: print("stopped: over 2.9 GB", flush=True); os._exit(3)
        threading.Event().wait(1)
threading.Thread(target=_guard, daemon=True).start()
SY = [10, 13, 9] + list(range(32, 127)); K = len(SY); IX = np.full(256, -1); IX[SY] = range(K); S_ = torch.tensor(SY, device=dev, dtype=torch.float32)
def tables():
    """letter order from English that ships with this computer; also without blanks, with _ or ... between words, and in capitals. No text of this project."""
    o = open("/usr/lib/go/src/testdata/Isaac.Newton-Opticks.txt", encoding="utf-8", errors="replace").read(); o = o[:len(o)*3//4]
    v = "\n".join(open(f, encoding="utf-8", errors="replace").read() for f in sorted(glob.glob("/usr/share/vim/vim92/doc/usr_*.txt"))); v = "\n".join(l for l in v.split("\n") if re.match(r"^[A-Z a-z,.;:'\"()?!-]{20,}$", l))
    f = re.sub(r"\s+", " ", o+" "+v); lo = f.lower(); wd = re.sub(r"[^a-z ]", "", lo); tx = [(f, 1.), (lo, .5), (wd, .5), (wd.replace(" ", ""), 1.), (wd.replace(" ", "_"), .15), (wd.replace(" ", "..."), .1), (wd.upper(), .3), (wd.upper().replace(" ", ""), .4), (v.replace("\n", "\r\n"), .3)]
    a1 = np.zeros(K); a2 = np.zeros((K, K)); a3 = np.zeros((K, K, K), np.float32)
    for s, w in tx:
        a = IX[np.frombuffer(s.encode("latin1", "replace"), np.uint8)]; a = a[a >= 0]; a1 += w*np.bincount(a, minlength=K); np.add.at(a2, (a[:-1], a[1:]), w); np.add.at(a3, (a[:-2], a[1:-1], a[2:]), w)
    p1 = (a1+2)/(a1+2).sum(); p2 = (a2+8*p1)/(a2.sum(1, keepdims=True)+8)
    for i, c in enumerate(SY):      # a character may double, but runs of one character are not language
        if not chr(c).isalpha() and c != 46: p2[i, i] = min(p2[i, i], p1[i])
    p2 /= p2.sum(1, keepdims=True); p3 = (a3+6*p2[None])/(a3.sum(2, keepdims=True)+6)
    for i in range(K): p3[i, i, i] = min(p3[i, i, i], .5*p1[i])
    return [torch.tensor(x, device=dev, dtype=torch.float32) for x in (p1, p2, p3/p3.sum(2, keepdims=True))]
P1, P2, P3 = tables()
# one more character, silence (128): it earns nothing, but the free alternating term shows itself there
S_ = torch.cat([S_, torch.tensor([128.], device=dev)]); q1 = torch.cat([P1*.9, torch.tensor([.1], device=dev)]); q2 = torch.zeros(K+1, K+1, device=dev); q2[:K, :K] = P2*.98; q2[:K, K] = .02; q2[K, :K] = P1*.08; q2[K, K] = .92
q3 = torch.zeros(K+1, K+1, K+1, device=dev); q3[:K, :K, :K] = P3*.98; q3[:, :K, K] = .02; q3[K, :K, :K] = P2*.98; q3[:, K, :] = q2[K]; P1, P2, L3 = q1, q2, torch.log2(q3)
NB = 192      # heights -32 to 159
def pair_table(s):
    c = torch.arange(NB, device=dev, dtype=torch.float32)-32; N = torch.exp(-.5*((c[:, None]-S_)/s)**2)/(s*2.5066); J = (N*P1)@P2@N.T; t = torch.log2(J/(N@P1)[:, None].clamp(min=1e-12)*96).nan_to_num(-6, -6, -6).clamp(-6, 6); h = c > 125-s; t[h] = t[h].clamp(max=.5); t[:, h] = t[:, h].clamp(max=.5); return t
G4 = pair_table(4.); G2 = pair_table(2.); G1 = pair_table(1.); G5 = pair_table(.6); G3 = pair_table(.4); GG = torch.maximum(G2, G4); GG[NB-39:] = GG[NB-39:].clamp(max=-.5); GG[:, NB-39:] = GG[:, NB-39:].clamp(max=-.5)
def look(G, u):
    i = (u+32.5).floor().long().clamp(0, NB-1); return G[i[..., :-1], i[..., 1:]]
def rates(lo=15., hi=12000., q=1.025): return [lo*q**k for k in range(int(math.log(hi/lo)/math.log(q))+1)]      # the refinement looks 10 to 20 % to both sides
RT = rates()
def size(n):
    b = 1 << max(8, math.ceil(math.log2(n))); return min(m for m in (b, b*3//4, b*5//8) if m >= n)
def stream(X, N, fc, rate):
    """the waves (rows) with spectra X (N samples at SR), cut above fc, laid on a grid of at least `rate` a second. Returns waves, samples a second"""
    T = N/SR; M = size(rate*T); k = min(int(fc*T)+1, X.shape[-1], M//2); Z = torch.zeros(X.shape[:-1]+(M//2+1,), dtype=X.dtype, device=dev); Z[..., :k] = X[..., :k]; return torch.fft.irfft(Z, M)*(M/N), M/T
def atb(y, p):
    """cubic interpolation of every row of y at the same places p"""
    i = p.floor(); f = (p-i).to(torch.float32); i = i.long(); n = y.shape[-1]; a, b, c, d = (y[:, (i+j).clamp(0, n-1)] for j in (-1, 0, 1, 2)); return b+.5*f*(c-a+f*(2*a-5*b+4*c-d+f*(3*(b-c)+d-a)))
def at(y, p, row=None):
    """cubic interpolation at places p (samples); row: which wave each first index belongs to"""
    if y.dim() == 2: r = row.view([-1]+[1]*(p.dim()-1)); g = lambda q: y[r, q]
    else: g = lambda q: y[q]
    i = p.floor(); f = (p-i).to(torch.float32); i = i.long(); n = y.shape[-1]; a, b, c, d = (g((i+j).clamp(0, n-1)) for j in (-1, 0, 1, 2)); return b+.5*f*(c-a+f*(2*a-5*b+4*c-d+f*(3*(b-c)+d-a)))
A5 = torch.tensor([0., -4., 4., -8., 8.], device=dev); A5B = (A5 != 0).float()[:, None, None, None]*3
H_OFF = [(m+d, 0) for m, w in ((107.5, 2.5), (77., 2.5), (94., 4.)) for d in (-w, 0, w)]
T_OFF = torch.tensor([h for h, _ in H_OFF], device=dev)
H_FREE = [(m, s*g, d) for m, s in ((107.5, 6.7), (77., 6.8), (94., 27.)) for g in (.88, 1., 1.13) for d in (-.35, 0, .35)]
T_FREE = torch.tensor(H_FREE, device=dev)
def big_look(w, d, off, step=60000):
    """best of all suppositions about the scale for each window (row of w)"""
    vs, js = [], []
    for q in range(0, len(w), step):
        x = w[q:q+step]
        if d is None: b = look(GG, x[None]+off[:, None, None]).sum(-1)
        else: b = look(GG, x[None]*T_FREE[:, 1, None, None]+(T_FREE[:, 0]+7*T_FREE[:, 2])[:, None, None]).sum(-1); g = T_FREE[:, 1, None]/d[None, q:q+step]; b = torch.where((g > .95) & (g < 5.5), b, -999.)
        v, j = b.max(0); vs.append(v); js.append(j)
    return torch.cat(vs), torch.cat(js)
def gate(x, both, top=2):
    """x: waves (rows) of equal length; both: per row, whether the sign is unknown. Candidates: row, t of the first value, rate, n, mode, sign, offset, gain, score"""
    B, N = x.shape; T = N/SR; X = torch.fft.rfft(x); acc = {}; br = torch.arange(B, device=dev)[:, None]
    def put(key, s, t, R, n, mode, sg, off, g):      # all B x places
        k = min(top, s.shape[1]); v, j = s.topk(k, 1); w = lambda q: q.gather(1, j) if torch.is_tensor(q) else torch.full_like(v, q); acc.setdefault(key, []).append(torch.stack([br.expand(-1, k).float(), t.expand(B, -1).gather(1, j).float(), w(R), w(float(n)), w(float(mode)), w(sg), w(off), w(g), v], 2))
    for a in range(0, len(RT), 4):
        rs = [r for r in RT[a:a+4] if r*T >= 20]
        if not rs: continue
        y, fy = stream(X, N, .51*rs[-1], 4*rs[-1])
        for R in rs:
            o = int(math.log2(R/15)*4); n_ = int(T*R)-1; t = (torch.arange(n_, device=dev)+torch.arange(4, device=dev)[:, None]/4)/R; V = atb(y, t.double()*fy)      # B x 4 x n_
            dv = torch.nn.functional.pad((V[..., 1:]-V[..., :-1]).abs().clamp(max=20).cumsum(-1), (1, 0))
            for off, sg in ((128., 1.), (0., 1.), (128., -1.)):
                if sg < 0 and not both.any(): continue
                al_ = (1-2*(torch.arange(n_, device=dev) % 2))*A5[:, None, None, None]; CC = torch.nn.functional.pad(look(GG, sg*V+off+al_).cumsum(-1), (1, 0))
                for n in (16, 32, 64):
                    if n_ <= n: continue
                    w = ((CC[..., n-1:]-CC[..., :-(n-1)])-A5B).max(0).values
                    w = torch.where(dv[..., n-1:]-dv[..., :-(n-1)] > 4.*(n-1), w, -99.); q = w.shape[-1]//n
                    if sg < 0: w = torch.where(both[:, None, None], w, -99.)
                    if q < 1: continue
                    v, j = w[..., :q*n].reshape(B, 4, q, n).max(3); z, ph = v.max(1); put((0, n, o), z, (torch.arange(q, device=dev)*n+j.gather(1, ph[:, None])[:, 0]+ph/4.)/R, R, n, 0, sg, off, 1.)
            if R > 3000: continue
            for n in (16, 32, 64):
                if n_ <= n: continue
                W = V.unfold(2, n, n//2); q = W.shape[2]; st = t[:, ::n//2][:, :q].reshape(1, -1); W = W.reshape(B, 4*q, n); m = W.mean(-1); sd = W.std(-1); df = (W[..., 1:]-W[..., :-1]).pow(2).mean(-1).sqrt()
                for sg in (1., -1.) if both.any() else (1.,):
                    use = both[:, None] | (sg > 0); ok = (sd > 3.5) & (sd < 36) & (df > 4) & use; f = ok.nonzero(as_tuple=True)
                    if len(f[0]):
                        w, mm = W[f]*sg, m[f]*sg; v, j = big_look(w-mm[:, None], None, T_OFF); s = torch.full_like(m, -99.); of = torch.zeros_like(m); s[f] = v; of[f] = T_OFF[j]-mm; put((1, n, o//2), s, st, R, n, 1, sg, of, 1.)
                    if n >= 32 and R <= 1500:
                        ok = (sd > 1.2) & (sd < 36) & (df > .55*sd) & use; f = ok.nonzero(as_tuple=True)
                        if len(f[0]):
                            w, mm, d = W[f]*sg, m[f]*sg, sd[f]; w = (w-mm[:, None])/d[:, None]; v, j = big_look(w, d, None); H = T_FREE[j]; s = torch.full_like(m, -99.); of = torch.zeros_like(m); ga = torch.ones_like(m); s[f] = v; ga[f] = H[:, 1]/d; of[f] = H[:, 0]+H[:, 2]*7-mm*H[:, 1]/d; put((2, n, o//2), s, st, R, n, 2, sg, of, ga)
    out = [z.gather(1, z[..., 8].topk(min(top, z.shape[1]), 1).indices[..., None].expand(-1, -1, 9)).reshape(-1, 9) for z in (torch.cat(l, 1) for l in acc.values())]; out = torch.cat(out) if out else torch.zeros((0, 9), device=dev); return X, out[out[:, 8] > 0]
def post(u, s):
    """u: B x n heights, s: error. Mean character and best character under the order of letter pairs"""
    E = torch.exp(-.5*((u[..., None]-S_)/s)**2).clamp(min=1e-20); n = u.shape[1]; a = E[:, 0]*P1; a = a/a.sum(1, keepdim=True); A = [a]
    for k in range(1, n): a = (a@P2)*E[:, k]; a = a/a.sum(1, keepdim=True); A.append(a)
    b = torch.ones_like(a); g = [None]*n; g[-1] = a
    for k in range(n-2, -1, -1): b = (E[:, k+1]*b)@P2.T; b = b/b.sum(1, keepdim=True); q = A[k]*b; g[k] = q/q.sum(1, keepdim=True)
    g = torch.stack(g, 1); return g@S_, g.argmax(-1)
def runs(s, lo=12):
    """best run of at least lo values: its sum, first and last+1"""
    c = torch.nn.functional.pad(s.cumsum(1), (1, 0)); n = s.shape[1]; m = torch.cummin(c[:, :n+1-lo], 1); v, e = (c[:, lo:]-m.values).max(1); return v, m.indices.gather(1, e[:, None])[:, 0], e+lo
def score(u, sig):
    """reading, L of the best run, its place"""
    r, i = post(u, sig); c = S_[i]; pr = torch.cat([torch.log2(P1[i[:, :1]]), torch.log2(P2[i[:, 0], i[:, 1]])[:, None], L3[i[:, :-2], i[:, 1:-1], i[:, 2:]]], 1); pr[:, 1:] = torch.where(i[:, :-1] == K, torch.log2(P1)[i[:, 1:]], pr[:, 1:]); s = pr-.7213*((u-c)/sig)**2-math.log2(sig*2.5066)+math.log2(96); s = torch.where(i == K, -.01, s.clamp(min=-8))
    # heights that return after 1 to 10 characters are a tone, not language: two characters (three from distance 4) equal to those d places before count against
    for d in range(1, 11):
        e = (i[:, d:] == i[:, :-d]); h = e[:, 1:] & e[:, :-1]; k = 1
        if d > 3: h = h[:, 1:] & e[:, :-2]; k = 2
        s[:, d+k:] = torch.where(h & (i[:, d+k:] < K), s[:, d+k:].clamp(max=-2.), s[:, d+k:])
    return i, s, runs(s)
def extent(X, N, C):
    """from the middle of each candidate outwards: how far the heights look like letters. Gives the window that holds the text whole, or its start and its end; doubles go"""
    oc = torch.log2(C[:, 2]/15).floor().long(); new = []
    for o in oc.unique().tolist():
        I = (oc == o).nonzero()[:, 0]; top = 15*2.**(o+1); y, fy = stream(X, N, .55*top, 4*top)
        for J in I.split(1024):
            c = C[J]; n = c[:, 3]; R = c[:, 2].double(); k = torch.arange(-110, 111, device=dev); mid = c[:, 1].double()+n/2/R; u = at(y, (mid[:, None]+k/R[:, None])*fy, c[:, 0].long())*(c[:, 5]*c[:, 7])[:, None]+c[:, 6:7]; l = torch.stack([look(GG, u+a_*(1-2*(k % 2))).clamp(min=-4)-(a_ != 0)*.2 for a_ in (0, -4, 4, -8, 8)]); l = torch.where((u[:, 1:]-u[:, :-1]).abs() < .7, l.clamp(max=0.), l); l = l.gather(0, torch.nn.functional.avg_pool1d(l, 9, 1, 4).argmax(0, keepdim=True))[0]
            r, l_ = l[:, 110:].cumsum(1).argmax(1)+1, l[:, :110].flip(1).cumsum(1).argmax(1)+1; a, b = -l_, r; ln = (b-a+1)
            for lo, hi, w in ((0, 24, 16), (25, 42, 32), (43, 74, 64), (75, 999, 64)):
                q = (ln >= lo) & (ln <= hi)
                if not q.any(): continue
                for st in ((a[q]+ln[q]/2-w/2,) if lo < 75 else (a[q]-4, b[q]+5-w)): d = c[q].clone(); d[:, 1] = (mid[q]+st/R[q]).float(); d[:, 3] = w; new.append(d)
    C = torch.cat(new); C = C[C[:, 8].argsort(descending=True)]; key = torch.stack([C[:, 0], (torch.log(C[:, 2])/.14).round(), C[:, 3], C[:, 4], C[:, 5], ((C[:, 1]+C[:, 3]/2/C[:, 2])*C[:, 2]/C[:, 3]*3).round(), (C[:, 6]/6).round()], 1).cpu().numpy(); _, j = np.unique(key, axis=0, return_index=True); return C[torch.tensor(np.sort(j), device=dev)]
def refine(X, N, C, sig, orders=8):
    """C: candidates. The heights are read at one place a character. A resampler takes away the top of the band, which a clock can hardly hold: that part is a term that changes sign from
    character to character and varies slowly along the text (checked on soxr, which Audacity uses). It is left free, 4, 6 or 8 numbers, and found together with the characters. Way 0: smooth wave; way 1: middle of steps."""
    res = [None]*len(C); octv = torch.log2(C[:, 2]/15).floor().long().tolist(); byk = {}
    for i, (o, n) in enumerate(zip(octv, C[:, 3].long().tolist())): byk.setdefault((o, n), []).append(i)
    ys = {}
    P8 = 8; per = {16: [], 32: [], 64: []}
    for o, n, ii in [(o, n, ii[j:j+{16: 96, 32: 40, 64: 24}[n]]) for (o, n), ii in sorted(byk.items()) for j in range(0, len(ii), {16: 96, 32: 40, 64: 24}[n])]:      # stage 1: a wide grid of rates, places and alternating terms
        if o not in ys: top = 15*2.**(o+1); ys = {o: (stream(X, N, .6*top, 6*top), stream(X, N, min(12*top, SR/2), min(28*top, 2*SR)))}
        c = C[ii]; row = c[:, 0].long(); R, sg, off, g, mode = c[:, 2:3].double(), c[:, 5], c[:, 6], c[:, 7], c[:, 4]; m = n+16; B = len(ii); k = torch.arange(m, device=dev); mid = c[:, 1:2].double()+(n-1)/2/R; ks = k-(m-1)/2; al = (1-2*(k % 2)).float(); ka = ks/(m/2)
        def take(w, r, md, ks=ks):      # r, md: B x Q -> heights B x Q x m
            y, fy = ys[o][w]; p = md[..., None]+ks/r[..., None]; return at(y, p*fy, row) if w == 0 else sum(at(y, (p+d/r[..., None])*fy, row) for d in (-.2, -.1, 0, .1, .2))/5
        def best(u, G, keep):      # u: B x Q x m
            l = look(G, u).clamp(min=-3); l = torch.where((u[..., 1:]-u[..., :-1]).abs() < .7, l.clamp(max=.5), l); return runs(l.reshape(-1, m-1), 11)[0].view(B, -1).topk(keep, 1).indices
        sc_ = lambda v: v*(sg*g)[:, None, None]+off[:, None, None]; ends = []
        for w in (0, 1):
            q = torch.cartesian_prod(torch.exp(torch.linspace(-1, 1, {16: 61, 32: 101, 64: 121}[n], device=dev)*{16: .19, 32: .16, 64: .1}[n])-1, torch.arange(-4, 5, device=dev)/9.).double(); r = R*(1+q[:, 0]); md = mid+q[:, 1]/r; u = sc_(take(w, r, md)); A1 = torch.arange(-9, 10, device=dev).float() if w == 0 else torch.zeros(1, device=dev); Q, na = u.shape[1], len(A1)
            j = torch.cat([best(u+a_*al, G1, 4 if w == 0 else 6) + z*Q for z, a_ in enumerate(A1)], 1); uu = torch.stack([u[torch.arange(B, device=dev)[:, None], j % Q]], 0)[0]+A1[j//Q][..., None]*al; j = j.gather(1, best(uu, G1, 6)); r, md, al0 = r.gather(1, j % Q), md.gather(1, j % Q), A1[j//Q]
            q = torch.cartesian_prod(torch.linspace(-.05/n, .05/n, 5, device=dev).double(), torch.arange(-2, 3, device=dev).double()/45, *([torch.tensor([-.5, 0, .5], device=dev).double(), torch.tensor([-4., -2., 0, 2., 4.], device=dev).double()] if w == 0 else [torch.zeros(1, device=dev).double()]*2)); r2 = (r[..., None]*(1+q[:, 0])).reshape(B, -1); md2 = (md[..., None]+q[:, 1]/r[..., None]).reshape(B, -1); a2 = (al0[..., None]+q[:, 2]).reshape(B, -1); b2 = q[:, 3].expand(B, 6, -1).reshape(B, -1)
            u = sc_(take(w, r2, md2))+((a2[..., None]+b2[..., None]*ka)*al).float(); j = best(u, G5, 6 if w == 0 else 3); ends.append((r2.gather(1, j), md2.gather(1, j), a2.gather(1, j), b2.gather(1, j)))
        r, md, a2, b2 = (torch.cat([e[z] for e in ends], 1) for z in range(4)); fine = torch.arange(-(m//2+4)*P8, (m//2+4)*P8+1, device=dev)/P8; per[n].append((torch.tensor(ii, device=dev), r, md, a2, b2, torch.cat([take(0, r[:, :6], md[:, :6], fine), take(1, r[:, 6:], md[:, 6:], fine)], 1)))
    for n, tup in [(n, [torch.cat(t)[j:j+{16: 512, 32: 320, 64: 192}[n]] for t in zip(*per[n])]) for n in per if per[n] for j in range(0, sum(len(t[0]) for t in per[n]), {16: 512, 32: 320, 64: 192}[n])]:      # stage 2: characters, scale, clock and alternating term together
        ii, r, md, a2, b2, SN = tup; c = C[ii]; sg, off, g, mode = c[:, 5], c[:, 6], c[:, 7], c[:, 4]; B, Z = len(ii), 9; ii = ii.tolist(); m = n+16; k = torch.arange(m, device=dev); ks = k-(m-1)/2; al = (1-2*(k % 2)).float(); ka = ks/(m/2); r0, md0 = r.clone(), md.clone(); SN = SN.reshape(B*Z, -1); ro = torch.arange(B*Z, device=dev); rep = lambda v: v[:, None].repeat(1, Z).reshape(-1)
        tk = lambda e_: at(SN, (((md-md0)*r0)[..., None]+(ks+e_)*(r0/r)[..., None]).reshape(B*Z, m)*P8+(m//2+4)*P8, ro)
        V = tk(0.)
        gg, oo, mo = rep(sg*g), rep(off), rep(mode); J = {16: 4, 32: 6, 64: 8}[n]; T_ = al[None]*torch.stack([torch.special.chebyshev_polynomial_t(ka, z) for z in range(J)]); co = torch.zeros(B*Z, J, device=dev); co[:, 0], co[:, 1] = a2.reshape(-1).float(), b2.reshape(-1).float(); smooth = (torch.arange(Z, device=dev) < 6).repeat(B)
        dV = None
        for it, s in enumerate((2., 1.7, 1.4, 1.2, 1., max(sig, .8), max(sig, .6), max(sig, .5), sig, sig, sig)):
            if it >= 5:      # the clock is freed as well: a small shift and a small change of rate
                V = tk(0.); dV = (tk(.05)-tk(-.05))*10*smooth[:, None]
            base = V*gg[:, None]+oo[:, None]; u = base+co@T_; rr, _ = post(u, s); w = ((rr-u).abs() < 3*s).float(); W = w.sum(1).clamp(min=4)
            if (mo == 2).any(): mu, mr = (base*w).sum(1)/W, ((rr-co@T_)*w).sum(1)/W; du = (base-mu[:, None])*w; a = ((du*(rr-co@T_-mr[:, None])*w).sum(1)/((du*du).sum(1)+1e-3)).clamp(.93, 1.07); a = torch.where(mo == 2, a, 1.); gg = gg*a; oo = oo*a+torch.where(mo == 2, mr-mu*a, 0.); base = V*gg[:, None]+oo[:, None]
            dd = torch.zeros_like(V) if dV is None else dV*gg[:, None]; D = torch.cat([T_.expand(B*Z, -1, -1), torch.ones(B*Z, 1, m, device=dev), dd[:, None], (dd*ka)[:, None]], 1); M_ = torch.einsum("bk,bik,bjk->bij", w, D, D); rg = torch.tensor([.12]*(J+1)+[400.]*2, device=dev)*max(s, .3)**2/.09*.3; M_ = M_+torch.diag(rg); fr = torch.ones(B*Z, J+3, device=dev); fr[~smooth, :J] = 0; fr[mo == 0, J] = 0      # numbers that are held at nought
            M_ = M_*fr[:, :, None]*fr[:, None]+torch.diag_embed(1-fr); q = torch.linalg.solve(M_, (torch.einsum("bk,bik->bi", w*(rr-base), D)*fr)[..., None])[..., 0]; co = q[:, :J]; oo = oo+q[:, J]
            if dV is not None: h0, h1 = q[:, J+1].view(B, Z).double().clamp(-.05, .05), q[:, J+2].view(B, Z).double().clamp(-.05, .05); md = md+h0/r; r = r/(1+h1/(m/2))
        V = tk(0.); cm = V*gg[:, None]+oo[:, None]+co@T_; i, s, (L, a, z) = score(cm, sig); ps = torch.arange(m, device=dev); inn = (ps >= a[:, None]) & (ps < z[:, None]) & (i < K); nn = inn.sum(1).clamp(min=1); ph = 2*math.pi*cm; cs, si = (torch.cos(ph)*inn).sum(1)/nn, (torch.sin(ph)*inn).sum(1)/nn; Cc = torch.where(mo == 0, cs, torch.sqrt(cs**2+si**2))
        w = (L+1.44*nn*Cc.clamp(min=0)**2).view(B, Z).argmax(1); w5 = w+Z*torch.arange(B, device=dev); e_ = torch.arange(B, device=dev)
        rnd = torch.rand((B, orders, m), device=dev)+(~inn[w5])[:, None]*10.; ix = rnd.argsort(-1); sh = cm[w5][:, None].expand(-1, orders, -1).gather(2, ix); sc = score(sh.reshape(-1, m), sig)[1].view(B, orders, m); lo = torch.where(ps < nn[w5][:, None, None], sc, torch.zeros_like(sc)).sum(-1).max(1).values      # the same values in 8 random orders
        rd = S_[i[w5]].to(torch.uint8).cpu().numpy(); Rw = r[e_, w]; vals = torch.stack([Rw, md[e_, w]+ks[a[w5]]/Rw, nn[w5].double(), L[w5].double(), Cc[w5].double(), lo.double(), gg[w5].double(), oo[w5].double(), a[w5].double(), z[w5].double(), (w // 6).double(), mode.double()], 1).cpu().numpy(); cmc = cm[w5].cpu().numpy()
        for q_, i_ in enumerate(ii):
            f = vals[q_]; x0, x1 = int(f[8]), int(f[9]); res[i_] = dict(row=int(C[i_, 0]), R=round(float(f[0]), 3), t=round(float(f[1]), 5), n=int(f[2]), L=round(float(f[3]), 1), C=round(float(f[4]), 3), O=round(float(f[3]-f[5]), 1), gain=round(float(f[6]), 4), off=round(float(f[7]), 2), way=int(f[10]), mode=int(f[11]), text=bytes(rd[q_][x0:x1]).decode("latin1").strip("\x80"), gate=round(float(C[i_, 8]), 1), miss=round(float(np.sqrt(((cmc[q_][x0:x1]-rd[q_][x0:x1])**2).mean())), 3))
    return res
def audio(path, start=0, dur=None, sr=None, ch=None):
    """channels x samples in steps of a byte. Raw 16-bit clips need sr and ch"""
    pre = ["-f", "s16le", "-ar", str(sr), "-ac", str(ch)] if str(path).endswith(".s16") else []
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(start)]+(["-t", str(dur)] if dur else [])+pre+["-i", str(path), "-map", "0:a:0", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    c = ch or int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", str(path)], capture_output=True, text=True).stdout.split()[0].strip(",")); return np.frombuffer(b[:len(b)//(4*c)*4*c], "<f4").reshape(-1, c).T*128.
def undo_opus(x):
    """puts back the lowest pitches that the Opus encoder takes out (two equal stages of 3 Hz), under 0.4 Hz only in part"""
    F = np.fft.rfft(x); f = np.arange(F.shape[-1])*SR/x.shape[-1]; return np.fft.irfft(F*(1+(3*4/(2*np.pi))/(1j*np.maximum(f, .4)))**2, x.shape[-1])
def search(x, sig, both, top=2):
    """x: waves (rows), equal length. The graphics card is shared: if memory runs out, the rows are done in two halves"""
    try:
        X, C = gate(torch.tensor(np.asarray(x, np.float32), device=dev), torch.tensor(both, device=dev), top); r = refine(X, x.shape[1], extent(X, x.shape[1], C), sig) if len(C) else []; ok = True
    except torch.OutOfMemoryError: ok = False
    if ok: return r
    X = C = None; torch.cuda.empty_cache()
    if len(x) == 1: raise RuntimeError("no memory for one row")
    h = len(x)//2; a = search(x[:h], sig, both[:h], top); b = search(x[h:], sig, both[h:], top); return a+[dict(d, row=d["row"]+h) for d in b]
