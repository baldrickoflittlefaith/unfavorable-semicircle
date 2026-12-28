"""completed.py COMPLETED.npy FOLDER OUT.tsv [back] [rate=1.0] [from= to=] : analysis/broad-rest/hp.py on the completed wave (complete.py). Changed: the two lines that load the sound. rate: file values a tick of the clock."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../broad-rest")); from common import *; from scipy.signal import firwin
lim = .15; kw = dict(a.split("=") for a in sys.argv if "=" in a); rate = float(kw.get("rate", 1)); RR = 4419.1909*rate; x = np.load(sys.argv[1], mmap_mode="r"); B = load(sys.argv[2], "back" in sys.argv); n = int(kw.get("n", 8192)); hop = n//2; lim = float(kw.get("lim", .15)); N = 1 << 20
K = int(3198*RR); hi = min(2100/RR, .4775); taps = torch.tensor(firwin(401, [520/RR, hi], pass_zero=False, fs=1.), device=dev, dtype=torch.float32)
X = torch.tensor(np.asarray(x[:3199*FS]).astype("f4"), device=dev)
def ticks(ph): s = (torch.arange(K, device=dev, dtype=torch.float64)+ph)*FS/RR; h = s.floor().long(); u = (s-h).float(); f = lambda k: X[(h+k).clamp(0, len(X)-1)]; a, b, c, d = f(-1), f(0), f(1), f(2); return b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))
filt = lambda v: torch.nn.functional.conv1d(v[None, None], taps[None, None], padding=200)[0, 0]
P = []
for ph in (0, .5): v = filt(ticks(ph)); P.append(v.unfold(0, n, hop))
raw = ticks(0).unfold(0, n, hop).std(1).cpu().numpy(); P = torch.cat(P); m = len(P)//2; nm = P.norm(dim=1, keepdim=True); P = P/nm.clamp(min=n**.5*.3); st = []; b = []; p = 0; names = list(B)
for f in names: st.append(p); b += [B[f], np.full(2*n, 128, "u1")]; p += len(B[f])+2*n
b = np.concatenate(b); st = np.array(st); best = torch.zeros(2*m, device=dev); at = torch.zeros(2*m, device=dev, dtype=torch.long)
for a in range(0, len(b), N-n-600):
    z = torch.from_numpy(b[a:a+N-500].astype("f4")).to(dev); l = len(z)
    if l < 2*n: continue
    w = filt(z-128); Q = torch.cat([w.new_zeros(1).double(), (w.double()**2).cumsum(0)]); v = (Q[n:]-Q[:-n]).clamp(min=n*4.).sqrt().float(); G = torch.fft.rfft(w, N)
    for i in range(0, 2*m, 32):
        r = torch.fft.irfft(G[None]*torch.fft.rfft(P[i:i+32], N).conj(), N)[:, :l-n+1]/v; q, k = r.max(1); g = q > best[i:i+32]; best[i:i+32] = torch.where(g, q, best[i:i+32]); at[i:i+32] = torch.where(g, a+k, at[i:i+32])
best = best.cpu().numpy().reshape(2, m); at = at.cpu().numpy().reshape(2, m); j = best.argmax(0); v = best[j, range(m)]; k = at[j, range(m)]; f = np.searchsorted(st, k, "right")-1; o = k-st[f]-j*.5; t = np.arange(m)*hop; line = o-t; ok = v >= lim; snd = raw >= 5/128*128
on = np.array([ok[i] and sum(1 for u in range(max(0, i-3), min(m, i+4)) if u != i and ok[u] and f[u] == f[i] and abs(line[u]-line[i]) <= 1.1) >= 2 for i in range(m)])
with open(sys.argv[3], "w") as h:
    for i in range(m): h.write("%.4f\t%s\t%.1f\t%.3f\t%d\t%d\n" % (t[i]/RR, names[f[i]], o[i], v[i], on[i], snd[i]))
q = v[~on & snd]; tot = {}
for i in np.where(on)[0]: tot[names[f[i]]] = tot.get(names[f[i]], 0)+1
print("rate %.4f%s: %d windows, %d with sound; on lines %d = %.1f%%; likeness there median %.3f; the others: median %.3f, 99%% %.3f, over the limit: %d" % (rate, " reversed" if "back" in sys.argv else "", m, snd.sum(), on.sum(), 100*(on & snd).sum()/snd.sum(), np.median(v[on]) if on.any() else 0, np.median(q), np.quantile(q, .99), (q >= lim).sum())); print(" by file:", sorted(tot.items(), key=lambda u: -u[1])[:20], flush=True)
