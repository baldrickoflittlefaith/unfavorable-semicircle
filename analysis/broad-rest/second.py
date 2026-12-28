"""second.py BROAD.npy FOLDER PLACES.tsv OUT.tsv [back] : the known files taken away at full level, the rest laid on all files, counting only samples where the wave is inside its limits.
PLACES.tsv: time, file, byte ... (subtract.tsv). OUT.tsv: time, known file, byte, second file, byte, likeness, inside values."""
import sys; from common import *
x = np.load(sys.argv[1], mmap_mode="r"); F = load(sys.argv[2]); B = load(sys.argv[2], "back" in sys.argv); n = 2048; N = 1 << 19; L = [l.split("\t") for l in open(sys.argv[3])]; W = []
for l in L:
    t, f, q = float(l[0]), l[1], float(l[2]); m = int(n*FS/R)+20; y, t = wave(x, t, m); a = lay(F[f], q, m)[0] if f != "-" else 128.; W.append((t, f, q, y-a+128, (y > 4) & (y < 251)))
names = list(B); p = 0; st = []; b = []
for f in names: st.append(p); b += [B[f], np.zeros(2*n, "u1")]; p += len(B[f])+2*n
b = np.concatenate(b); st = np.array(st); s = [torch.arange(n, device=dev, dtype=torch.float64)*FS/R+h*FS/R for h in (0, .5)]; Y = []; M = []
for w in W:
    for u in s: h = u.round().long(); Y.append(w[3][h]); M.append(w[4][h])
Y = torch.stack(Y); M = torch.stack(M).float(); c = M.sum(1, keepdim=True); Y = (Y-(Y*M).sum(1, keepdim=True)/c.clamp(min=1))*M; e = Y.norm(dim=1, keepdim=True).clamp(min=1); K = len(Y); best = torch.zeros(K, device=dev); at = torch.zeros(K, device=dev, dtype=torch.long); h = kern(torch.arange(-40, 41, device=dev, dtype=torch.float32), .955, 60); FH = torch.fft.rfft(h, N)
own = torch.tensor([(st[names.index(w[1])]+w[2] if w[1] != "-" and "back" not in sys.argv else -9e9)+h for w in W for h in (0, .5)], device=dev)
for a in range(0, len(b), N-n-100):
    z = torch.from_numpy(b[a:a+N-100].astype("f4")).to(dev); l = len(z)
    if l < 2*n: continue
    z = torch.fft.irfft(torch.fft.rfft(z, N)*FH, N).roll(-40)[:l]-128; G1 = torch.fft.rfft(z, N); G2 = torch.fft.rfft(z*z, N); k0 = torch.arange(l-n+1, device=dev)+a
    for i in range(0, K, 48):
        FM = torch.fft.rfft(M[i:i+48], N).conj(); FY = torch.fft.rfft(Y[i:i+48], N).conj(); j = lambda A, C: torch.fft.irfft(A[None]*C, N)[:, :l-n+1]
        v = (j(G2, FM)-j(G1, FM)**2/c[i:i+48].clamp(min=1)); r = j(G1, FY)/v.clamp(min=1).sqrt()/e[i:i+48]; r[(v < 25*c[i:i+48])] = 0; r[(k0[None]-own[i:i+48, None]).abs() < 3] = 0
        q, k = r.max(1); g = (q > best[i:i+48]) & (c[i:i+48, 0] >= 300); best[i:i+48] = torch.where(g, q, best[i:i+48]); at[i:i+48] = torch.where(g, a+k, at[i:i+48])
best = best.cpu().numpy().reshape(-1, 2); at = at.cpu().numpy().reshape(-1, 2); c = c.cpu().numpy().reshape(-1, 2); out = open(sys.argv[4], "w"); H = []
for i, w in enumerate(W):
    j = best[i].argmax(); f = np.searchsorted(st, at[i, j], "right")-1; H.append((w[0], f, at[i, j]-st[f]-j*.5, best[i, j])); out.write("%.4f\t%s\t%.2f\t%s\t%.1f\t%.3f\t%d\n" % (w[0], w[1], w[2], names[f], H[-1][2], best[i, j], c[i, j]))
on = 0
for i, (t, f, q, v) in enumerate(H): on += v >= .6 and sum(1 for a, g, k, u in H[max(0, i-8):i+9] if u >= .6 and g == f and abs(a-t) <= 3 and abs((k-q)-(a-t)*4419.1909) <= 1.1) >= 3
v = np.array([h[3] for h in H]); cc = c.max(1) >= 300; print("%d windows, %d with 300 or more inside; likeness tenths %s; 0.6 or more: %d; on lines: %d = %.1f%% of the usable" % (len(H), cc.sum(), np.quantile(v[cc], np.arange(.1, 1, .1)).round(2), (v >= .6).sum(), on, 100*on/max(cc.sum(), 1)))
