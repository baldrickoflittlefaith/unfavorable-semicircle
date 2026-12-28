"""plain.py : how plain is a piece of sound? PERIOD = highest likeness of the piece to itself moved by 2 ms to half its length (overlap only, whitened as in stage 2). MIRROR = highest likeness of the piece to itself read backwards. Both near 1 for a buzz, which matches any buzz of the same pitch."""
from known import *
def plain(C, fs):
    "C pieces x values"
    C = C-C.mean(1, keepdim=True); L = C.shape[1]; e = (C**2).double().cumsum(1); e = torch.nn.functional.pad(e, (1, 0)); F = torch.fft.rfft(C, n=2*L); a = torch.fft.irfft(F.abs()**2, n=2*L); lag = torch.arange(int(.002*fs), L//2, device=D); E = torch.sqrt((e[:, L-lag]*(e[:, L:L+1]-e[:, lag])).clamp(min=1e-12)); per = (a[:, lag]/E).amax(1).float()
    r = torch.fft.irfft(F*torch.fft.rfft(C, n=2*L), n=2*L); return per.cpu().numpy(), (r.amax(1)/(C**2).sum(1)).cpu().numpy()
def of(names, tr, t, LL):
    "plainness at places of soundtracks"
    T = Tracks(names, 2300, 1); Yp = [torch.nn.functional.pad(y, (0, 2000)) for y in T.y]; out = np.zeros((len(tr), 2))
    for k in np.unique(LL):
        L = int(k*T.fs); i = np.flatnonzero(LL == k)
        for q in range(0, len(i), 2048): b = i[q:q+2048]; C = torch.stack([Yp[int(tr[j])][min(max(0, int(t[j]*T.fs)), len(Yp[int(tr[j])])-L):][:L] for j in b]); out[b] = np.stack(plain(C, T.fs), 1)
    return out
if __name__ == "__main__":
    for w in ("back", "other"):
        if not os.path.exists(f"{W}/b-{w}.pkl"): continue
        h, f, used, PC, names = pickle.load(open(f"{W}/b-{w}.pkl", "rb")); best = {}
        for a in np.argsort(f[:, 0]): best[h[a, 4], h[a, 5]] = a
        b = np.array(list(best.values())); q = of(names, h[b, 4], f[b, 2], h[b, 3]); s = f[b, 0]; print(w, len(b), "pieces with a hit; pieces with score >= .5:", (s >= .5).sum())
        for lim in (.3, .4, .5, .6, .7, .8, 1.01): m = (q[:, 0] < lim); n = (q[:, 1] < lim); print(f"   PERIOD < {lim}: {m.sum()} pieces, over .4 {(s[m] >= .4).sum()}, .5 {(s[m] >= .5).sum()}, highest {s[m].max() if m.any() else 0:.2f} | MIRROR < {lim}: {n.sum()}, over .4 {(s[n] >= .4).sum()}, .5 {(s[n] >= .5).sum()}, highest {s[n].max() if n.any() else 0:.2f}")
        o = np.argsort(-s)[:15]; print([(names[int(h[b[i], 4])], round(float(f[b[i], 2]), 1), round(float(f[b[i], 1]), 3), *s[[i]].round(2), *q[i].round(2), f[b[i], 3].round(2)) for i in o])
