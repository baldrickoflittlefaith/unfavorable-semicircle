"""clipped.py MODE BROAD.npy COMPLETED.npy FOLDER HP.tsv HPS.tsv OUT [back] : test B. MODE known: agreement in stretches whose file is known, by the share of samples at the limits (B1), and the place found again when hidden. MODE rest: the search in the stretches without a file (B2). Bytes only; no text is read or printed. Marks: CHECKS.txt"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys; HERE = os.path.dirname(os.path.abspath(__file__)); AV = sys.argv; back = "back" in AV
sys.argv = ["joint.py", AV[2], AV[4], "/dev/null", "/dev/null"]; src = open(HERE+"/../broad-rest/joint.py").read(); sys.path.insert(0, HERE+"/../broad-rest"); exec(src[:src.index('if "made" in sys.argv')].replace("__file__", "'"+HERE+"/../broad-rest/joint.py'"))
from scipy.signal import firwin
torch.set_num_threads(1); XC = np.load(AV[3], mmap_mode="r"); F = load(AV[4], back); names = list(F); M = 2048; Nf = 1 << 20
taps = torch.tensor(firwin(401, [520/RR, .4752], pass_zero=False, fs=1.), device=dev, dtype=torch.float32); filt = lambda v: torch.nn.functional.conv1d(v[..., None, :], taps[None, None], padding=200)[..., 0, :]
def ticks(z, t, m, ph):   # m values at the clock from time t; z at 44,100 a second
    s = (torch.arange(-200, m+200, device=dev, dtype=torch.float64)+ph)*FS/RR+t*FS; i0 = int(s[0])-4; v = torch.tensor(np.asarray(z[max(0, i0):int(s[-1])+6]).astype("f4"), device=dev); s = s-max(0, i0); h = s.floor().long(); u = (s-h).float(); f = lambda k: v[(h+k).clamp(0, len(v)-1)]; a, b, c, d = f(-1), f(0), f(1), f(2); return filt((b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a))))[None])[0, 200:-200]
st = []; bb = []; p = 0
for f in names: st.append(p); bb += [F[f], np.full(2*M, 128, "u1")]; p += len(F[f])+2*M
bb = np.concatenate(bb); st = np.array(st); GG = []
def search(P, top):
    """P: rows of M filtered values -> the highest places (height, place), at least 3 values apart"""
    P = P/P.norm(dim=1, keepdim=True).clamp(min=1e-3); H = torch.full((len(P), top), -1., device=dev); K = torch.zeros((len(P), top), dtype=torch.long, device=dev)
    for a in range(0, len(bb), Nf-M-600):
        z = torch.from_numpy(bb[a:a+Nf-500].astype("f4")).to(dev); l = len(z)
        if l < 2*M: continue
        w = filt((z-128)[None])[0]; Q = torch.cat([w.new_zeros(1).double(), (w.double()**2).cumsum(0)]); v = (Q[M:]-Q[:-M]).clamp(min=M*4.).sqrt().float(); G = torch.fft.rfft(w, Nf)
        for i in range(0, len(P), 32):
            r = torch.fft.irfft(G[None]*torch.fft.rfft(P[i:i+32], Nf).conj(), Nf)[:, :l-M+1]/v; mx = torch.nn.functional.max_pool1d(r[:, None], 5, 1, 2)[:, 0]; r = torch.where(r == mx, r, -1.); q, k = r.topk(top, 1); h = torch.cat([H[i:i+32], q], 1); kk = torch.cat([K[i:i+32], a+k], 1); q, j = h.topk(top, 1); H[i:i+32] = q; K[i:i+32] = kk.gather(1, j)
    return H.cpu().numpy(), K.cpu().numpy()
def find(z, T, top):   # both half steps of the clock together
    A = search(torch.stack([ticks(z, t, M, 0) for t in T]), top); B = search(torch.stack([ticks(z, t, M, .5) for t in T]), top); h = np.concatenate([A[0], B[0]], 1); k = np.concatenate([A[1].astype(float), B[1]-.5], 1); o = np.argsort(-h, 1)[:, :top]; return np.take_along_axis(h, o, 1), np.take_along_axis(k, o, 1)
def one_sided(T, C, it=700):
    """T: times; C: list of places (file, value) for each -> share of the energy over 520 Hz that the one-sided fit explains, and its level g"""
    J = [(i, j) for i in range(len(T)) for j in range(len(C[i]))]; E = np.full((len(T), max(map(len, C))), -9.); G = E.copy(); g0 = torch.arange(-.6, .61, .1, dtype=torch.float64); fd = torch.fft.rfftfreq(n//d, d/FS, device=dev); b = ((fd > 520) & (fd < 2100)).float(); h = lambda v: torch.fft.irfft(torch.fft.rfft(v-v.mean(1, keepdim=True))*b, n//d); Y = {}
    for a in range(0, len(J), 96):
        y = []; A = []
        for i, j in J[a:a+96]:
            if i not in Y: Y[i] = (wave(x, T[i], n)[0], wave(x, T[i], n)[1], torch.tensor(np.asarray(XC[int(round(T[i]*FS)):int(round(T[i]*FS))+n]).astype("f4"), device=dev))
            f, o = C[i][j]; w, t1, c = Y[i]; L = lay(F[f], o+(t1-T[i])*RR+g0, n, RR); v = like(hp(L), hp(c)); A.append(L[int(v.argmax())][::d]-128); y.append(w[::d])
        y = torch.stack(y); A = torch.stack(A); g, B, m = solve2(y, A, it); m = m.clamp(0, 255); e = 1-h(y-m).var(1)/h(y).var(1).clamp(min=.01); e0, g1 = e.cpu().numpy(), g.cpu().numpy()
        for q, (i, j) in enumerate(J[a:a+96]): E[i, j] = e0[q]; G[i, j] = g1[q]
        if a % 960 == 0: REST.clear()
    return E, G
n = FS//2; cl = lambda t: float(((lambda w: (w < 1.5) | (w > 253.5))(wave(x, t, n)[0])).float().mean()); rng = np.random.default_rng(10)
L = [l.rstrip("\n").split("\t") for l in open(AV[5])]; L = [(float(a), f, float(o), int(on), int(s)) for a, f, o, v, on, s in L]
if AV[1] == "known":
    W = [(a+u, f, o+u*RR) for a, f, o, on, s in L if on and s and f in F for u in (.1, .65, 1.2)]; W = [W[i] for i in rng.permutation(len(W))[:600]]; W = [w for w in W if F[w[1]][int(w[2]):int(w[2])+2200].std() > 15 and 0 <= w[2] < len(F[w[1]])-2300]; T = [w[0] for w in W]; s = np.array([cl(t) for t in T]); print("windows of known stretches:", len(W))
    C = [[(f, o)]+[(f, float(q)) for q in rng.integers(100, len(F[f])-2400, 20)] for t, f, o in W]; E, G = one_sided(T, C); P = np.zeros(E.shape); g0 = torch.arange(-.6, .61, .1, dtype=torch.float64)
    for i, t in enumerate(T):
        y, t1 = wave(x, t, n); P[i] = [float(like(hp(lay(F[f], o+(t1-t)*RR+g0, n, RR)), hp(y)).max()) for f, o in C[i]]
    hr, kr = find(np.asarray(x[:3199*FS]).astype("f4")/128, T, 1); hc, kc = find(XC, T, 30); true = np.array([st[names.index(f)]+o for t, f, o in W]); near = lambda k: np.abs(k-true[:, None]) < 2.5
    Q = [[(names[j], k-st[j]) for k in kc[i] for j in [np.searchsorted(st, k, "right")-1]] for i in range(len(T))]; E2, _ = one_sided(T, Q); b = E2.argmax(1); fin = near(kc)[range(len(T)), b]; second = np.sort(np.where(near(kc), -9, E2), 1)[:, -1]; np.savez(AV[7], T=T, s=s, E=E, P=P, near=near(kc), E2=E2, raw=near(kr)[:, 0], kc=kc, true=true)
    print("share at the limits | windows | plain likeness, right place; leads all 20 | one-sided fit, energy explained over 520 Hz: right place, best of 20 others; leads all 20 | place hidden, all bytes of all files: plain finds, completed finds, among its first 30, after the one-sided fit")
    for a, c in ((0, .2), (.2, .4), (.4, .6), (.6, .8), (.8, 1.01)):
        k = (s >= a) & (s < c)
        if k.sum(): print("%3d to %3d %% | %4d | %.2f; %.2f | %.3f, %.3f; %.2f | %.2f %.2f %.2f %.2f" % (100*a, min(100, 100*c), k.sum(), np.median(P[k, 0]), (P[k, 0] > P[k, 1:].max(1)).mean(), np.median(E[k, 0]), np.median(E[k, 1:].max(1)), (E[k, 0] > E[k, 1:].max(1)).mean(), near(kr)[k, 0].mean(), near(kc)[k, 0].mean(), near(kc)[k].any(1).mean(), fin[k].mean()))
    print("energy explained: right places, tenths", np.quantile(E[:, 0], [.05, .1, .25, .5]).round(3), "| best wrong place after the search", np.quantile(second, [.5, .9, .99]).round(3))
else:
    S = [l.rstrip("\n").split("\t") for l in open(AV[6])]; cov = np.zeros(3300*20, bool)
    for a, f, o, on, s in L:
        if on: cov[int(a*20):int((a+8192/RR)*20)] = True
    for q in S:
        if q[4] == "1": cov[int(float(q[0])*20):int((float(q[0])+1024/RR)*20)] = True
    T = [t for t in np.arange(0, 3197, .25) if not cov[int(t*20):int((t+.5)*20)].any() and float(wave(x, t, n)[0].std()) > 5]; T = [t for i, t in enumerate(T) if i < 700 or cl(t) > .4] if back else T; print("windows of half a second (every quarter) that touch no known line: %d of 12788%s" % (len(T), ", files reversed" if back else ""), flush=True); R1 = []
    for i in range(0, len(T), 64):
        t = T[i:i+64]; hc, kc = find(XC, t, 30); Q = [[(names[j], k-st[j]) for k in kc[a] for j in [np.searchsorted(st, k, "right")-1]] for a in range(len(t))]; E, G = one_sided(t, Q); b = E.argmax(1)
        for a in range(len(t)): R1.append((t[a], Q[a][b[a]][0], Q[a][b[a]][1], E[a, b[a]], G[a, b[a]], hc[a, 0], cl(t[a])))
    with open(AV[7], "w") as h:
        for r in R1: h.write("%.2f\t%s\t%.1f\t%.4f\t%.3f\t%.3f\t%.3f\n" % r)
