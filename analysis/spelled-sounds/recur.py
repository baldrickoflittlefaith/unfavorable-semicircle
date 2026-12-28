"""Detector A: does a soundtrack consist of short pieces that return as exact copies in changing company?  TORCHPYTHON -B recur.py LIST OUT.tsv [ID ...]   LIST: ID, seconds, channels, -, file. Graphics card, under 2 GB."""
import sys, os, subprocess, pathlib, numpy as np, torch
P = pathlib.Path(__file__).resolve().parents[2]; dev = "cuda"; torch.cuda.set_per_process_memory_fraction(.12); torch.set_num_threads(1); torch.backends.cuda.cufft_plan_cache[0].max_size = 4
R = 8000; N = 1 << 20; SIZE = {.025: 200, .1: 800, .4: 3200}; BACK = 0.25
def load(f, ch, a=0, dur=None):
    p = subprocess.Popen(["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "1"]+(["-ss", str(a)] if a else [])+["-i", str(P/f)]+(["-t", str(dur)] if dur else [])+["-map", "0:a:0", "-ac", str(ch), "-ar", str(R), "-f", "f32le", "-"], stdout=subprocess.PIPE); out = []
    while True:
        b = p.stdout.read(R*60*4*ch); z = np.frombuffer(b[:len(b)//(4*ch)*4*ch], "<f4").reshape(-1, ch)
        if not len(z): break
        out.append(z.astype("f2"))
    p.wait(); return np.concatenate(out) if out else np.zeros((0, ch), "f2")
def whiten(x):
    """one fixed filter for the whole channel: 1/spectrum, floor 40 dB under the top, 60 to 3,000 Hz"""
    M = 4096; w = torch.hann_window(M, device=dev); s = torch.zeros(M//2+1, device=dev); n = 0
    for i in range(0, max(1, len(x)-M), N//2):
        y = torch.tensor(x[i:i+N//2].astype("f4"), device=dev)
        if len(y) < M: continue
        s += (torch.fft.rfft(y.unfold(0, M, M//2)*w).abs()**2).sum(0); n += 1
    s = torch.nn.functional.avg_pool1d(s[None, None], 9, 1, 4)[0, 0]; s = s/(s.max()+1e-20); g = 1/torch.sqrt(s+1e-4); fr = torch.arange(M//2+1, device=dev)*R/M
    g[(fr < 60) | (fr > 3000)] = 0; h = torch.fft.irfft(g); h = torch.roll(h, M//2)*w; H = torch.fft.rfft(h, N); o = np.empty(len(x), "f2"); st = N-M
    for i in range(0, len(x), st):
        a = np.zeros(N, "f4"); lo = max(0, i-M//2); q = x[lo:i+st+M//2]; a[lo-(i-M//2):lo-(i-M//2)+len(q)] = q
        y = torch.fft.irfft(torch.fft.rfft(torch.tensor(a, device=dev))*H, N)[M:M+st].cpu().numpy(); o[i:i+st] = y[:len(o)-i]   # delay M/2 of the filter, M/2 of the lead
    return o/(np.sqrt(np.mean(o[::7].astype("f4")**2))+1e-9)
def search(x, pos, T, th=.6, keep=4000):
    """returns of the stretches x[p:p+T]; list of (place, likeness) arrays forwards, count backwards"""
    Y = np.array([x[p:p+T].astype("f4") for p in pos]); Y -= Y.mean(1, keepdims=True); Y /= np.sqrt((Y**2).sum(1, keepdims=True))+1e-9; K = len(pos)
    Y = np.concatenate([Y, Y[:, ::-1]]); F = torch.fft.rfft(torch.tensor(Y.copy(), device=dev), N).conj(); hit = [[] for _ in pos]; bw = np.zeros(K, int); st = N-T
    for i in range(0, max(1, len(x)-T), st):
        a = np.zeros(N, "f4"); q = x[i:i+N].astype("f4"); a[:len(q)] = q; t = torch.tensor(a, device=dev); m = min(st, len(q)-T+1)
        if m < 1: break
        c2 = torch.cumsum(t.double()**2, 0); c2 = torch.cat([c2.new_zeros(1), c2]); e = torch.sqrt((c2[T:T+m]-c2[:m]).clamp(min=0)).float()+.05*T**.5; S = torch.fft.rfft(t)
        for k in range(0, 2*K, 16):
            c = torch.fft.irfft(S*F[k:k+16], N)[:, :m]/e; q4 = T//4; c = torch.nn.functional.pad(c, (0, -m % q4)).view(len(c), -1, q4); pk, at = c.max(2); r, w = torch.nonzero((pk == torch.nn.functional.max_pool1d(pk[:, None], 5, 1, 2)[:, 0]) & (pk > th), as_tuple=True); v = pk[r, w].cpu().numpy(); w = (w*q4+at[r, w]).cpu().numpy()+i; r = r.cpu().numpy()+k   # highest of every half-length neighbourhood
            for j in np.unique(r):
                u = r == j
                if j < K: hit[j].append((w[u], v[u]))
                else: bw[j-K] += (np.abs(w[u]-pos[j-K]) > BACK*R).sum()
    o = []
    for p, h in zip(pos, hit):
        w = np.concatenate([a for a, _ in h]) if h else np.zeros(0, int); v = np.concatenate([b for _, b in h]) if h else np.zeros(0); g = np.abs(w-p) > BACK*R; o.append((w[g], v[g]))
    return o, bw
def extent(x, p, r, T, lim=30.):
    """common part of the places p and r: seconds before the start of p, seconds after it"""
    s = int(.05*R); out = []
    for sg in (-1, 1):
        k, bad, last = 0, 0, 0
        while k < lim/.05:
            a0 = p+(k*s if sg > 0 else -(k+1)*s); b0 = a0+r-p
            if min(a0, b0) < 0 or max(a0, b0)+s > len(x): break
            a, b = x[a0:a0+s].astype("f4"), x[b0:b0+s].astype("f4"); c = (a*b).sum()/(np.sqrt((a*a).sum()*(b*b).sum())+.05*.05*s)
            if c < .4: bad += 1
            else: bad = 0; last = k+1
            if bad == 2: break
            k += 1
        out.append(last*.05)
    return out
def probes(x, T, K=48):
    L = max(1, (len(x)-T)//K); e = np.array([np.mean(x[i:i+T].astype("f4")**2) for i in range(0, len(x)-T, max(T, len(x)//4000))]); md = np.median(e[e > 1e-3]) if (e > 1e-3).any() else 1; rng = np.random.default_rng(5); o = []
    for k in range(K):
        for _ in range(4):
            p = int(k*L+rng.integers(L))
            if p+T < len(x) and np.mean(x[p:p+T].astype("f4")**2) > .02*md: o.append(p); break
    if len(o) < 2*K//3:   # mostly silent: spread over the parts with sound instead (added later, see CHECKS.txt)
        g = np.flatnonzero(e > .02*md)*max(T, len(x)//4000); st = max(T, len(x)//4000)
        if len(g) > len(o): o = [int(p) for p in np.unique([g[int(k*len(g)/K)]+int(rng.integers(max(1, st-T+1))) for k in range(K)]) if p+T < len(x)]
    return o
def channels(x):
    if x.shape[1] == 1: return [("M", 0)]
    return [("L", 0), ("R", 1)] if np.abs(x[::3, 0].astype("f4")-x[::3, 1]).max() > .002 else [("LR", 0)]
def rows_of(xc, nm, rng):
    rows = []; y = whiten(xc)
    for sec, T in SIZE.items():
        pos = probes(y, T, 48 if len(y) > 60*R else 24)
        if not pos: continue
        h, bw = search(y, pos, T); nf = np.array([len(a) for a, _ in h]); ex = []; many = []
        for p, (w, v), b, n in zip(pos, h, bw, nf):
            good = n >= 3 and n >= 3*b
            m = np.median([sum(extent(y, p, r, T)) for r in rng.permutation(w)[:12]]) if good else np.nan; ex.append(m); many.append(good)
        many, ex = np.array(many), np.array(ex); short = many & (ex < 12)
        rows.append((nm, sec, len(pos), many.mean(), short.mean(), np.median(nf[many]) if many.any() else 0, np.nanmedian(ex) if many.any() else 0, np.median(np.concatenate([v for _, v in h])) if nf.sum() else 0, np.median(bw)))
    return rows
if __name__ == "__main__":
    ids = set(sys.argv[3:]); done = {l.split("\t")[0] for l in open(sys.argv[2])} if os.path.exists(sys.argv[2]) else set(); rng = np.random.default_rng(3)
    for l in open(sys.argv[1]):
        q = l.rstrip("\n").split("\t")
        if q[0] in done or (ids and q[0] not in ids): continue
        x = load(q[-1], min(2, int(q[2]))); rows = []
        for nm, c in channels(x) if len(x) > 3*R else []:
            if np.abs(x[:, c]).max() < 1e-3: rows.append((nm, 0, 0, 0, 0, 0, 0, 0, 0)); continue
            rows += rows_of(x[:, c], nm, rng)
        with open(sys.argv[2], "a") as o:
            for r in rows or [("-",)+(0,)*8]: o.write("%s\t%s\t%s\t%g\t%d\t%.2f\t%.2f\t%.0f\t%.2f\t%.2f\t%.0f\t%s\n" % ((q[0], q[1])+tuple(r)+(q[-1].split("/")[-1][:50],)))
