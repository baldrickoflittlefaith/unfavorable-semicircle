"""Shared: reading the soundtracks, and test 1 (the wave) on a graphics card. numpy, scipy, torch, ffmpeg."""
import os, sys, glob, subprocess, numpy as np, torch
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(os.path.dirname(H)); W = os.environ.get("WORK", os.path.join(P, "work", "brother-crimp"))
SR = 44100; G = torch.device("cuda" if torch.cuda.is_available() else "cpu")
if G.type == "cuda": torch.backends.cuda.cufft_plan_cache[0].max_size = 4; torch.cuda.set_per_process_memory_fraction(.45)
SC = P + "/one-offs/second-channel/"; Y2 = P + "/archive-org/unfavorablesemicircle_201912/youtube2/"


def path(name):
    """Name -> file. 'SNB 2' = ⊕BROTHER 2, 'BELT 2' = ⊕BELT 2, 'BRO 0' = second-channel ♐BROTHER 0, 'CLEAN 0', and one-off names."""
    s, _, n = name.partition(" ")
    pats = {"SNB": f"{P}/stabilitory-newing-BROTHER/* BROTHER {n}-*.webm", "BELT": f"{P}/stabilitory-newing-BELT/*BELT {n}.mp4", "BRO": f"{Y2}*BROTHER {n}-*.webm"}
    for g in [pats[s]] if s in pats else [f"{SC}*{glob.escape(name)}[-.]*webm", f"{SC}*{glob.escape(name)}[-.]*", f"{Y2}*{glob.escape(name)}-*.webm", f"{Y2}*{glob.escape(name)}-*", f"{P}/one-offs/first-channel/*{glob.escape(name)}-*"]:
        f = sorted(glob.glob(g))
        if f: return f[0]
    raise SystemExit("no file for " + name)


def read(name, start=0, secs=None, sr=SR):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(start), "-i", path(name), *(["-t", str(secs)] if secs else []), "-map", "0:a:0", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(b[:len(b)//8*8], np.float32).reshape(-1, 2).copy()


def sounding(x, sr=SR, most=None, gap=.5):
    """Only the parts with sound (silences over 0.4 s cut to 0.5 s of nothing). Returns the sound and [(start in the result, start in the original, length)] in seconds."""
    n = sr//10; m = len(x)//n; on = x[:m*n].reshape(m, n, -1).std(1).max(1) > 1e-3; on = np.convolve(on, np.ones(5), "same") > 0; e = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0])).reshape(-1, 2); out, mp, t = [], [], 0.
    for a, b in e:
        if most: b = min(b, a+int((most-sum(z[2] for z in mp))*10+.5))
        if b <= a: break
        out += [x[a*n:b*n], np.zeros((int(gap*sr), x.shape[1]), np.float32)]; mp.append((t, a*n/sr, (b-a)*n/sr)); t += (b-a)*n/sr+gap
    return np.concatenate(out), mp


def there(mp, t):
    """Place in the joined sound -> place in the original."""
    for a, b, l in mp[::-1]:
        if t >= a: return b+t-a
    return t


def fast(n):
    """Next even length made of 2, 3, 5, 7."""
    n = int(n)+(int(n) & 1)
    while True:
        m = n
        for p in (2, 3, 5, 7):
            while m % p == 0: m //= p
        if m == 1: return n
        n += 2


class Wave:
    """B: slower sound (samples, channels) with pieces taken at times ts. A: sound to be slowed q times. top: highest pitch compared in B, topA: in A (Hz)."""
    def __init__(s, B, A, ts, top=2300., topA=17500., dmin=.25, waves=400, chB=(0, 1), chA=(0, 1)):
        s.top, s.topA, s.dmin, s.waves = top, topA, dmin, waves; s.ts = [(c, t) for c in chB for t in ts]; s.lenA = len(A)/SR; s.lenB = len(B)/SR; s.chA = chA
        s.YA = torch.fft.rfft(torch.tensor(A[:, list(chA)].T.copy(), device=G), dim=1)
        n = len(B); Z = torch.fft.rfft(torch.tensor(B[:, list(chB)].T.copy(), device=G), dim=1); s.fB = SR/n; e = (Z.abs()**2).double().sum(0); w = max(3, int(40/s.fB)); c = torch.cat([torch.zeros(1, device=G, dtype=torch.float64), e.cumsum(0)]); i = torch.arange(len(e), device=G); lo, hi = (i-w).clamp(min=0), (i+w+1).clamp(max=len(e)); g = (c[hi]-c[lo])/(hi-lo); s.gain = (1/torch.sqrt(g+1e-3*g[:int(top/s.fB)].max())).float()      # equaliser, 40 Hz either way
        s.Z = Z; s.chB = {c: k for k, c in enumerate(chB)}; s.key = None
    def f(s, q): return min(s.top, s.topA/q)
    def d(s, q): return max(s.dmin, s.waves/s.f(q))
    def step(s, q): return .7/(s.f(q)*s.d(q))
    def speeds(s, lo, hi):
        o = [lo]
        while o[-1] < hi: o.append(o[-1]*np.exp(s.step(o[-1])))
        return np.array(o)
    def pieces(s, q, rate, L, sel):
        """Pieces of B, flattened, low-passed, read at this rate."""
        f = s.f(q); k = (round(f, 3),)
        if k != s.key:
            K = int(f/s.fB); X = torch.zeros((s.Z.shape[0], s.Z.shape[1]), dtype=torch.complex64, device=G); a = int(.03*f/s.fB); X[:, a:K] = s.Z[:, a:K]*s.gain[a:K]; s.wave = torch.fft.irfft(X, n=(s.Z.shape[1]-1)*2, dim=1); s.key = k
        t = torch.tensor([s.ts[i][1] for i in sel], device=G, dtype=torch.float64); c = torch.tensor([s.chB[s.ts[i][0]] for i in sel], device=G); p = (t[:, None]+torch.arange(L, device=G, dtype=torch.float64)[None]/rate)*SR; j = p.long().clamp(0, s.wave.shape[1]-2); u = (p-j).float(); return s.wave[c[:, None], j]*(1-u)+s.wave[c[:, None], j+1]*u
    def run(s, q, sel=None, batch=None, full=False):
        """Best |score| of every piece at speed q: array (pieces, 5): score with sign, place in A (s), side of A, backwards, energy share of the piece."""
        sel = list(range(len(s.ts))) if sel is None else sel; f = s.f(q); d = s.d(q); m = fast(2.4*f*q*s.lenA+2.4*f*d); T = s.lenA*q; N = (s.YA.shape[1]-1)*2; pad = m; n0 = int(np.ceil(2.4*f*T)); n0 += n0 & 1; rate = n0/T
        K = int(f*T); fr = torch.arange(K, device=G)/T; gi = (fr/s.fB).long().clamp(max=len(s.gain)-1); g = s.gain[gi]*(fr > .03*f); X = torch.zeros((s.YA.shape[0], n0//2+1), dtype=torch.complex64, device=G); k = min(K, s.YA.shape[1], X.shape[1]); X[:, :k] = s.YA[:, :k]*g[:k]; y = torch.fft.irfft(X, n=n0, dim=1)
        L = int(d*rate); M = n0-L
        if M < 10: return None
        c = torch.cat([torch.zeros((y.shape[0], 1), device=G, dtype=torch.float64), (y.double()**2).cumsum(1)], 1); v = c[:, L:L+M]-c[:, :M]; v = v.clamp(min=1e-3*float(c[:, -1].max())/n0*L); iv = (1/v.sqrt()).float(); out = []
        F = 8192 if L < 3000 else fast(4*L); st = F-L+1; nb = -(-M//st); yb = torch.nn.functional.pad(y, (0, nb*st+F-n0 if nb*st+F > n0 else 0)).unfold(1, F, st)[:, :nb]; Yf = torch.fft.rfft(yb, dim=2); ib = torch.nn.functional.pad(iv, (0, nb*st-M)).reshape(len(y), nb, st)      # in overlapping blocks
        batch = batch or max(2, min(128, int(3e7/(nb*F))))
        for a in range(0, len(sel), batch):
            p = s.pieces(q, rate, L, sel[a:a+batch]); e = p.norm(dim=1); p = p/(e[:, None]+1e-20); r = []; Pf, Rf = torch.fft.rfft(p, n=F, dim=1), torch.fft.rfft(p.flip(1), n=F, dim=1)
            for ch in range(len(y)):
                for back, Q in ((0, Pf), (1, Rf)):
                    z = (torch.fft.irfft(Yf[ch][None]*Q.conj()[:, None], n=F, dim=2)[:, :, :st]*ib[ch][None]).reshape(len(p), -1)
                    if full: r.append(z[:, :M]); continue
                    b, j = z.abs().max(1); r.append(torch.stack([z.gather(1, j[:, None])[:, 0], j/rate/q, torch.full_like(b, s.chA[ch]), torch.full_like(b, back), e/np.sqrt(L)], 1))
            if full: out.append((torch.stack(r, 1), rate)); continue
            r = torch.stack(r, 1); i = r[:, :, 0].abs().argmax(1); out.append(r[torch.arange(len(r)), i])
        return out if full else torch.cat(out).cpu().numpy()
