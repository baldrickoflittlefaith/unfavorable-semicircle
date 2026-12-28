"""engine.py : the first sieve of part 2 and 3 of CHECKS.txt, on the graphics card. Pieces of the pauses against a long sound at every speed from 1/8 to 8, both directions."""
from common import *
import torch
dev = "cuda"; RS = 16000; torch.cuda.set_per_process_memory_fraction(.2); torch.backends.cuda.cufft_plan_cache.max_size = 24
SIDE = dict(right=dict(c=1, lo=20., hi=330., tilt=True, T=.37, step=.006, R0=5760), left=dict(c=0, lo=280., hi=720., tilt=False, T=.37, step=.0035, R0=12800))
def reserve(mb=1500):
    "takes a small share of the shared card once and keeps it"
    import time
    while True:
        try: a = torch.empty(mb << 20, dtype=torch.uint8, device=dev); del a; return
        except RuntimeError: time.sleep(3)
reserve()
def resp(f, S):
    f = np.asarray(f, float) if not torch.is_tensor(f) else f; a = 1/(1+(S["lo"]/(f+1e-6))**8)/(1+(f/S["hi"])**12); return a*(f/S["hi"]) if S["tilt"] else a
def filt(x, S, r=SR): n = len(x); return np.fft.irfft(np.fft.rfft(x)*resp(np.fft.rfftfreq(n, 1/r), S), n)
SIDE["pulse"] = dict(c=1, lo=20., hi=330., tilt=True, T=.22, step=.01, R0=5760)
def pieces(X, S, side, which=None, decoy=1, seed=5):
    "X: 48,000 a second, the stretch that holds the pauses, PAUSES counted from its start. Returns [name, samples at 48,000, already weighted], decoys last"
    n = int(S["T"]*SR); o = []; rng = np.random.default_rng(seed)
    if side == "pulse":
        w = np.load(W+"pulse.npy"); from scipy.signal import resample_poly; v = resample_poly(w, 48, 1); v = filt(np.r_[np.zeros(4800), v, np.zeros(4800)], S); i = len(v)//2-n//2; z = v[i:i+n]; F = np.fft.rfft(z)
        return [("pulse", 0, z)]+[(f"decoy{j+1}", 0, np.fft.irfft(np.abs(F)*np.exp(2j*np.pi*rng.random(len(F))), n)) for j in range(decoy)]
    if side == "right": P = [(1, PAUSES[1][0]+1500), (3, PAUSES[3][0]+3170)]
    else: P = [(k, (p+q)//2-n//2) for k, (p, q) in enumerate(PAUSES)]
    if which is not None: P = [P[i] for i in which]
    for k, a in P:
        p, q = PAUSES[k]; a = min(a, q-n-300); v = X[p-400:q+400]*np.hanning(2*400+1)[np.minimum(np.minimum(np.arange(q-p+800), np.arange(q-p+800)[::-1]), 400)]; v = np.r_[np.zeros(4800), v, np.zeros(4800)]; w = filt(v, S); i = a-p+400+4800; o.append((f"pause{k+1}", a, w[i:i+n]))
    for j in range(decoy):
        z = o[j % len(P)][2]; F = np.fft.rfft(z); o.append((f"decoy{j+1}", 0, np.fft.irfft(np.abs(F)*np.exp(2j*np.pi*rng.random(len(F))), n)))
    return o
def speeds(S, k): n = int(np.ceil(np.log(2)/S["step"])); return 2.**(k-3)*np.exp(np.arange(n)*np.log(2)/n)
def down(x, r0, r1):
    "x (GPU) from r0 to r1 samples a second, by cutting its spectrum"
    n = x.shape[-1]; m = int(round(n*r1/r0)); F = torch.fft.rfft(x)[..., :m//2+1]; return torch.fft.irfft(F, m)*(m/n)
NICE = sorted({2**a*3**b for a in range(5, 16) for b in range(2) if 2**a*3**b <= 32768})
def sieve(*a, **k):
    "waits if others have filled the card"
    import time
    for w in range(700):
        try: return sieve_(*a, **k)
        except RuntimeError as e:
            (CACHE.clear(), torch.cuda.empty_cache()) if 'cuFFT' in repr(e) or w > 5 else None
            if w % 40 == 39: print('card:', repr(e)[:150], flush=True)
        time.sleep(5)
    raise SystemExit('no room on the card')
CACHE = {}
def clean(y, r, fc):
    "takes away everything far under the band before the sound is cut into blocks: strong low tones would spill into the band at the cuts"
    F = torch.fft.rfft(y-y.mean()); f = torch.fft.rfftfreq(len(y), 1/r, device=dev); return torch.fft.irfft(F/(1+(fc/(f+1e-9))**8), len(y))
def plan(S, pcs, k, r, N, G=6):
    "the pieces at every speed of an octave, as spectra; kept, because every file needs the same"
    key = (id(pcs), k, r, N)
    if key in CACHE: return CACHE[key]
    p48 = torch.tensor(np.array([p[2] for p in pcs]), device=dev, dtype=torch.float32); fr = torch.fft.rfftfreq(N, 1/r, device=dev); sp = speeds(S, k); o = []; M = int(S["T"]*r*2**(k-2))+2; hop = N-3*M
    for g0 in range(0, len(sp), G):
        g = sp[g0:g0+G]; i0 = max(1, int(S["lo"]*.6/g[-1]/r*N)); i1 = min(N//2, int(S["hi"]*1.2/g[0]/r*N)+1); Nout = next(z for z in NICE if z >= 1.1*(i1-i0) or z == NICE[-1]); ra = Nout/N; H = []; K = []; E = []; n_ = []; m_ = []
        for s in g:
            n = int(S["T"]*r*s); t = torch.arange(n, device=dev)/(r*s)*SR; i = t.long().clamp(max=p48.shape[1]-2); w = t-i; q = p48[:, i]*(1-w)+p48[:, i+1]*w; q = q-q.mean(1, keepdim=True); q = torch.cat([q, q.flip(1)])
            h = resp(fr[i0:i1]*s, S).float(); H.append(h); K.append(torch.fft.rfft(q, N)[:, i0:i1].conj()*h); E.append((q**2).sum(1)); n_.append(n); m_.append(max(1, int(round(n*ra))))
        o0 = int(M*ra); o1 = int((M+hop)*ra); o.append((g, i0, i1, Nout, ra, torch.stack(H), torch.stack(K), torch.stack(E), torch.tensor(n_, device=dev, dtype=torch.float32), torch.arange(o0, o1, device=dev)[None]+torch.tensor(m_, device=dev)[:, None], o0, o1))
    if torch.cuda.memory_allocated() < 1.5e9: CACHE[key] = o   # the rest is made anew each time
    return o
def sieve_(x, r0, S, pcs, N=32768, B=16, octs=range(6), floor=1e-7, keep=.5, base=0.):
    "x: 1-D. Returns hits (likeness, place in s, speed, piece; pieces turned round are counted after the others) of the best of every batch, speed and piece at or over keep, and the best of every piece. The likeness is the envelope: any phase of the tones"
    want = next((k*30*int(r0) for k in (1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 20, 24, 30, 32) if k*30*int(r0) >= len(x)), len(x)); x = torch.tensor(np.r_[x, np.zeros(want-len(x), 'f4')].astype('f4'), device=dev); T = S["T"]; hits = []; top = {}; x_, rx = x, r0
    for k in octs:
        r = min(S["R0"]/2**k, r0); y = down(x_, rx, r) if r < rx*.999 else x_; x_, rx = y, r; M = int(T*r*2**(k-2))+2; L = len(y)
        if L < 64: continue
        hop = N-3*M; y = clean(y, r, S["lo"]*.6/2**(k-2)); y = torch.nn.functional.pad(y, (M, N+M)); st = torch.arange(0, L, hop); PL = plan(S, pcs, k, r, N)
        for b0 in range(0, len(st), B):
            s0 = st[b0:b0+B]; Y = torch.stack([y[a:a+N] for a in s0.tolist()])
            if float(Y.abs().max()) < 1e-5: continue
            Fy = torch.fft.rfft(Y); vs = [[], [], []]; js = [[], [], []]
            for g, i0, i1, Nout, ra, H, K, E, n_, ix, o0, o1 in PL:
                F = Fy[:, None, i0:i1]; a = torch.fft.ifft(F*H, Nout); p2 = (a.real**2+a.imag**2)*(2*ra); cs = torch.nn.functional.pad(torch.cumsum(p2.double(), 2), (1, 0))
                e = (cs.gather(2, ix[None].expand(len(s0), -1, -1).clamp(max=Nout))-cs[..., o0:o1]).float(); f = torch.clamp(floor*p2.sum(2).mean(0)/N*n_, min=1e-11*n_)[None, :, None]
                num = torch.fft.ifft(F[:, :, None]*K, Nout)[..., o0:o1].abs()*(2*ra); c = num/torch.sqrt((e+f)[:, :, None]*E[None, :, :, None]); c = torch.where((e > 3*f)[:, :, None], c, 0.); c = torch.where(c > 1.1, .5, c); v, j = c.max(-1); v, u = v.topk(min(3, len(s0)), 0); j = j.gather(0, u)/ra
                for q_ in range(3): vs[q_].append(v[min(q_, len(v)-1)]); js[q_].append(torch.stack([u[min(q_, len(v)-1)].float(), j[min(q_, len(v)-1)]], 1))
            vs = torch.cat([torch.cat(z) for z in vs]).cpu().numpy(); js = torch.cat([torch.cat(z) for z in js]).cpu().numpy(); rt = np.tile(speeds(S, k), 3)
            for a_, z in zip(*np.nonzero(vs >= keep)): hits.append((float(vs[a_, z]), base+(int(s0[int(js[a_, 0, z])])+float(js[a_, 1, z]))/r, float(rt[a_]), int(z)))
            for z in range(vs.shape[1]):
                a_ = int(vs[:, z].argmax())
                if vs[a_, z] > top.get(z, (0,))[0]: top[z] = (float(vs[a_, z]), base+(int(s0[int(js[a_, 0, z])])+float(js[a_, 1, z]))/r, float(rt[a_]))
    # the envelope can pass 1 beside a loud onset; the best hits (at most 50 different ones for each piece and direction) are therefore measured again as plain likeness, and only these are returned
    o = []; nP = len(pcs); new = {}; HA = np.array(hits).reshape(-1, 4)
    for z in np.unique(HA[:, 3]):
        a = HA[HA[:, 3] == z]; a = a[np.argsort(-a[:, 0], kind="stable")][:20000]; l = np.log(a[:, 2])
        for _ in range(50):
            if not len(a): break
            q = a[0]; o.append((float(q[0]), float(q[1]), float(q[2]), int(z))); k = (np.abs(l-l[0]) >= 2.5*S["step"]) | (np.abs(a[:, 1]-q[1]) >= T*a[:, 2]); k[0] = False; a = a[k]; l = l[k]
    out = []
    for v, tt, s, z in o:
        a0 = tt-base; m0 = .5*T*s; i = int(max(0, (a0-m0)*r0)); u = x[i:int((a0+T*s+m0)*r0)].cpu().numpy().astype(float)
        if len(u) < T*s*r0*.9: continue
        k_ = max(2, int(.3*T*s*r0)); u = u-u.mean(); ramp = .5-.5*np.cos(np.pi*np.arange(k_)/k_); u[:k_] *= ramp; u[-k_:] *= ramp[::-1]; pad = len(u)//4; u = np.r_[np.zeros(pad), u, np.zeros(pad)]
        r1 = min(r0, 6*S["hi"]/s); m = int(round(len(u)*r1/r0)); r1 = r0*m/len(u); F = np.fft.rfft(u)[:m//2+1]; y = np.fft.irfft(F*resp(np.fft.rfftfreq(m, 1/r1)[:len(F)]*s, S), m); n = int(T*s*r1); q = np.interp(np.arange(n)/(r1*s)*SR, np.arange(len(pcs[z % nP][2])), pcs[z % nP][2]); q = q-q.mean(); q = q[::-1] if z >= nP else q
        if len(y) <= n: continue
        c = np.abs(np.correlate(y, q, "valid")); cs = np.r_[0, np.cumsum(y**2)]; e = cs[n:]-cs[:-n]; c = c/np.sqrt((e+1e-7*n*(y**2).mean()+1e-16)*(q@q)); j = int(c.argmax()); out.append((float(c[j]), max(0., base+i/r0+j/r1-pad/r0), s, z))
        if c[j] > new.get(z, (0,))[0]: new[z] = out[-1][:3]
    for z in top:
        if top[z][0] >= keep: top[z] = new.get(z, (keep, 0., 0.))
    out.sort(reverse=True); return out, top
def label(z, pcs): return pcs[z % len(pcs)][0]+(" backwards" if z >= len(pcs) else " forwards")
def windows(X, S, side):
    "the pieces for the second look: (name, sample of LOCK where it starts, weighted sound at 48,000)"
    o = []
    for k, (p, q) in enumerate(PAUSES):
        v = np.r_[np.zeros(4800), X[p-400:q+400]*np.minimum(1, np.minimum(np.arange(q-p+800), np.arange(q-p+800)[::-1])/400), np.zeros(4800)]; w = filt(v, S)[5200:5200+q-p]; n = int(S["T"]*SR)
        if side == "left": o.append((k, p+200, w[200:q-p-200]))
        else: o += [(k, p+a, w[a:a+n]) for a in range(300, q-p-n-300, 5920)]
    return o
def cut(f, ch, place, s, reach):
    "a stretch of the source around a hit, slowly sampled; its rate and its start in s"
    a = max(0, place-reach*s); b = place+reach*s; return a, b
def refine(src, r0, S, win, place, s, rev, base=0., span=.008, fine=.0004):
    "coarse steps first (0.2%, 0.1% on the left); fine ones only if two pauses reach 0.4 there"
    b = refine_(src.copy(), r0, S, win, place, s, rev, base, span, .001 if S["lo"] > 100 else .002)
    if b is None or b[0] < .4: return b
    f = refine_(src.copy(), r0, S, win, place, b[1], rev, base, .0016, fine); return f if f and f[0] >= b[0] else b
def refine_(src, r0, S, win, place, s, rev, base, span, fine):
    """second look. src: 1-D numpy at r0, starting at base s. For every speed near s: every window's best likeness within the stretch. Returns the speed with the highest second-best pause, and (pause, likeness, source place in s of the window's first heard sample) for the best window of each pause"""
    src = src-src.mean(); k_ = max(2, len(src)//50); ramp = .5-.5*np.cos(np.pi*np.arange(k_)/k_); src[:k_] *= ramp; src[-k_:] *= ramp[::-1]; hi = S["hi"]; R = 6*hi; r1 = min(r0, 6*hi/s); m = int(round(len(src)*r1/r0)); F = np.fft.rfft(src)[:m//2+1]; r1 = r0*m/len(src); f = np.fft.rfftfreq(m, 1/r1)[:len(F)]; best = None
    for sp in s*np.exp(np.arange(-span, span+fine/2, fine)):
        z = np.fft.irfft(F*resp(f/sp**0*sp, S), m); rh = r1*sp   # heard rate
        if rev: z = z[::-1]
        cs = np.r_[0, np.cumsum(z**2)]; o = {}; M = 1 << int(np.ceil(np.log2(m+rh*1.3))); Z = np.fft.rfft(z, M)
        for k, a, w in win:
            n = int(len(w)/SR*rh)
            if n >= m: continue
            q = np.interp(np.arange(n)/rh*SR, np.arange(len(w)), w); c = np.fft.irfft(Z*np.conj(np.fft.rfft(q, M)), M)[:m-n+1]; e = cs[n:]-cs[:-n]; c = np.abs(c)/np.sqrt((np.maximum(e, 0)+1e-7*n*(z**2).mean()+1e-16)*(q@q)); j = int(c.argmax())
            if c[j] > o.get(k, (0,))[0]: o[k] = (float(c[j]), base+((m-1-j) if rev else j)/r1, a)
        v = sorted((x[0] for x in o.values()), reverse=True)
        if len(v) > 1 and (best is None or v[1] > best[0]): best = (v[1], float(sp), o)
    return best
def store(f, c, r=RS):
    "one side of a long file as a float32 file in the scratch folder, opened without filling the memory"
    import hashlib; p = W+"src_"+hashlib.md5(f"{f}{c}{r}".encode()).hexdigest()[:12]+".f32"
    if not os.path.exists(p): subprocess.run(["nice", "ffmpeg", "-y", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-af", f"pan=mono|c0=c{c}", "-ar", str(r), "-f", "f32le", p], check=True)
    return np.memmap(p, "f4", "r")
def ranked(h, nP, S, side):
    "hits (likeness, place, speed, piece, side of the source, direction), those first that a second piece confirms at the same speed nearby; one entry a place, three a speed, 30 in all"
    if not h: return []
    A = np.array([(v, t, np.log(s), z, c, r) for v, t, s, z, c, r in h]); far = 8. if side == "left" else 9.; o = []
    A = A[np.argsort(-A[:, 0])][:3000]; sc = A[:, 0].copy()
    for i, a in enumerate(A): m = (A[:, 3] != a[3]) & (A[:, 4] == a[4]) & (A[:, 5] == a[5]) & (np.abs(A[:, 2]-a[2]) < 2.1*S["step"]) & (np.abs(A[:, 1]-a[1]) < far*np.exp(a[2])); sc[i] += A[m, 0].max() if m.any() else 0
    for i in np.argsort(-sc):
        v, t, l, z, c, r = A[i]; near = [abs(t-q[1]) for q in o if abs(l-np.log(q[2])) < .01 and q[5] == r and q[4] == c]
        if near and (min(near) < far*np.exp(l) or len(near) >= 3): continue
        o.append((v, t, float(np.exp(l)), int(z), int(c), int(r)))
        if len(o) >= 30: break
    return o
