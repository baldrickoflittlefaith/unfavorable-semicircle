"""core.py : steps A and B of CHECKS.txt. Used by the other programs."""
import subprocess, numpy as np, torch, os
from math import log, pi
import threading
def _guard():      # stop at 2.9 GB of memory and swap
    while True:
        m = sum(int(l.split()[1]) for l in open("/proc/self/status") if l.startswith(("VmRSS", "VmSwap")))
        if m > 2.9e6: print("stopped: over 2.9 GB of memory", flush=True); os._exit(3)
        threading.Event().wait(1)
threading.Thread(target=_guard, daemon=True).start()
dev = "cuda"; torch.set_grad_enabled(False)
import time
while True:      # the card is shared: wait for memory
    try:
        if torch.cuda.mem_get_info()[0] > .8e9: break
    except Exception: pass
    time.sleep(10)
Z = np.load(os.environ.get("QT_TABLES", "letters.npz"))
SY = torch.tensor(Z["sy"], device=dev, dtype=torch.float32); K = len(SY); P1 = torch.tensor(Z["p1"], device=dev, dtype=torch.float32)
P2 = torch.tensor(Z["p2"], device=dev, dtype=torch.float32)
for _i, _c in enumerate(Z["sy"]):      # runs of one character (-----) are not language: a letter may double, other characters not more often than by chance
    if not chr(int(_c)).isalpha(): P2[_i, _i] = torch.minimum(P2[_i, _i], 2*P1[_i])
P2[SY == 46, SY == 46] = .3      # three full stops are common in text
P2 = P2/P2.sum(1, keepdim=True); PB = (P2*P1[:, None]).T; PB = PB/PB.sum(1, keepdim=True)     # PB: the same English read backwards
Q = {n: (lambda q: (q-q.mean())/q.std(unbiased=False)/n)(torch.tensor(Z["q%d" % n], device=dev, dtype=torch.float32)) for n in (24, 64)}
QR = {n: (float(Z["q%d" % n].mean()), float(Z["q%d" % n].std())) for n in (24, 64)}
def rates(T):
    """(R, share of windows). M = 4 R T is a whole number with small factors, so R is on a grid fine enough for the window."""
    out = []; r = 5.
    while r < 4000: out.append((r, 1 if r <= 1000 else 4)); r *= 1+1/(256 if r < 400 else 128)      # finer for the slow rates, where the known texts lie
    out += [(float(x), 8) for x in (4000, 4410, 4800, 5000, 5512.5, 6000, 6400, 7350, 8000, 9600, 10000, 11025, 12000, 12500, 14700, 16000, 18900, 20000, 22050, 24000, 25000, 30000, 32000, 37800, 40000, 44100, 48000)]
    return out
torch.backends.cuda.cufft_plan_cache[0].max_size = 40      # few transforms of fixed size, so that little of the shared card is held
OP = 3*4/(2*pi); STAGES = 2      # quot_read.py: each stage takes away 4*3/rate of itself at every sample
def undo(X, sr, opus):
    """the Opus encoder takes out the lowest pitches in two equal stages (3 Hz, a published constant); here they are put back, below 0.4 Hz only in part"""
    if not opus.any(): return X
    F = torch.fft.rfft(X[opus]); f = torch.arange(F.shape[1], device=dev)*sr/X.shape[1]; X = X.clone(); X[opus] = torch.fft.irfft(F*(1+OP/(1j*f.clamp(min=.4)))**STAGES, X.shape[1]).float(); return X
def chirp(F, T, step, M):
    """values of the wave with spectrum F (bins 1/T, cut off by the caller) at times k*step, k < M, for any step (Bluestein's method: sizes are powers of two)"""
    K = F.shape[1]; L = 1 << int(np.ceil(np.log2(M+K))); j = torch.arange(max(M, K), device=dev, dtype=torch.float64); ph = torch.remainder(j*j*(step/T/2), 1.)*2*pi; c = torch.polar(torch.ones_like(ph), ph).to(torch.complex64)
    h = torch.zeros(L, dtype=torch.complex64, device=dev); h[:M] = c[:M].conj(); h[L-K+1:] = c[1:K].conj().flip(0); y = torch.fft.ifft(torch.fft.fft(F*c[:K], L)*torch.fft.fft(h)); return (y[:, :M]*c[:M]).real
LOOSE = os.environ.get("QT_LOOSE") or None      # None: the first survey; all: low values may stand together, as in "gold..."; rest: only the windows that the first survey left out
def best(L, N, keep):
    """the KEEP windows whose sorted values are most like those of English; few low values and seldom two together"""
    z = torch.cat(L, 1); w = z[..., 4:]*z[..., 1:2]; s = w.sort(-1).values; m = s.mean(-1, keepdim=True); sd = s.std(-1, unbiased=False)+1e-12; like = ((s-m)@Q[N])/sd; q0, q1 = QR[N]
    lo = w < (m[..., 0]+(72-q0)/q1*sd)[..., None]; k = lo.sum(-1); adj = (lo[..., 1:] & lo[..., :-1]).sum(-1); old = (k >= .04*N) & (k <= .36*N) & (adj <= .45*k); ok = (k >= .04*N) & (k <= .5*N) & (adj <= .8*k); z[..., 0] = torch.where({None: old, "all": ok, "rest": ok & ~old}[LOOSE], like, torch.zeros_like(like))
    v, i = z[..., 0].topk(min(keep, z.shape[1]), 1); return z.gather(1, i[..., None].expand(-1, -1, z.shape[2]))
def stepA(X, sr, keep=100):
    """X: sides x samples. Returns for each window length and octave of rate, per side: likeness, sign, rate, time of the first value, the values."""
    B, n = X.shape; acc = {}; sets = [(None, 1., 1000., [0.], n/sr), (None, 1000., 4000., [3., 11., 19., 27.], 2.), (None, 4000., 1e9, [4., 12., 20., 28.], 1.)]
    for _, r0, r1, st, T in sets:
        if LOOSE == "rest" and r0 >= 1000: continue      # second pass: up to 1,000 a second, windows of 64 only
        m = int(round(T*sr)); P_ = torch.cat([X[:, int(t*sr):int(t*sr)+m] for t in st]); F = torch.fft.rfft(P_-P_.mean(1, keepdim=True)); st_ = torch.tensor(st, device=dev)
        for R, _ in rates(T):
            if not r0 <= R < r1 or R > sr*1.151 or R*T < 24: continue
            PH = 8 if R < 400 else 4; W0 = int(R*T); G = F[:, :min(int(R/2*T), F.shape[1]-1)+1].clone(); G[:, 0] = 0; y = chirp(G, T, 1/R/PH, W0*PH).view(len(st), B, W0, PH).permute(1, 0, 3, 2).reshape(B, len(st)*PH, W0)
            for N in (64, 24):
                if (N == 24 and (R > 1000 or LOOSE == "rest")) or W0 < N: continue
                hop = N//2; w = y.unfold(2, N, hop); W = w.shape[2]; Q_ = w.shape[1]*W; d = w-w.mean(-1, keepdim=True); d2 = d*d; v2 = d2.mean(-1)+1e-20; sk = (d2*d).mean(-1)/v2**1.5; ku = (d2*d2).mean(-1)/v2**2
                # two groups of heights, one of them small: kurtosis less skewness squared is 1 for two points, 3 for ordinary noise
                tw = torch.where((sk.abs() > .7) & (sk.abs() < 3.6), ku-sk*sk, torch.full_like(ku, 99.)).reshape(B, -1); v, i = tw.topk(min(64, Q_), 1, largest=False)
                c = w.reshape(B, Q_, N).gather(1, i[..., None].expand(-1, -1, N)); sg = -torch.sign(sk.reshape(B, -1).gather(1, i)); sg = torch.where(sg == 0, 1., sg); row = i//W; t0 = ((i % W)*hop+(row % PH)/PH)/R+st_[row//PH]
                z = torch.stack([v, sg, torch.full_like(v, R), t0], -1); L = acc.setdefault((N, int(np.floor(np.log2(R/5)))), []); L.append(torch.cat([z, c], -1))
                if len(L) == 12: L[:] = [best(L, N, keep)]
    return {k: best(L, k[0], keep) for k, L in acc.items()}
def fits(v, n0, P, iters, size=700):
    r = [fit(v[i:i+size], n0, P, iters=iters)[:3] for i in range(0, len(v), size)]; return [torch.cat(x) for x in zip(*r)]
def null(n, f):
    k = np.arange(n); H = f*np.sinc(f*(k[:, None]-k)); w, U = np.linalg.eigh(H); return torch.tensor(U[:, w < .5], device=dev, dtype=torch.float32)
def forward(u, sg, P, post=False):
    """u: W x n in units of characters; sg: W. Log likelihood with letter order P (None: no order); posterior mean and variance."""
    if P is not None and not post:      # little memory: one place after another
        ll = 0.; a = None
        for k in range(u.shape[1]):
            e = -.5*((u[:, k, None]-SY)/sg[:, None])**2-torch.log(sg)[:, None]; mx = e.amax(-1, keepdim=True); a = (P1 if a is None else a@P)*(torch.exp(e-mx)+1e-30); s = a.sum(1, keepdim=True); a = a/s; ll = ll+mx[:, 0]+torch.log(s[:, 0])
        return ll
    e = -.5*((u[..., None]-SY)/sg[:, None, None])**2-torch.log(sg)[:, None, None]; mx = e.amax(-1, keepdim=True); E = torch.exp(e-mx)+1e-30; ll = mx[..., 0].sum(1)
    if P is None:
        p = E*P1; s = p.sum(-1); L = ll+torch.log(s).sum(1)
        return (L, p/s[..., None]) if post else L
    n = u.shape[1]; a = E[:, 0]*P1; s = a.sum(1, keepdim=True); a = a/s; ll = ll+torch.log(s[:, 0]); A = [a]
    for k in range(1, n):
        a = (a@P)*E[:, k]; s = a.sum(1, keepdim=True); a = a/s; ll = ll+torch.log(s[:, 0]); A.append(a)
    if not post: return ll
    b = torch.ones_like(a); g = [None]*n; g[-1] = a
    for k in range(n-2, -1, -1):
        b = (E[:, k+1]*b)@P.T; b = b/b.sum(1, keepdim=True); q = A[k]*b; g[k] = q/q.sum(1, keepdim=True)
    return ll, torch.stack(g, 1)
ST = torch.tensor([(s, d) for s in (.94, 1., 1.06) for d in (-3., -1.5, 0., 1.5, 3.)], device=dev)
def fit(v, n0, P, f=.95, iters=10, start=None, three=False):
    """v: W x n raw values (sign already set). Returns gain in bits over the same letters without order, reading, error."""
    W, n = v.shape; s = v.sort(1).values; q0, q1 = QR[n0]; m = v.mean(1, keepdim=True); sd = v.std(1, keepdim=True)+1e-12; u0 = (v-m)/sd*q1+q0
    if start is None:
        uu = ((u0[:, None]-105)*ST[:, 0, None]+105+ST[:, 1, None]).reshape(-1, n); L = forward(uu, torch.full((len(uu),), 5., device=dev), P).view(W, -1); j = L.argmax(1); u = uu.view(W, -1, n)[torch.arange(W), j]
    else: u = start
    step = (lambda u, sg: forward3(u, sg, P3 if P is P2 else PB3)) if three else (lambda u, sg: forward(u, sg, P, True)); U = null(n, f); sg = torch.full((W,), 5., device=dev); meas = u.clone()
    for it in range(iters):
        ll, g = step(u, sg); c = g@SY; c2 = g@(SY**2); 
        # scale: least squares of the measured part on the reading, the missing part of the band left out
        pc = c-(c@U)@U.T; pm = meas-(meas@U)@U.T; one = torch.ones(n, device=dev); po = (one-(one@U)@U.T).expand(W, n)
        A11 = (pm*pm).sum(1); A12 = (pm*po).sum(1); A22 = (po*po).sum(1); b1 = (pm*pc).sum(1); b2 = (po*pc).sum(1); D = A11*A22-A12**2+1e-6
        a = (b1*A22-b2*A12)/D; b = (A11*b2-A12*b1)/D; a = a.clamp(.85, 1.18); meas = meas*a[:, None]+b[:, None]
        u = meas-(meas@U)@U.T+(c@U)@U.T; sg = torch.sqrt((((u-c)**2).mean(1)+(c2-c*c).mean(1)).clamp(.04, 100))
    ll, g = step(u, sg); l0 = forward(u, sg, None); return (ll-l0)/log(2), SY[g.argmax(-1)].to(torch.uint8), sg, u, g.amax(-1)
def tri():
    global P3, PB3
    P3 = torch.tensor(Z["p3"], device=dev)
    for i, c in enumerate(Z["sy"]):
        P3[i, i, i] = torch.minimum(P3[i, i, i], P1[i])
    P3 /= P3.sum(2, keepdim=True); J = P3*P2[:, :, None]*P1[:, None, None]; PB3 = J.permute(2, 1, 0); PB3 = PB3/(PB3.sum(2, keepdim=True)+1e-30)   # backwards: P(a | c, b)
def forward3(u, sg, P):
    """as forward, with triples: P[i, j, k] = chance of k after i, j. Returns log likelihood and the chances of each character."""
    W, n = u.shape; P2f = P2 if P is P3 else PB; e = -.5*((u[..., None]-SY)/sg[:, None, None])**2-torch.log(sg)[:, None, None]; mx = e.amax(-1, keepdim=True); E = torch.exp(e-mx)+1e-30; ll = mx[..., 0].sum(1)
    a = E[:, 0, :, None]*P1[:, None]*P2f*E[:, 1, None]; s = a.sum((1, 2), keepdim=True); a = a/s; ll = ll+torch.log(s[:, 0, 0]); A = [a]; Pt = P.permute(1, 0, 2); Pb = P.permute(1, 2, 0)
    for k in range(2, n):
        a = torch.bmm(a.permute(2, 0, 1), Pt).permute(1, 0, 2)*E[:, k, None]; s = a.sum((1, 2), keepdim=True); a = a/s; ll = ll+torch.log(s[:, 0, 0]); A.append(a)
    b = torch.ones_like(a); g = [None]*n; g[-1] = a.sum(1)
    for k in range(n-2, 0, -1):
        b = torch.bmm((b*E[:, k+1, None]).permute(1, 0, 2), Pb).permute(1, 2, 0); b = b/b.sum((1, 2), keepdim=True); q = A[k-1]*b; q = q/q.sum((1, 2), keepdim=True); g[k] = q.sum(1)
        if k == 1: g[0] = q.sum(2)
    return ll, torch.stack(g, 1)
def refine(X, sr, C, need=8.):
    """C: list of (side, rate, time of the first value, sign, window). A short text ends soon: both the window itself and a stretch longer than it are tried, and the better one is kept. All candidates of one length at once."""
    out = [[] for _ in C]; T = X.shape[1]/sr
    for n0, n in ((64, 64), (64, 192), (24, 24), (24, 48)):
        ix = [i for i, c in enumerate(C) if c[4] == n0]
        if not ix: continue
        V = []; info = []; dr = torch.cartesian_prod(1+torch.arange(-6, 7, device=dev)/(4.*n), torch.arange(-2, 3, device=dev)/16.); ng = len(dr)
        for i in ix:
            side, R, t0, sign, _ = C[i]; t0 = min(max(t0-(n-n0)/2/R, 0), max(T-(n+1)/R, 0)); mid = t0+n/2/R; r = R*dr[:, 0]; st = (mid-n/2/r+dr[:, 1]/R).clamp(min=0); V.append(pull1(X[side], sr, r, st, n, R*1.01, span=(max(mid-n/2/R*1.07-.13/R, 0), mid+n/2/R*1.07+.13/R))*sign); info.append((r, st)); 
        V = torch.cat(V); G, sg = [torch.cat(x) for x in zip(*[(a[0], a[2]) for a in (fit(V[k:k+1300], 64, P2, iters=3) for k in range(0, len(V), 1300))])]; Gb = torch.cat([fit(V[::4][k:k+1300], 64, PB, iters=3)[0] for k in range(0, len(V[::4]), 1300)])
        G = G.view(-1, ng); sg = sg.view(-1, ng); jj = (G-20*(sg > 8)).argmax(1); go = []; RR, SS = torch.stack([a[0] for a in info]).cpu(), torch.stack([a[1] for a in info]).cpu(); G, sg, jj = G.cpu(), sg.cpu(), jj.tolist(); Gb = torch.stack([Gb[torch.arange(len(V), device=dev)[::4]//ng == k].max() for k in range(len(ix))]).tolist()
        for k, i in enumerate(ix):
            j = jj[k]; e = dict(R=float(RR[k, j]), t=float(SS[k, j]), n=n, pf=float(G[k, j]), pb=Gb[k], sg=float(sg[k, j])); out[i].append(e)
            if e["pf"]-e["pb"] >= need: go.append((e, k*ng+j))
        for z in range(0, len(go), 16):
            g = go[z:z+16]; vv = V[[x[1] for x in g]]; a = fit(vv, 64, P2, three=True, iters=6); b = fit(vv, 64, PB, three=True, iters=6)
            for k, (e, _) in enumerate(g): e.update(fwd=float(a[0][k]), back=float(b[0][k]), sg=float(a[2][k]), sb=float(b[2][k]), text=text(a[1][k]), sure=float((a[4][k] > .8).float().mean()))
    return [max(a, key=lambda e: (e["fwd"]-e["back"] if "fwd" in e else e["pf"]-e["pb"]-500)/e["n"]**.5-100*(e["sg"] > 6)) for a in out]
def read(x, sr, R, t0, sign, n=256, f=.95, rounds=3):
    """careful reading of one place: rate and starting place narrowed in ROUNDS steps, then triples. n characters from t0."""
    n = int(min(n, (len(x)/sr-t0)*R-1)); mid = t0+n/2/R; best = (R, 0.); dr, dp = 1/(4.*n), 1/16.
    for _ in range(rounds):
        g = torch.cartesian_prod(best[0]*(1+dr*torch.arange(-4, 5, device=dev)), best[1]+dp*torch.arange(-3, 4, device=dev)); st = mid-n/2/g[:, 0]+g[:, 1]/R; v = pull1(x, sr, g[:, 0], st, n, R*1.01)*sign
        G, _, sg, _, _ = fit(v, 64, P2, f=f, iters=6); j = (G-20*(sg > 8)-n*torch.log2(sg)).argmax(); best = (float(g[j, 0]), float(g[j, 1])); dr /= 4; dp /= 4
    vv = v[j:j+1]; a = fit(vv, 64, P2, f=f, three=True, iters=15); b = fit(vv, 64, PB, f=f, three=True, iters=15); return dict(R=best[0], t=float(st[j]), n=n, fwd=float(a[0]), back=float(b[0]), sg=float(a[2]), text=text(a[1][0]), sure=float((a[4] > .8).float().mean()))
def pull1(x, sr, R, t0, n, band, edge=30, span=None):
    """values of wave x at n places, for many rates and starts near one place: a short piece round it, cut off above band/2, on a fine grid with straight lines between. Sizes are powers of two."""
    a, b = span or (float(t0.min()), float((t0+n/R).max())); lo = a-edge/band; need = b+edge/band-lo; Lx = 1 << int(np.ceil(np.log2(need*sr+2))); a = int(np.floor(lo*sr)); p = torch.zeros(Lx, device=dev); s0 = max(a, 0); s1 = min(a+Lx, len(x))
    if s1 > s0: q = x[s0:s1]; p[s0-a:s1-a] = q-q.mean()
    e = max(int(edge/band*sr*.7), 1); r = .5-.5*torch.cos(pi*(torch.arange(e, device=dev)+.5)/e); p[:e] *= r; p[-e:] *= r.flip(0)
    G = torch.fft.rfft(p); Lo = 1 << max(int(np.ceil(np.log2(32*band/sr*Lx))), 6); km = min(int(band/2*Lx/sr), Lx//2-1, Lo//2-1); H = torch.zeros(Lo//2+1, dtype=G.dtype, device=dev); H[1:km+1] = G[1:km+1]; y = torch.fft.irfft(H, Lo)
    pos = ((t0[:, None]+torch.arange(n, device=dev)/R[:, None]).double()-a/sr)*sr*Lo/Lx; i = pos.floor().long(); fr = (pos-i).float(); return y[i.clamp(0, Lo-1)]*(1-fr)+y[(i+1).clamp(0, Lo-1)]*fr
def text(r): return "".join(chr(c) if 32 <= c < 127 else {10: "\\n", 13: "\\r", 9: "\\t"}.get(c, "?") for c in r.tolist())
def audio(f, ch, sr, start=0, dur=None):
    p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(start)]+(["-t", str(dur)] if dur else [])+["-i", str(f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(p[:len(p)//(4*ch)*4*ch], "<f4").reshape(-1, ch).T
