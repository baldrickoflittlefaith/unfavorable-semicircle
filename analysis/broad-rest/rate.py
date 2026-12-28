"""rate.py REST.npz FOLDER [made] [lo= hi= step= back] : the layer B, made white, laid on all files at slower clocks."""
import sys; from common import *
kw = dict(a.split("=") for a in sys.argv if "=" in a); z = np.load(sys.argv[1]); B = z["B"].astype(float); fs = 11025; F = load(sys.argv[2], "back" in sys.argv); n = 2048; T = [992, 1004, 1016, 1028, 1484, 1496, 1520, 1545, 1570, 1900, 1950, 2000]; m = int(2.6*fs)
if "made" in sys.argv:   # a file at 997 a second, coloured like B, plus 10% of B itself as error
    ref = B[1480*fs:1600*fs]; k = fs; P0 = np.mean([np.abs(np.fft.rfft((ref[i:i+k]-ref[i:i+k].mean())*np.hanning(k)))**2 for i in range(0, len(ref)-k, k//2)], 0)**.5; W0 = F["System.WindowsDLL"]
    for j, t in enumerate(T):
        a = lay(W0, 4e5+j*9e4, m, 997*FS/fs)[0].cpu().numpy(); a = a-a.mean(); s = np.fft.rfft(a)*np.interp(np.fft.rfftfreq(m, 1/fs), np.arange(len(P0)), P0); a = np.fft.irfft(s, m); u = B[t*fs:t*fs+m]; B[t*fs:t*fs+m] = a/a.std()*u.std()+.1*u
Y = []
for t in T:
    u = B[t*fs:t*fs+m]; u = u-u.mean(); s = np.fft.rfft(u); f = np.fft.rfftfreq(m, 1/fs); p = np.abs(s)**2; k = 13; p = np.convolve(p, np.ones(k)/k, "same"); s = s/np.sqrt(p+1e-9)*((f > 5)&(f < 472)); Y.append(np.fft.irfft(s, m))
Y = torch.tensor(np.array(Y), device=dev, dtype=torch.float32); N = 1 << 20; G = []; V = []; st = []; p = 0; b = []; names = list(F)
for q in names: st.append(p); b += [F[q], np.full(2*n, 128, "u1")]; p += len(F[q])+2*n
b = np.concatenate(b); Z = [torch.from_numpy(b[a:a+N].astype("f4")).to(dev)-128 for a in range(0, len(b)-2*n, N-n)]; Fz = []
for c in Z:
    l = len(c); S1 = torch.cat([c.new_zeros(1).double(), c.double().cumsum(0)]); S2 = torch.cat([c.new_zeros(1).double(), (c.double()**2).cumsum(0)]); v = (S2[n:]-S2[:-n]-(S1[n:]-S1[:-n])**2/n).clamp(min=n*100.).sqrt().float(); G.append(torch.fft.rfft(c, N)); V.append(v)
top = []
for Rb in np.arange(float(kw.get("lo", 940)), float(kw.get("hi", 1110)), float(kw.get("step", .25))):
    s = torch.arange(n, device=dev, dtype=torch.float64)[None]*fs/Rb+torch.tensor([[0.], [.5]], device=dev, dtype=torch.float64)*fs/Rb; h = s.floor().long(); u = (s-h).float(); w = (Y[:, h]*(1-u)+Y[:, h+1]*u).reshape(-1, n); w = w-w.mean(1, keepdim=True); w = w/w.norm(dim=1, keepdim=True); C = torch.fft.rfft(w, N).conj(); best = torch.zeros(len(w), device=dev); at = torch.zeros(len(w), dtype=torch.long, device=dev)
    for i, (g, v) in enumerate(zip(G, V)): r = torch.fft.irfft(g[None]*C, N)[:, :len(v)]/v; q, k = r.max(1); at = torch.where(q > best, k+i*(N-n), at); best = torch.maximum(best, q)
    bb = best.reshape(len(T), 2).max(1); aa = at.reshape(len(T), 2).gather(1, bb.indices[:, None])[:, 0]
    for j in range(len(T)): top.append((float(bb.values[j]), Rb, T[j], int(aa[j])))
top.sort(reverse=True); print(" ".join(sys.argv[3:]), "| %d tries, median %.3f, 99.9%% %.3f, over 0.25: %d" % (len(top), np.median([t[0] for t in top]), np.quantile([t[0] for t in top], .999), sum(t[0] >= .25 for t in top)))
for v, r, t, a in top[:8]: i = np.searchsorted(st, a, "right")-1; print("   %.3f at %.2f a second, %4d s, %s byte %d" % (v, r, t, names[i], a-st[i]), flush=True)
H = [t for t in top if t[0] >= .25]; print("   over 0.25 by window:", {w: sum(t[2] == w for t in H) for w in T if any(t[2] == w for t in H)}, "| pairs of windows at one rate on one line:", sum(1 for i, p in enumerate(H) for q in H[:i] if p[1] == q[1] and p[2] != q[2] and abs((p[3]-q[3])-(p[2]-q[2])*p[1]) <= 3), flush=True)
