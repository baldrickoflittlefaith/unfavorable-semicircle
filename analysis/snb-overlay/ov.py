"""Shared engine (torch). Lay short references over long soundtracks at any speed. s = speed in the soundtrack over the speed in the reference."""
import os, math, time, pickle, numpy as np, torch
W = os.environ["WORK"]; H = os.path.dirname(os.path.abspath(__file__)); D = os.environ.get("DEV", "cuda"); SR = 44100; NF = 8192; torch.set_num_threads(2)
LENS = (.15, .11, .08); HOP = .09; UP = 4; NR = 2**15
class Tracks:
    "soundtracks equalised by their own middle spectrum, cut to blocks"
    def __init__(s, names, top, div, own=None):
        s.names = names; s.fs = 5512.5/div; s.top = top; s.y = []
        for k in names:
            x = torch.tensor(own[k] if own else np.load(f"{W}/tr/{k}.npy"), device=D, dtype=torch.float32); s.y.append(s.eq(x-x.mean(), div))
        s.blocks = {}
    def eq(s, x, div):
        n = len(x)//div*div; n -= n % 2; x = x[:n]; m = 1024*div; f = x[:len(x)//m*m].reshape(-1, m); p = torch.fft.rfft(f*torch.hann_window(m, device=D)).abs()**2; e = p.sum(1); p = p[e > e.median()*1e-3].median(0).values; r = 5512.5/m; k = int(30/r)|1; p = torch.nn.functional.avg_pool1d(torch.nn.functional.pad(p[None, None], (k//2, k//2), mode="replicate"), k, 1)[0, 0]; fm = torch.arange(len(p), device=D)*r
        band = (fm >= 60)&(fm <= s.top); p = p+1e-4*p[band].max(); X = torch.fft.rfft(x); f = torch.arange(len(X), device=D)*5512.5/n; i = (f/r).clamp(max=len(p)-1.001); j = i.long(); g = i-j; w = 1/torch.sqrt(p[j]*(1-g)+p[j+1]*g); w[(f < 60)|(f > s.top)] = 0; w *= 1-torch.exp(-.5*(((f-1035).abs()-25).clamp(min=0)/8)**2)
        X = X*w; y = torch.fft.irfft(X[:n//div//2+1], n=n//div); return y/y.std()
    def get(s, L):
        "spectra of blocks, 1/length of the window at every place (0 where a click fills it)"
        if L not in s.blocks:
            st = NF-L+1; F = []; E = []; own = []
            for i, y in enumerate(s.y):
                e = y.double()**2; c = torch.cat([torch.zeros(1, device=D, dtype=torch.double), e.cumsum(0)]); v = c[L:]-c[:-L]; w = int(.005*s.fs); a = torch.nn.functional.avg_pool1d(e[None, None], w, 1, w//2)[0, 0][:len(e)]; c2 = torch.cat([torch.zeros(1, device=D, dtype=torch.double), a.cumsum(0)]); c4 = torch.cat([torch.zeros(1, device=D, dtype=torch.double), (a**2).cumsum(0)]); sp = (c2[L:]-c2[:-L])**2/(c4[L:]-c4[:-L]+1e-30)/L
                iv = torch.where((v > .02*v.median())&(sp > .3), 1/torch.sqrt(v.clamp(min=1e-20)), torch.zeros_like(v)).float(); nb = math.ceil(len(iv)/st); yy = torch.nn.functional.pad(y, (0, nb*st+NF-len(y))); F.append(torch.fft.rfft(yy.unfold(0, NF, st)[:nb])); q = torch.zeros(nb*st, device=D); q[:len(iv)] = iv; E.append(q.reshape(nb, st)); own += [(i, b*st) for b in range(nb)]
            s.blocks[L] = ((torch.cat(F)/64).to(torch.chalf), torch.cat(E).half(), np.array(own))   # half precision: half the time
        return s.blocks[L]
class Refs:
    def __init__(s, X, back=False):
        s.n = torch.tensor([min(len(x), NR-2000) for x in X], device=D); s.X = torch.zeros(len(X), NR, device=D)
        for i, x in enumerate(X):
            x = np.asarray(x[:NR-2000], np.float32); x = x-x.mean(); x = x/(x.std()+1e-12); s.X[i, :len(x)] = torch.tensor((x[::-1] if back else x).copy(), device=D)
        s.F = torch.fft.rfft(s.X); s.P = s.F.abs()**2; s.C = torch.cat([torch.zeros(len(X), 1, device=D), s.P.cumsum(1, dtype=torch.double)], 1); s.f = torch.arange(s.F.shape[1], device=D)*SR/NR; s.X = s.P = None
    def wave(s, idx, sp, top, smooth=60., reg=1e-2):
        "references equalised by their own smoothed spectrum, 60 Hz to top in the soundtrack's pitches; UP times 44,100 a second"
        w = max(2, int(smooth/sp/(SR/NR))); K = s.F.shape[1]; i = torch.arange(K, device=D); a = (i-w).clamp(min=0); b = (i+w+1).clamp(max=K); p = ((s.C[idx][:, b]-s.C[idx][:, a])/(b-a)).float(); m = (s.f*sp >= 60)&(s.f*sp <= top); p = p+reg*(p*m).amax(1, keepdim=True); F = s.F[idx]*m/torch.sqrt(p+1e-20); return torch.fft.irfft(torch.nn.functional.pad(F, (0, NR*UP//2+1-K)), n=NR*UP)
def waves(R, idx, sp, top, smooth=60., reg=1e-2):
    "as Refs.wave, a speed for each row"
    sp = torch.tensor(np.asarray(sp), device=D, dtype=torch.float32)[:, None]; idx = torch.tensor(np.asarray(idx), device=D, dtype=torch.long); K = R.F.shape[1]; w = (smooth/sp/(SR/NR)).long().clamp(min=2); i = torch.arange(K, device=D)[None]; a = (i-w).clamp(min=0); b = (i+w+1).clamp(max=K); C = R.C[idx]; p = ((C.gather(1, b)-C.gather(1, a))/(b-a)).float(); f = R.f[None]*sp; m = (f >= 60)&(f <= top); p = p+reg*(p*m).amax(1, keepdim=True); return torch.fft.irfft(torch.nn.functional.pad(R.F[idx]*m/torch.sqrt(p+1e-20), (0, NR*UP//2+1-K)), n=NR*UP)
def cutout(Y, row, t0, sp, L, fs):
    "pieces: row of Y, start t0 in seconds of the reference, L values at fs of the soundtrack"
    pos = (t0[:, None]+torch.arange(L, device=D)/fs*sp[:, None])*SR*UP; j = pos.long().clamp(max=Y.shape[1]-2); g = (pos-j).float(); return Y[row[:, None], j]*(1-g)+Y[row[:, None], j+1]*g
def detail(T, fs):
    "effective width of the spectrum (Hz) and share of the length that holds the energy"
    n = 2*T.shape[1]; p = torch.fft.rfft(T, n=n).abs()**2; k = 5; p = torch.nn.functional.avg_pool1d(p[:, None], k, 1, k//2)[:, 0]; bw = p.sum(1)**2/(p**2).sum(1)*fs/n; w = int(.005*fs); e = torch.nn.functional.avg_pool1d((T**2)[:, None], w, 1)[:, 0]; return bw, e.sum(1)**2/(e**2).sum(1)/e.shape[1]
def speeds(lo, hi, L, top, k=1.4): return np.exp(np.arange(math.log(lo), math.log(hi), k/(top*L)))
def scan(T, R, lo=1/8, hi=4, cut=.42, hop=HOP, want=(150, .4), lens=LENS, log=True, k=1.4):
    """every reference over every soundtrack. Returns rows: reference, start in it (s), speed, length, soundtrack, time, likeness."""
    out = []; n = R.n.cpu().numpy()/SR; t9 = time.time(); cnt = 0; tot = np.zeros((len(n), 2), int)
    for li, LL in enumerate(lens):
        L = int(LL*T.fs); FT, IE, own = T.get(L); st = IE.shape[1]
        for sp in speeds(lo, hi, LL, T.top, k):
            dur = n/sp; ok = (dur >= LL)&((dur < lens[li-1]) if li else True); idx = np.flatnonzero(ok)
            if not len(idx): continue
            rows, t0 = [], []
            for a, i in enumerate(idx):
                last = (dur[i]-LL)*sp; t = list(np.arange(0, last, hop*sp))
                if not t or last-t[-1] > .02*sp: t.append(last)
                rows += [a]*len(t); t0 += t
            rows = np.array(rows); t0 = np.array(t0); CC = []; G = []                   # few waits for the card: it is shared
            for q in range(0, len(idx), 256):
                Y = R.wave(torch.tensor(idx[q:q+256], device=D), sp, T.top); m = (rows >= q)&(rows < q+256); r1 = torch.tensor(rows[m]-q, device=D); t1 = torch.tensor(t0[m], device=D, dtype=torch.double)
                for z in range(0, len(r1), 2048): C = cutout(Y, r1[z:z+2048], t1[z:z+2048], torch.full((len(r1[z:z+2048]),), sp, device=D, dtype=torch.double), L, T.fs); C = C-C.mean(1, keepdim=True); bw, sh = detail(C, T.fs); CC.append(C/(C.norm(dim=1, keepdim=True)+1e-20)); G.append((bw >= want[0])&(sh >= want[1]))
            CC = torch.cat(CC); G = torch.cat(G); g = G.cpu().numpy(); CC = CC[G]; ids = idx[rows]; np.add.at(tot, (ids, 0), 1); np.add.at(tot, (ids[g], 1), 1); ids = ids[g]; tz = t0[g]; cnt += len(ids)
            for z in range(0, len(ids), 1024):
                TF = torch.fft.rfft(CC[z:z+1024], n=NF).conj().resolve_conj().to(torch.chalf); V, J = [], []
                for y in range(0, len(TF), 8): v, j = torch.fft.irfft(FT[None]*TF[y:y+8, None], n=NF)[..., :st].mul_(IE).max(-1); V.append(v); J.append(j.short())
                V = torch.cat(V).float()*64; J = torch.cat(J); h = (V > cut).nonzero()
                if len(h): r = torch.stack([h[:, 0].float(), h[:, 1].float(), J[h[:, 0], h[:, 1]].float(), V[h[:, 0], h[:, 1]]], 1).cpu().numpy(); a = z+r[:, 0].astype(int); o = own[r[:, 1].astype(int)]; out.append(np.c_[ids[a], tz[a], np.full(len(r), sp), np.full(len(r), LL), o[:, 0], (o[:, 1]+r[:, 2])/T.fs, r[:, 3]])
    if log: print(f"  {cnt} pieces laid, {time.time()-t9:.0f} s, {sum(map(len, out))} hits over {cut}", flush=True)
    return (np.concatenate(out) if out else np.zeros((0, 7))), tot
def merge(h, dt=.05, ds=.02):
    "one hit for each reference, place and speed (boxes of 0.05 s and 2%)"
    h = h[np.argsort(-h[:, 6], kind="stable")]; k = np.stack([h[:, 0], h[:, 4], np.round(h[:, 5]/dt), np.round(np.log(h[:, 2])/ds)], 1).astype(np.int64); m = k.max(0)-k.min(0)+1; k -= k.min(0); u = ((k[:, 0]*m[1]+k[:, 1])*m[2]+k[:, 2])*m[3]+k[:, 3]; return h[np.sort(np.unique(u, return_index=True)[1])]
def fine(T, R, h, span=.01, step=.001, off=(.985, 1.015), slide=.012):
    """stage 2: likeness over 60 Hz to T.top, best of speeds +-1% and places +-12 ms. Returns likeness, speed, time, likeness 1.5% off (highest within +-12 ms)."""
    out = np.zeros((len(h), 4)); f = np.arange(-span, span+1e-9, step); sps = np.r_[f, np.log(off)]; dl = int(slide*T.fs)
    for k in np.unique(h[:, 3]):
        L = int(k*T.fs); ii = np.flatnonzero(h[:, 3] == k); P_ = [torch.nn.functional.pad(y, (dl, 2*L+4*dl)) for y in T.y]; bank = torch.cat(P_); off_ = torch.tensor(np.cumsum([0]+[len(p) for p in P_[:-1]]), device=D)
        for q in range(0, len(ii), 128):
            b = ii[q:q+128]; r = h[b]; ys = bank[off_[torch.tensor(r[:, 4].astype(int), device=D)][:, None]+torch.tensor(np.maximum(0, np.round(r[:, 5]*T.fs)).astype(int), device=D)[:, None]+torch.arange(L+2*dl, device=D)[None]]; w = ys.unfold(1, L, 1); w = w-w.mean(2, keepdim=True); w = w/(w.norm(dim=2, keepdim=True)+1e-9)
            Y = waves(R, r[:, 0].astype(int), r[:, 2], T.top); ar = torch.arange(len(r), device=D); mid = torch.tensor(r[:, 1]+r[:, 3]*r[:, 2]/2, device=D); s2 = torch.tensor(r[:, 2], device=D); res = []
            for e in sps:
                sp = s2*math.exp(e); C = cutout(Y, ar, (mid-k*sp/2).clamp(min=0), sp, L, T.fs); C = C-C.mean(1, keepdim=True); C = C/(C.norm(dim=1, keepdim=True)+1e-9); c = (w*C[:, None]).sum(2); res.append(torch.stack(c.max(1), 1))
            res = torch.stack(res, 1).cpu().numpy(); m = res[:, :len(f), 0]; j = m.argmax(1); a = np.arange(len(r)); out[b, 0] = m[a, j]; out[b, 1] = r[:, 2]*np.exp(f[j]); out[b, 2] = r[:, 5]+(res[a, j, 1]-dl)/T.fs; out[b, 3] = res[:, len(f):, 0].max(1)
    return out
