"""S2 of CHECKS.txt.  PYTHON -B o_shape.py BUCKEYEFOLDER > o_shape.txt"""
from o_lib import *; import zipfile, io, wave, re
STRICT = len(sys.argv) > 2      # second run: events by loudness alone, words of nearly one length
rng = np.random.default_rng(4); hop = 441; win = 1764; ED = np.geomspace(90, 3000, 25); f = np.fft.rfftfreq(4096, 1/R); w = np.hanning(win); L = 90; PADF = 24
def bands(x): X = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(x, win//2), win)[::hop]*w, 4096))**2; return np.stack([X[:, (f >= p) & (f < q)].mean(1) for p, q in zip(ED, ED[1:])], 1)
cen, GT, PQ = np.load(W/"o_gt.npy"); n = 1 << 17; ff = np.fft.rfftfreq(n, 1/R); crv = lambda g: np.sqrt(np.exp(np.interp(np.log(ff+1), np.log(cen), np.log(np.maximum(g, 1e-14))))); GF, NF_ = crv(GT), crv(PQ)
noise = lambda m: np.fft.irfft(np.fft.rfft(rng.standard_normal(n))*NF_, n)[:m]
NQ = np.median(np.concatenate([bands(noise(100000)) for _ in range(6)]), 0)
Y = np.load(W/"best.npy").astype(float); K = np.load(W/"best_mark.npy"); ev = np.load(W/"o_ev.npz")["ev"]; Dq = []; X = []; keep = []; m = (L+2*PADF)*hop
if STRICT:
    e_ = np.convolve(db(bp(Y, 250, 3000)**2+1e-7)[::hop] if False else db(np.convolve(bp(Y, 250, 3000)**2, np.ones(4410)/4410, "same")[::hop]+1e-9), np.ones(40)/40, "same"); q_ = e_.copy(); q_[:35] = -999; q_[2480:2770] = -999; ev = []
    while len(ev) < 141: i = int(q_.argmax()); ev.append(i-45); q_[max(0, i-110):i+110] = -999
    ev = np.array(sorted(x for x in ev if x > 0))
for e in ev:
    a = (e-PADF)*hop
    if a < 13000 or a+m > len(Y) or (K[e*hop:(e+L)*hop] % 4 == 0).mean() > .11 or (K[a:a+m] == 0).any() or 24.9*R < a+m < 25.4*R: continue
    X.append(bands(Y[a:a+m])[:L+2*PADF]); keep.append(e)
flo = np.load(W/"o_bands.npz"); qn = np.percentile(np.concatenate(X), 20, axis=0); X = np.stack([np.clip(db(x/qn), 0, 40) for x in X]); print("events used:", len(X), "of", len(ev), "| level over the noise, 90% point (dB):", round(float(np.percentile(X[:, :, 8:], 90)), 1))
def group(G, colour=False):
    """G (k, L+2P, 24): score after laying on"""
    st = [1.] if False else (.8, .9, 1., 1.12, 1.25); A = []
    for g in G:
        o = []
        for s in st:
            i = np.clip(((np.arange(L+2*PADF)-PADF-L/2)*s+PADF+L/2), 0, L+2*PADF-1); j = i.astype(int); h = np.minimum(j+1, L+2*PADF-1); z = g[j]*(1-(i-j))[:, None]+g[h]*(i-j)[:, None]
            if colour: z = z-z.mean(1, keepdims=True)
            o.append(np.stack([z[PADF+d:PADF+d+L] for d in range(-15, 16, 3)]))
        o = np.concatenate(o); o = o-o.mean(1, keepdims=True); A.append(o.reshape(len(o), -1))
    A = np.stack(A); A /= np.linalg.norm(A, axis=2, keepdims=True)+1e-9; pick = np.full(len(A), 2*11+5); M = A[np.arange(len(A)), pick]
    for _ in range(4):
        for k in range(len(A)): t = M.sum(0)-M[k]; c = A[k]@t; M[k] = A[k][c.argmax()]
    S = M.sum(0); return float(np.mean([M[k]@(S-M[k])/np.linalg.norm(S-M[k]) for k in range(len(A))]))
same, diff, who = [], [], []
for sp in "s03 s06 s10 s11 s13 s15 s19 s22".split():
    tok = {}; z = zipfile.ZipFile(f"{sys.argv[1]}/{sp}.zip")
    for nme in sorted(q for q in z.namelist() if q.endswith(".zip")):
        y = zipfile.ZipFile(io.BytesIO(z.read(nme))); wv = wave.open(io.BytesIO(y.read([q for q in y.namelist() if q.endswith(".wav")][0]))); sr = wv.getframerate(); x = np.frombuffer(wv.readframes(wv.getnframes()), np.int16)/32768; t0 = 0
        for l in y.read([q for q in y.namelist() if q.endswith(".words")][0]).decode("latin1").split("#\n", 1)[-1].splitlines():
            g = re.match(r"\s*([\d.]+)\s+\d+\s+([^;]+);", l)
            if not g: continue
            t1 = float(g[1]); wd = g[2].strip().lower()
            if re.fullmatch(r"[a-z']+", wd) and (.40 <= t1-t0 <= .70 if STRICT else .35 <= t1-t0 <= 1.0) and len(tok.setdefault(wd, [])) < 12: tok[wd].append(x[int(t0*sr):int(t1*sr)])
            t0 = t1
    def pat(a):
        a = resample_poly(a, 441, sr//100); a = a*np.minimum(1, np.minimum(np.arange(len(a)), np.arange(len(a))[::-1])/400); a = np.fft.irfft(np.fft.rfft(a, n)*GF, n)[:len(a)]; tgt = 10**(rng.choice(LV)/20); a = a/np.sqrt((bp(a, 250, 3000)**2).max()+1e-12)*tgt if False else a; b = noise(m); p = PADF*hop+int(rng.integers(0, 2000)); b[p:p+len(a)] += a[:m-p]; return np.clip(db(bands(b)[:L+2*PADF]/NQ), 0, 40)
    LV = np.array([0.]); full = {k: [pat(a) for a in v] for k, v in tok.items() if len(v) == 12}; ks = sorted(full); ks = ks[:: max(1, len(ks)//14)][:14]; many = {k: v for k, v in tok.items() if len(v) >= 1}; kk = sorted(many); 
    for k in ks: same.append((group(full[k]), group(full[k], True))); who.append(sp+" "+k)
    for _ in range(14):
        c = rng.choice(len(kk), 12, replace=False)
        if STRICT:
            al = [(len(a)/sr, i, a) for i, k_ in enumerate(kk) for a in many[k_]]; mid = rng.choice(len(al)); near = [q for q in al if abs(q[0]-al[mid][0]) < .06]; pick = {}
            for q in rng.permutation(len(near)): pick.setdefault(near[q][1], near[q][2])
            if len(pick) < 12: continue
            g = [pat(a) for a in list(pick.values())[:12]]; diff.append((group(g), group(g, True))); continue
        g = [pat(many[kk[i]][rng.integers(len(many[kk[i]]))]) for i in c]; diff.append((group(g), group(g, True)))
    print(sp, "words with 12 tokens:", len(full), "used", len(ks), flush=True)
same, diff = np.array(same), np.array(diff); auc = lambda a, b: float((np.searchsorted(np.sort(b), a)).mean()/len(b)); rec = np.array([(group(X[c]), group(X[c], True)) for c in (rng.choice(len(X), 12, replace=False) for _ in range(300))])
rnd = []
for _ in range(100):
    g = []
    while len(g) < 12:
        a = int(rng.integers(13000, len(Y)-m)); 
        if (K[a:a+m] % 4 == 0).mean() < .1 and not (K[a:a+m] == 0).any(): g.append(np.clip(db(bands(Y[a:a+m])[:L+2*PADF]/qn), 0, 40))
    rnd.append((group(g), group(g, True)))
rnd = np.array(rnd)
for i, nme in enumerate(("whole pattern (main)", "colour alone")): p = lambda v: np.round(np.percentile(v[:, i], [5, 50, 95]), 3).tolist(); print(f"{nme}: area same against different words {auc(same[:, i], diff[:, i]):.3f} | 5/50/95%: one word {p(same)}, different words {p(diff)}, THE RECORDING {p(rec)}, the recording at random moments {p(rnd)} | share of different-word groups under the recording's middle {(diff[:, i] < np.median(rec[:, i])).mean():.2f}, of one-word groups {(same[:, i] < np.median(rec[:, i])).mean():.2f}")
# waves: is any event a copy of another?
yb = resample_poly(bp(Y, 80, 3000), 1, 5); r = R/5; q = [yb[int(e*hop/5):int((e+L)*hop/5)] for e in keep]; nF = 1 << 15; FQ = [np.fft.rfft(a, nF)/np.linalg.norm(a) for a in q]; mx = np.array([[np.abs(np.fft.irfft(FQ[i]*np.conj(FQ[j]), nF)).max() for j in range(i)]+[0]*(len(q)-i) for i in range(len(q))]); i, j = np.unravel_index(mx.argmax(), mx.shape); yh = resample_poly(bp(Y, 250, 3000), 1, 5); q = [yh[int(e*hop/5):int((e+L)*hop/5)] for e in keep]; FQ = [np.fft.rfft(a, nF)/np.linalg.norm(a) for a in q]; m2 = max(np.abs(np.fft.irfft(FQ[i]*np.conj(FQ[j]), nF)).max() for i in range(len(q)) for j in range(i))
B2 = sorted(((float(np.abs(np.fft.irfft(FQ[i]*np.conj(FQ[j]), nF)).max()), i, j) for i in range(len(q)) for j in range(i)), reverse=True)[:6]
def nofill(e): return round(float((K[int(e*hop):int((e+L)*hop)] == 4).sum()/R), 3)
print("highest pairs of waves, 250 to 3,000 Hz: likeness, begins (s), calculated part (s):", [(round(a, 2), round(keep[i]*hop/R, 2), nofill(keep[i]), round(keep[j]*hop/R, 2), nofill(keep[j])) for a, i, j in B2])
print(f"waves of whole events, 80 to 3,000 Hz: highest likeness of two {mx.max():.2f} (at {keep[i]*hop/R:.1f} and {keep[j]*hop/R:.1f} s); 250 to 3,000 Hz {m2:.2f}; a copy gives 0.9")
