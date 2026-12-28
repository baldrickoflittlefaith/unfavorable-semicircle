"""lib.py: the detector of tables with rows of a fixed length. Needs no clock. See CHECKS.txt.
Stage 1, comb: the spectrum of a window is divided by its surroundings and clipped, so that a tone counts as one line; its transform (a likeness at every distance) is added up at T, 2T .. KT. Z = that sum in units of its own noise.
Stage 2, rows: the window is laid out in rows of T and measured (measure())."""
import subprocess, numpy as np, torch
SR = 44100; dev = "cuda"; K = 8
# name: (reduction of the rate, samples in the window, lowest Hz)
LEVEL = {"S": (1, 1 << 11, 300), "A": (1, 1 << 13, 150), "B": (1, 1 << 16, 60), "C": (4, 1 << 14, 30), "D": (4, 1 << 16, 20), "E": (16, 1 << 13, 12), "F": (16, 1 << 15, 8), "G": (16, 1 << 17, 5), "H": (64, 1 << 13, 4), "I": (64, 1 << 16, 2)}
def decode(f, t=None, d=None, back=False):
    c = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1"]+(["-ss", "%.6f" % t] if t is not None else [])+["-i", str(f), "-map", "0:a:0"]+(["-t", "%.6f" % d] if d else [])+["-ac", "2", "-ar", str(SR), "-f", "s16le", "-"]
    q = subprocess.run(c, capture_output=True).stdout; x = np.frombuffer(q[:len(q)//4*4], "<i2").reshape(-1, 2).T.astype("f4")/32768; return x[:, ::-1].copy() if back else x
def reduce(x, r):
    """x: (channels, samples) on the card; sharp cut at 0.46 of the new rate"""
    if r == 1: return x
    n = x.shape[1]//r*r; F = torch.fft.rfft(x[:, :n]); m = n//r; G = F[:, :m//2+1].clone(); G[:, int(.46*m):] = 0; return torch.fft.irfft(G, m)/r
def cut(x, W): 
    if x.shape[1] < W: return None
    return x.unfold(1, W, W//2)          # channels, windows, W
def med(P, w=257):
    k = P.shape[-1]//w; q = P[..., :k*w].reshape(*P.shape[:-1], k, w).median(-1).values; e = torch.arange(P.shape[-1], device=P.device)/w-.5; i = e.clamp(0, k-1.001).long().clamp(0, max(k-2, 0)); a = (e-i).clamp(0, 1); return q[..., i]*(1-a)+q[..., (i+1).clamp(max=k-1)]*a
def sums(c, W):
    top = W//12; g = torch.arange(6*K, top*K, device=dev); Z = torch.zeros(len(c), len(g), device=dev)
    for k in range(1, K+1): Z += c[:, ((g*k+K//2)//K)]
    return g/K, Z/K
def comb(w, r, lo, zmin=8., mmin=.03, n=2):
    """w: (windows, W). For each window up to n distances T (in samples of this level) with Z >= zmin and an even likeness over T .. KT of at least mmin: (window, T, Z, likeness)"""
    W = w.shape[1]; fs = SR/r; h = torch.hann_window(W, device=dev); P = torch.fft.rfft((w-w.mean(1, keepdim=True))*h).abs()**2; bw = 129 if W <= 1 << 14 else 513
    a = max(2, int(lo*W/fs)); b = int((.45 if r > 1 else .41)*W); b = a+(b-a)//bw*bw
    Q = (P/(med(P, bw)+1e-12*P.mean(1, keepdim=True)+1e-20)).clamp(max=20)**.5; Q[:, :a] = 0; Q[:, b:] = 0; Q[:, a:b] -= med(Q[:, a:b], bw)
    c = torch.fft.irfft(Q, W); s = c[:, 64:W//3].abs().median(1).values*1.4826+1e-20; g, Z = sums(c, W); Z *= K**.5/s[:, None]
    k = max(33, W//128)|1; P[:, :a] = 0; P[:, b:] = 0; S = torch.nn.functional.avg_pool1d(torch.nn.functional.pad(P[:, None], (k//2, k//2), mode="reflect"), k, 1)[:, 0]; P = P/(S+S[:, a:b].max(1, keepdim=True).values*10**-2.5+1e-30)
    c = torch.fft.irfft(P, W); m = sums(c/(c[:, :1]+1e-20), W)[1]; Z = torch.where(m >= mmin, Z, torch.zeros_like(Z)); o = []
    for _ in range(n):
        v, j = Z.max(1); t = g[j]; i = torch.nonzero(v >= zmin)[:, 0]
        if not len(i): break
        o += list(zip(i.tolist(), t[i].tolist(), v[i].tolist(), m[i, j[i]].tolist())); q = g[None]/t[:, None]; Z = torch.where((q-q.round()).abs() < .03, torch.zeros_like(Z), Z)
    return o
def fill(w, n):
    """empty windows added up to n, so that the card keeps few transform plans"""
    return w if len(w) == n else torch.cat([w, torch.zeros(n-len(w), w.shape[1], device=w.device)])
def even(w, lo, r):
    """windows with their broad spectrum made level (floor 25 dB under the strongest part), nothing under lo Hz"""
    W = w.shape[1]; F = torch.fft.rfft(w-w.mean(1, keepdim=True)); P = F.abs()**2; k = max(33, W//128)|1; a = max(1, int(lo*W*r/SR)); b = int((.45 if r > 1 else .41)*W); F[:, :a] = 0; F[:, b:] = 0
    S = torch.nn.functional.avg_pool1d(torch.nn.functional.pad(P[:, None], (k//2, k//2), mode="reflect"), k, 1)[:, 0]; F = F/torch.sqrt(S+S[:, a:b].max(1, keepdim=True).values*10**-2.5+1e-30); return torch.fft.irfft(F, W)
def rows(y, T, B, N):
    """y (n, W), T (n) -> (n, N, B) and which rows are whole"""
    n, W = y.shape; ty = T.dtype; t = T[:, None, None]*(torch.arange(N, device=dev, dtype=ty)[None, :, None]+torch.arange(B, device=dev, dtype=ty)[None, None]/B); ok = (torch.arange(1, N+1, device=dev)[None]*T[:, None]) <= W-2; t = t.clamp(max=W-2); i = t.long(); a = (t-i).float()
    y = y.reshape(-1); i = i+torch.arange(n, device=dev)[:, None, None]*W; return (y[i]*(1-a)+y[i+1]*a)*ok[..., None], ok
def strength(M, ok):
    """share of the spread that the mean row explains, corrected for the number of rows"""
    N = ok.sum(1).float(); c = M.shape[2]; s = M.sum((1, 2))/(N*c); v = ((M**2).sum((1, 2))/(N*c)-s**2)+1e-20; r = ((M.sum(1)/N[:, None]-s[:, None])**2).mean(1); return (N*r/v-1)/(N-1)
def refine(y, T, steps=(.5/K/8, 0, 1), most=512):
    n, W = y.shape; N0 = W/T
    for f in steps:
        st = torch.full_like(T, f) if f == .5/K/8 else .5/N0.clamp(min=8)/(4 if f == 0 else 16); g = T[:, None]+torch.arange(-9, 10, device=dev, dtype=T.dtype)[None]*st[:, None]; B = min(most, max(8, int((1 if most < 100 else 2)*float(T.max())))); N = int(W/float(g.min())); S = []
        for k in range(19): S.append(strength(*rows(y, g[:, k], B, N)))
        T = g.gather(1, torch.stack(S, 1).argmax(1)[:, None])[:, 0]
    return T
def quant(v, q): return torch.quantile(v, q, dim=1)
def measure(y, T, most=1024):
    """N rows; m strength of the mean row; c1 likeness of neighbouring rows; far: likeness of the first and last third of the rows over that; H: 90th over 10th hundredth of the spread of the columns after the mean row is taken off;
    pr: independent directions in that rest, share of the most possible; hb: number of overtones that carry the mean row; q: strength of the mean row in the fifth of the columns that vary least, over its mean strength"""
    B = min(most, max(8, int(2*float(T.max())))); M, ok = rows(y, T, B, int(y.shape[1]/float(T.min()))); N = ok.sum(1).float(); m = strength(M, ok); o = ok[..., None]
    D = (M-M.mean(2, keepdim=True))*o; u = D/(D.norm(dim=2, keepdim=True)+1e-9)*o; c1 = (u[:, 1:]*u[:, :-1]).sum((1, 2))/(N-1); i = torch.arange(M.shape[1], device=dev)[None]; k3 = (N/3).floor().clamp(min=1)[:, None]
    a = (u*(i < k3)[..., None]).sum(1)/k3; b = (u*((i >= N[:, None]-k3) & ok)[..., None]).sum(1)/k3; far = (a*b).sum(1)/(c1+1e-9)
    mr = M.sum(1)/N[:, None]; R = (M-mr[:, None])*o; v = (R**2).sum(1)/(N[:, None]-1); H = quant(v, .9)/(quant(v, .1)+1e-9); G = R@R.transpose(1, 2) if M.shape[1] <= B else R.transpose(1, 2)@R
    pr = torch.diagonal(G, dim1=1, dim2=2).sum(1)**2/((G**2).sum((1, 2))+1e-20)/torch.minimum(N-1, T.float()); F = torch.fft.rfft(mr).abs()**2; F[:, 0] = 0; hb = F.sum(1)**2/((F**2).sum(1)+1e-20)
    a = (mr-mr.mean(1, keepdim=True))**2; z = v <= quant(v, .2)[:, None]; q = (a*z).sum(1)/z.sum(1)/(a.mean(1)+1e-20); return torch.stack([N, m, c1, far, H, pr, hb, q], 1)
def worth(V, z):
    """a rough look with 64 places in the row saves the fine one where no mark can be met"""
    N, m, c1, far, H, pr, hb, q = V.T; return (N >= 12) & (m >= .03) & (c1 >= .3*m) & (far >= .25) & (hb >= 1.5) & ((H >= 3) | ((z >= 12) & (hb >= 3)))
KEY = ("N", "m", "c1", "far", "H", "pr", "hb", "q")
def blocks(f, back=False, n=1 << 23, step=(1 << 23)-(1 << 21)):
    """(start in samples, 2 x samples) in pieces of 190 s that overlap by 48 s"""
    if back: x = decode(f, back=True); yield from ((s, x[:, s:s+n]) for s in range(0, max(1, x.shape[1]-(n-step)), step)); return
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:a:0", "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"], stdout=subprocess.PIPE); h = np.zeros((2, 0), "f4"); s = 0
    while True:
        q = p.stdout.read(4*(n-h.shape[1])); x = np.concatenate([h, np.frombuffer(q[:len(q)//4*4], "<i2").reshape(-1, 2).T.astype("f4")/32768], 1); last = x.shape[1] < n
        if x.shape[1] > (n-step if s else 4000): yield s, x
        if last: break
        h = x[:, step:]; s += step
    p.stdout.close(); p.wait()
def search(x, s0=0, levels=LEVEL, step=(1 << 23)-(1 << 21), last=False):
    """x: (2, samples). One record for each window and distance that passes stage 1, measured"""
    X = torch.tensor(x, device=dev); names = ["L", "R"]; top = float(X.abs().max())
    if top < 3e-4: return [], 0
    if float((X[0]-X[1]).abs().max()) < 2.1e-4*max(1, 1): X = X[:1]; names = ["both"]
    else: X = torch.cat([X, (X[:1]-X[1:])/2]); names.append("L-R")
    out = []; nw = 0
    for nm, (r, W, lo) in levels.items():
        Y = reduce(X, r)
        if W*r <= 1 << 18 and not last: Y = Y[:, :(step+W*r)//r]
        w = cut(Y, W)
        if w is None: continue
        for c in range(len(names)):
            loud = (w[c].std(1) > 1e-4) if len(w[c]) < 5000 else torch.cat([q.std(1) > 1e-4 for q in w[c].split(1000)]); idx = torch.nonzero(loud)[:, 0]; ch = max(1, (1 << 20)//W); nw += len(idx)
            H = [(int(idx[i+j]), T, z, a) for i in range(0, len(idx), ch) for j, T, z, a in comb(fill(w[c][idx[i:i+ch]], ch), r, lo)]; H.sort(key=lambda h: h[1]); big = max(1, (3 << 20)//W)
            while H:
                k = 1
                while k < min(big, len(H)) and H[k][1] < 1.25*H[0][1]: k += 1
                h, H = H[:k], H[k:]; e = even(fill(w[c][torch.tensor([q[0] for q in h], device=dev)], 1 << (len(h)-1).bit_length()), lo, r)[:len(h)]; T = refine(e, torch.tensor([q[1] for q in h], device=dev, dtype=torch.float64 if W > 1 << 14 else torch.float32), (.5/K/8, 0), 64); g = torch.nonzero(worth(measure(e, T, 64), torch.tensor([q[2] for q in h], device=dev)))[:, 0]
                if not len(g): continue
                e = e[g]; h = [h[j] for j in g.tolist()]; T = refine(e, T[g].double(), (0, 1)); V = measure(e, T).tolist()
                for (n, _, z, a), t, v in zip(h, T.tolist(), V): out.append(dict(lv=nm, ch=names[c], t=round((s0+n*(W//2)*r)/SR, 3), len=round(W*r/SR, 3), Z=round(z, 1), a=round(a, 3), T=round(t*r/SR*1000, 5), **{k: round(x, 4) for k, x in zip(KEY, v)}))
        del w, Y
    return out, nw
