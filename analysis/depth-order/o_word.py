"""S3 of CHECKS.txt and the test for copies.  PYTHON -B o_word.py > o_word.txt      writes DEPTH-event-*.mp3"""
from o_lib import *; rng = np.random.default_rng(5)
Y = np.load(W/"best.npy").astype(float); K = np.load(W/"best_mark.npy"); z = np.load(W/"o_ev.npz"); ev = z["ev"]; hop = 441; L = 90; q5 = 4; r = R//q5; y = resample_poly(Y, 1, q5); D = np.load(W/"o_bands.npz")["D"]
for u, v in ((250, 3000), (550, 3000), (80, 3000)):
    b = resample_poly(bp(Y, u, v), 1, 5); FQ = [np.fft.rfft(b[int(e*hop/5):int((e+L)*hop/5)], 1 << 15) for e in ev]; FQ = [a/np.sqrt((np.abs(a)**2).sum()*2/(1 << 15)) for a in FQ]; m = sorted((float(np.abs(np.fft.irfft(FQ[i]*np.conj(FQ[j]), 1 << 15)).max()) for i in range(len(ev)) for j in range(i)), reverse=True); print(f"copies? waves {u} to {v} Hz: the three most alike of {len(m)} pairs {np.round(m[:3], 2).tolist()}")
N, HP = 512, 64; w = np.sin(np.pi*(np.arange(N)+.5)/N); PAD = 25
def stft(x): return np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(x, N), N)[::HP]*w, axis=1)
def istft(S, n): 
    o = np.zeros(len(S)*HP+2*N); s = np.fft.irfft(S, N, axis=1)*w
    for i, a in enumerate(s): o[i*HP:i*HP+N] += a
    return o[N:N+n]*2*HP/N
def env(S, c=30): C = np.fft.irfft(np.log(np.abs(S)+1e-5), axis=1); C[:, c:N-c+1] = 0; return np.fft.rfft(C, axis=1).real
def cut(e): a = int((e-PAD)*hop/q5); return y[a:a+int((L+2*PAD)*hop/q5)]
def pat(e): d = np.nan_to_num(D[e-PAD:e+L+PAD]); return d-d.mean(0)
def lay(evs, rounds=5):
    st = (.85, .92, 1., 1.08, 1.16); A = []
    for e in evs:
        g = pat(e); o = []
        for s in st:
            t = np.clip((np.arange(L)-L/2)*s+PAD+L/2, 0, L+2*PAD-1)
            for d in range(-15, 16): i = np.clip(t+d, 0, L+2*PAD-1.001); j = i.astype(int); x = g[j]*(1-i+j)[:, None]+g[j+1]*(i-j)[:, None]; o.append((x-x.mean()).ravel())
        o = np.array(o); A.append(o/np.linalg.norm(o, axis=1, keepdims=True))
    p = np.full(len(evs), 2*31+15); M = np.array([a[i] for a, i in zip(A, p)])
    for _ in range(rounds):
        for k in range(len(A)): p[k] = (A[k]@(M.sum(0)-M[k])).argmax(); M[k] = A[k][p[k]]
    S = M.sum(0); fit = np.array([M[k]@(S-M[k])/np.linalg.norm(S-M[k]) for k in range(len(A))]); return fit, [(st[i//31], i%31-15) for i in p]
use = [e for e in ev if e > PAD+30 and e+L+PAD < len(D) and not np.isnan(D[e-PAD:e+L+PAD, 0]).sum() > 12 and not 2400 < e < 2780]
def average(evs, fit, how):
    b = np.argsort(-fit)[:28]; Ss = [(stft(cut(evs[i])), how[i]) for i in b]; T = int((L+2*PAD)*hop/q5); n = len(Ss[0][0]); mid = (n-1)/2; fr = hop/q5/HP; base = Ss[0]; o = []
    for S, (s, d) in Ss:
        s0, d0 = base[1]; t = (np.arange(n)-mid-d0*fr)/s0*s+mid+d*fr; t = np.clip(t, 0, n-1.001); j = t.astype(int); E = env(S); o.append(E[j]*(1-t+j)[:, None]+E[j+1]*(t-j)[:, None])
    av = np.mean(o, 0); S = base[0]; g = np.exp(np.clip(av-env(S), -3, 3)); return istft(S*g, T), b
fit, how = lay(use); print("events used", len(use), "| fit to the average of the others 10/50/90%", np.round(np.percentile(fit, [10, 50, 90]), 2).tolist()); x, b = average(use, fit, how); print("the 28 best begin at (s):", [round(use[i]*hop/R, 1) for i in sorted(b, key=lambda i: use[i])], "| fit", round(fit[b].min(), 2), "to", round(fit[b].max(), 2))
sil = np.zeros(int(.5*r)); fade = lambda a: a*np.minimum(1, np.minimum(np.arange(len(a)), np.arange(len(a))[::-1])/(.03*r)); f = lambda a: fade(bp(resample_poly(a, q5, 1), 60, 4000)[::1][::q5]) if False else fade(a)
rep = lambda a, k=4: np.concatenate([np.r_[f(a), sil] for _ in range(k)]); up = lambda a: bp(resample_poly(a, q5, 1), 60, 4800); save(H/"DEPTH-event-averaged.mp3", up(rep(x)))
# waves added
s0 = cut(use[b[0]]); acc = s0/np.linalg.norm(s0); n = len(s0)
for i in b[1:]:
    c = cut(use[i]); s, d = how[i]; c = np.roll(c, int((how[b[0]][1]-d)*hop/q5)); k = np.fft.irfft(np.fft.rfft(acc, 2*n)*np.conj(np.fft.rfft(c, 2*n))); lim = int(.012*r); sh = max(range(-lim, lim), key=lambda v: k[v]); acc = acc+np.roll(c, sh)/np.linalg.norm(c)
save(H/"DEPTH-event-waves-added.mp3", up(rep(acc))); save(H/"DEPTH-event-12-in-a-row.mp3", up(np.concatenate([np.r_[f(cut(use[i])/np.abs(cut(use[i])).max()), sil[:len(sil)//2]] for i in b[:12]])))
ctl = []
while len(ctl) < 28:
    e = int(rng.integers(200, len(D)-200)); 
    if not np.isnan(D[e-PAD:e+L+PAD, 0]).sum() > 12: ctl.append(e)
fc, hc = lay(ctl); xc, _ = average(ctl, fc, hc); save(H/"DEPTH-event-averaged-control.mp3", up(rep(xc))); print("control, 28 random moments: fit 10/50/90%", np.round(np.percentile(fc, [10, 50, 90]), 2).tolist()); np.save(W/"o_word.npy", x); np.save(W/"o_word_ctl.npy", xc)
for s in (.67, 1.5): v = up(rep(x)); save(H/f"DEPTH-event-averaged-speed-{s}.mp3", v, rate=int(R*s))
