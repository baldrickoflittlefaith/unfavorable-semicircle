"""Test 2: loudness per semitone over time, any slowing, any shift of pitch. PY -B outline.py B_NAME A_NAMES LO HI [b0 b1] [side of B] [seconds a piece]
Two looks at A at every speed: a window that shrinks with the speed (as when a tape is slowed) and a fixed one of 46 ms (as when the pitch is kept)."""
from common import *; from scipy.ndimage import uniform_filter1d
FPS = 10; NB, NA = 55, 90; F0 = 100.


def bands(x, times, win, nb):
    """Power per semitone from 100 Hz, at these times (s, middle of the window)."""
    n = max(256, int(win*SR)); nf = max(4096, 1 << int(np.ceil(np.log2(n)))); X = torch.tensor(x, device=G); X = torch.nn.functional.pad(X, (n, n)); w = torch.hann_window(n, device=G); f = np.fft.rfftfreq(nf, 1/SR); e = F0*2**((np.arange(nb+1)-.5)/12); lo = np.searchsorted(f, e[:-1]); hi = np.maximum(np.searchsorted(f, e[1:]), lo+1); out = []; i = torch.tensor(np.round(np.asarray(times)*SR).astype(np.int64)+n-n//2, device=G).clamp(0, len(X)-n)
    for a in range(0, len(i), 2048):
        Z = torch.fft.rfft(X[i[a:a+2048, None]+torch.arange(n, device=G)]*w, n=nf, dim=1).abs().double()**2/n; c = torch.cat([torch.zeros((len(Z), 1), device=G, dtype=torch.float64), Z.cumsum(1)], 1); out.append((c[:, hi]-c[:, lo])/torch.tensor(hi-lo, device=G))
    return torch.cat(out).float().cpu().numpy()


def shape(E):
    """Log loudness less its own 3-second average (silent moments left out), limited."""
    on = (E.mean(1) > 1e-5*np.percentile(E.mean(1), 95)).astype(float); Y = np.log(E+1e-4*np.percentile(E.mean(1), 95)+1e-12); w = 3*FPS+1; k = np.maximum(uniform_filter1d(on, w, mode="constant"), 1e-3)[:, None]; Y = (Y-uniform_filter1d(Y*on[:, None], w, axis=0, mode="constant")/k)*on[:, None]; return np.clip(Y/(np.sqrt((Y*Y).sum(0)/max(on.sum(), 1))+1e-2), -3, 3).astype(np.float32)


def search(B, A, sB, sA, lo, hi, sec=8., hop=4.):
    """B, A: one side each. Returns every piece's five best places: [score, speed, shift in semitones (A lower than B by), place in A (s), backwards, look]."""
    FB = shape(bands(B, np.arange(0, len(B)/SR, 1/FPS), .2, NB)); n = int(sec*FPS); st = np.arange(0, len(FB)-n, int(hop*FPS)); st = st[[(abs(FB[a:a+n]).sum(1) > 0).mean() > .5 for a in st]]; Q0 = torch.tensor(np.stack([FB[a:a+n] for a in st]), device=G); best = [[] for _ in st]; qs = np.exp(np.arange(np.log(lo), np.log(hi)+.01, .02));
    for look in (0, 1):
        for q in qs:
            T = np.arange(0, len(A)/SR, 1/FPS/q)
            if len(T) < n+5: continue
            FA = torch.tensor(shape(bands(A, T, np.clip(.2/q, .006, .3) if look == 0 else .046, NA)), device=G); M = len(FA)-n+1; F = fast(len(FA)+n); H_ = torch.fft.rfft(FA, n=F, dim=0); keep = torch.full((len(st), 6), -9., device=G)
            t12 = 12*np.log2(q)
            for s in range(int(np.floor(min(0, t12)))-12, int(np.ceil(max(0, t12)))+13):          # from an octave below to an octave above "tape" and "pitch kept"
                a, b = max(0, -s), min(NB, NA-s)                                          # semitone k of B lies on semitone k + s of A
                if b-a < 24: continue
                Q = Q0[:, :, a:b]; Q = Q-Q.mean(2, keepdim=True); e = (Q*Q).sum((1, 2)).sqrt(); Y = FA[:, a+s:b+s]; v = ((Y*Y).sum(1)-Y.mean(1)**2*(b-a)).double(); c = torch.cat([torch.zeros(1, device=G, dtype=torch.float64), v.cumsum(0)]); v = (c[n:n+M]-c[:M]); v = v.clamp(min=.1*float(c[-1])/len(FA)*n).sqrt().float()
                for back in (0, 1):
                    K = torch.fft.rfft(Q.flip(1) if back else Q, n=F, dim=1); z = torch.fft.irfft((H_[None, :, a+s:b+s]*K.conj()).sum(2), n=F, dim=1)[:, :M]/v/e[:, None]*float(np.sqrt((b-a)/NB)); m, j = z.max(1); new = torch.stack([m, torch.full_like(m, q), torch.full_like(m, s), j/FPS/q, torch.full_like(m, back), torch.full_like(m, look)], 1); u = m > keep[:, 0]; keep[u] = new[u]
            for i, r in enumerate(keep.cpu().numpy()): best[i].append(r)
    out = []
    for b in best:
        b = np.array(b); t = []
        for _ in range(5): j = b[:, 0].argmax(); t.append(b[j].copy()); b[abs(np.log(b[:, 1]/b[j, 1])) < .05, 0] = -9
        out.append(t)
    return st/FPS, np.array(out)


def line(ts, R, sec, dq=.03, ds=1., dt=.3):
    """Most pieces that don't overlap and lie on one line, and the mean score of its best three. Any of a piece's five places may be used."""
    top = (0, 0., None); three = 0.
    for i in range(len(ts)):
        for r in R[i]:
            if r[0] <= 0: continue
            v = []
            for k in range(len(ts)):
                for z in R[k]:
                    if z[4] == r[4] and abs(z[1]/r[1]-1) <= dq and abs(z[2]-r[2]) <= ds and abs((z[3]-r[3])*r[1]-(ts[k]-ts[i])*(-1 if r[4] else 1)) <= dt+.02*abs(ts[k]-ts[i]): v.append((ts[k], z[0])); break
            u = []
            for t, s in v:
                if not u or t-u[-1][0] >= sec-1e-6: u.append((t, s))
            m = float(np.mean(sorted([s for _, s in u])[-3:])) if len(u) >= 3 else 0.; three = max(three, m); top = max(top, (len(u), float(np.mean([s for _, s in u])), [round(float(x), 3) for x in (ts[i], *r)]), key=lambda z: z[:2])
    return top, three


def report(name, ts, R, sec):
    top, three = line(ts, R, sec); print(f"{name}: {len(ts)} pieces; best score {R[:, 0, 0].max():.3f}, middle {np.median(R[:, 0, 0]):.3f}; most on one line {top[0]} (mean {top[1]:.3f}; one of them: start in B, score, speed, semitones, place in A, backwards, look = {top[2]}); best three on a line {three:.3f}", flush=True); return top, three


if __name__ == "__main__":
    from wave import slowside, crimp
    v = sys.argv; bn, an, lo, hi = v[1], v[2], float(v[3]), float(v[4]); B = read(bn); b0, b1 = (float(v[5]), float(v[6])) if len(v) > 6 else (0, len(B)/SR); sec = float(v[8]) if len(v) > 8 else 8.
    A, mp = slowside(an, None if an == "CRIMP" else crimp)
    for cb in ((0, 1) if len(v) < 8 or v[7] == "-" else [int(v[7])]):
        for ca in (0, 1):
            if A[:, ca].std() < 1e-3: continue
            ts, R = search(B[int(b0*SR):int(b1*SR), cb], A[:, ca], 0, 0, lo, hi, sec); report(f"{bn} {'LR'[cb]} with {an} {'LR'[ca]}", ts+b0, R, sec)
            for i in np.argsort(-R[:, 0, 0])[:4]: r = R[i, 0]; t = r[3]; w = next(((n, t-a+b) for a, n, b, l in mp[::-1] if t >= a), ("?", 0)); print("     %7.1f s: %.3f at %.2f times slower, pitch %+d semitones lower than there (a tape would give %+.1f), %s %.2f s%s, look %d" % (ts[i]+b0, r[0], r[1], r[2], 12*np.log2(r[1]), *w, " backwards" if r[4] else "", r[5]))
