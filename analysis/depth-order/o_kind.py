"""R4 to R6 of CHECKS.txt.  PYTHON -B o_kind.py BUCKEYEFOLDER > o_kind.txt"""
from o_lib import *; import zipfile, io, wave, re
rng = np.random.default_rng(3); C = pieces()[:, 2000:-2000]; order = [k for k in SEQ if k >= 0]
def env(x): h = 220; q = bp(x, 250, 3000)**2; e = np.convolve(q, np.hanning(1323)/661, "same")[::h]; return db(e+1e-9)
def ratios(x):
    e = env(x); o = []; q = e.copy(); fl_ = np.percentile(e, 15)
    while True:
        i = int(q.argmax()); 
        if q[i] < fl_+14: return o
        a = i; b = i
        while a > 0 and e[a] > e[i]-10: a -= 1
        while b < len(e)-1 and e[b] > e[i]-10: b += 1
        if a > 0 and b < len(e)-1:
            u = np.flatnonzero(e[a:i+1] > e[i]-3); v = np.flatnonzero(e[i:b+1] > e[i]-3); o.append(np.log2((u[0]+1)/(b-i-v[-1]+1)))
        q[max(0, a-20):b+20] = -999
rec = [r for k in order for r in ratios(C[k])]
# talk through the same filter
def talk():
    out = []
    for sp in ("s03", "s06", "s10", "s11"):
        z = zipfile.ZipFile(f"{sys.argv[1]}/{sp}.zip"); n = sorted(q for q in z.namelist() if q.endswith(".zip"))[0]; y = zipfile.ZipFile(io.BytesIO(z.read(n))); wv = wave.open(io.BytesIO(y.read([q for q in y.namelist() if q.endswith(".wav")][0]))); x = np.frombuffer(wv.readframes(wv.getnframes()), np.int16)/32768; x = resample_poly(x, 441, wv.getframerate()//100); m = int(2.25*R); c = [x[i:i+m] for i in range(0, len(x)-m, m)]; c = [a for a in c if db((a**2).mean()) > db((x**2).mean())-6]; out += [(sp, c[i]) for i in rng.permutation(len(c))[:40]]
    return out
n = 1 << 17; ff = np.fft.rfftfreq(n, 1/R); ED = np.geomspace(60, 4000, 40); ps = lambda xs: np.array([np.mean([(np.abs(np.fft.rfft(x, n))**2)[(ff >= a) & (ff < b)].mean() for x in xs]) for a, b in zip(ED, ED[1:])]); cen = np.sqrt(ED[1:]*ED[:-1])
frames = lambda x: np.lib.stride_tricks.sliding_window_view(x, 4410)[::2205]
def quiet_and_loud():
    F = np.concatenate([frames(c) for c in C]); e = (np.concatenate([frames(c) for c in bp(C, 250, 3000)])**2).mean(1); q = F[e < np.quantile(e, .15)]; l = F[e > np.quantile(e, .8)]; return ps(q[rng.permutation(len(q))[:300]]), ps(l[rng.permutation(len(l))[:300]])
PQ, PL_ = quiet_and_loud(); T_ = talk(); LT = np.concatenate([frames(x) for _, x in T_]); e = (LT**2).mean(1); LT = LT[e > np.quantile(e, .6)]; PT = ps(LT[rng.permutation(len(LT))[:300]])
def shape(x, gain): F = np.fft.rfft(x, n); g = np.exp(np.interp(np.log(ff+1), np.log(cen), np.log(np.maximum(gain, 1e-12))))*.5**0; g = np.sqrt(g); return np.fft.irfft(F*g, n)[:len(x)]
Q = 4410; nz = lambda m: shape(rng.standard_normal(m), PQ/(Q*np.hanning(3).sum()*1.0)); GT = np.maximum(PL_-PQ, PL_*.01)/PT
fake = [(sp, shape(x, GT)+nz(len(x))) for sp, x in T_]; np.save(W/"o_gt.npy", np.array([cen, GT, PQ/Q])); fw = {sp: [r for s, x in fake if s == sp for r in ratios(x)] for sp in ("s03", "s06", "s10", "s11")}
print("R4 rise/fall of events, log2 (negative = rises faster). DEPTH: mean %.2f +- %.2f, %d events, from %d pieces"%(np.mean(rec), np.std(rec)/np.sqrt(len(rec)), len(rec), 100), "| talk, forwards, by man:", {k: round(float(np.mean(v)), 2) for k, v in fw.items()}, "(backwards: the sign changed)")
g = np.concatenate(list(fw.values())); boot = np.array([np.mean(rng.choice(g, len(rec))) for _ in range(4000)]); print("   middle 90%% of talk forwards, groups of the same size: %.2f to %.2f"%tuple(np.percentile(boot, [5, 95])))
# R5 lines
X = [np.concatenate([C[k] for k in h]) for h in (order[:50], order[50:])]; S = []
for x in X: m = 441000; S.append(np.mean([np.abs(np.fft.rfft(x[i:i+m]*np.hanning(m)))**2 for i in range(0, len(x)-m, m//2)], 0))
f1 = np.arange(len(S[0]))*.1; o = []
for i in np.flatnonzero((f1 > 20) & (f1 < 500)): r = [db(s[i]/np.median(s[i-20:i+21])) for s in S]; o.append((min(r), f1[i]))
print("R5 lines 20 to 500 Hz, the five strongest in both halves (dB, Hz):", [(round(a, 1), round(b, 1)) for a, b in sorted(o, reverse=True)[:5]], "| at 50, 60, 100, 120 Hz and these divided by the factors 2.0503, 4.2303, 1.52 (dB):", {round(h/k, 1): round(next(a for a, b in o if abs(b-round(h/k, 1)) < .05), 1) for h in (50, 60, 100, 120) for k in (1, 2.0503, 4.2303, 1.52) if h/k > 21}, "| lines of 6 dB:", sum(a >= 6 for a, b in o), "| control: a line added at 77 Hz, 20 dB under the rumble:", end=" ")
t = np.arange(len(X[0]))/R; c = []
for x in X: a = np.sqrt(2*(bp(x, 40, 200)**2).mean()/100); s = np.mean([np.abs(np.fft.rfft((x+a*np.sin(2*np.pi*77*np.arange(len(x))/R))[i:i+441000]*np.hanning(441000)))**2 for i in range(0, len(x)-441000, 220500)], 0); c.append(db(s[770]/np.median(s[750:791])))
print(round(min(c), 1), "dB"); pq = db(PQ); pl = db(PL_); print("   spectrum, Hz: quiet, loud (dB from the strongest)", [(int(a), round(b-pl.max()), round(c_-pl.max())) for a, b, c_ in zip(cen[::2], pq[::2], pl[::2])])
# pitch: spacing of overtones, autocorrelation of the band 300 to 2,000 Hz
B = bp(C, 200, 2000); P0 = []; V = []; L = 2646
for k in order:
    F = np.lib.stride_tricks.sliding_window_view(B[k], L)[::441]; e = (F**2).mean(1); F = F[e > np.quantile(e, .75)]
    for x in F: A = np.fft.irfft(np.abs(np.fft.rfft(x*np.hanning(L), 8192))**2)[:1500]; w_ = np.correlate(np.hanning(L), np.hanning(L), "full")[L-1:L+1499]; A = A/A[0]/(w_/w_[0]); i = 100+int(A[100:900].argmax()); V.append(A[i]); P0.append(R/i)
P0 = np.array(P0); V = np.array(V); print("   pitch of loud frames (spacing of overtones):", f"clear (over 0.6) in {(V > .6).mean():.0%}; 10/50/90% of these {np.round(np.percentile(P0[V > .6], [10, 50, 90])).tolist()} Hz")
# R6
z = np.load(os.environ["SIDES"]); res = []
for h in (0, 1):
    a, b = [bp(z[s][h][:, 1500:-1500].astype(float)/32768, 100, 4000) for s in ("Lh", "Rh")]; g_ = (a*b).sum(1)/(a*a).sum(1); d = b-g_[:, None]*a; res.append((g_, d, a))
r = [db((res[0][1][j]**2).mean()/(res[0][2][j]**2).mean()) for j in range(100)]; hl = 882; mx = []
for j in range(100):
    e = [db(np.convolve((res[h][1][j]**2), np.ones(int(.35*R))/int(.35*R), "valid")[::hl]) for h in (0, 1)]; l = db(np.convolve((res[0][2][j]**2), np.ones(int(.35*R))/int(.35*R), "valid")[::hl]); up = np.minimum(e[0]-np.median(e[0]), e[1]-np.median(e[1]))-np.maximum(l-np.median(l), 0); mx.append(up.max())
ag = np.median([like(res[0][1][j], res[1][1][j]) for j in range(100)]); print(f"R6 right against left: factor {np.median(res[0][0]):.4f}, spread over the pieces {np.std(res[0][0]):.4f}; rest after the best mix, middle {np.median(r):.1f} dB, most {max(r):.1f} dB; the rest agrees between the two halves of the copies at {ag:.2f}; parts of 0.35 s in which it rises 6 dB more than the sound itself: {sum(m > 6 for m in mx)} of 100 pieces (largest {max(mx):.1f} dB)")
