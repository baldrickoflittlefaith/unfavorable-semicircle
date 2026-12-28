"""clock.py LIST OUT.tsv [name part ...]: stage 1 of CHECKS.txt. One line for each rate that gives a LINE, one line 'none' for a side without any. Uses the graphics card (under 3 GB)."""
import sys, subprocess, pathlib, time, numpy as np, torch
P = pathlib.Path(__file__).resolve().parents[2]; N = 1 << 21; UP = 4; dev = "cuda"; torch.cuda.set_per_process_memory_fraction(.25)
ROUND = [50, 100, 150, 200, 250, 300, 400, 500, 600, 625, 750, 800, 1000, 1200, 1250, 1500, 2000, 2205, 2500, 2756.25, 3000, 4000, 4410, 4800, 5000, 16000/3, 5512.5, 6000, 7350, 8000, 9600, 10000, 11025, 12000, 16000, 20000, 22050, 24000, 32000]
def probe(f):
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name,sample_rate", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.strip().split(","); return q[0], int(q[1])
def cut(f, ch, sr, t=0., n=N):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", "%.6f" % t, "-i", str(f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(sr), "-t", "%.6f" % (n/sr), "-f", "f32le", "-"], capture_output=True).stdout; return np.frombuffer(b[:len(b)//(4*ch)*4*ch], "<f4").reshape(-1, ch).T.copy()
def sides(a):
    if len(a) == 1: return [("one", a[0])]
    d = a[0]-a[1]; big = max(a[0].std(), a[1].std(), 1e-9); return [("both", a[0])] if d.std() < big*.00316 else [("L", a[0]), ("R", a[1]), ("L-R", d/2)]
def smooth(p, k):
    c = torch.cat([torch.zeros(1, device=dev, dtype=torch.float64), torch.cumsum(p.double(), 0)]); n = len(p); i = torch.arange(n, device=dev); a = (i-k).clamp(min=0); b = (i+k+1).clamp(max=n); return ((c[b]-c[a])/(b-a)).float()
def waves(x, sr):
    """tone-limited wave and the same whitened, both at UP times the rate, loudness even"""
    n = len(x); F = torch.fft.rfft(torch.tensor(x-x.mean(), device=dev)); p = F.abs()**2; m = smooth(p, 150); q = torch.minimum(p, m*4); m2 = smooth(q, 150)+1e-20; F = F*torch.sqrt((m2*16).clamp(max=1e30)/torch.maximum(p, m2*16)); F[:int(8*n/sr)] = 0; out = []
    for w in (0, 1):
        G = F/torch.sqrt(smooth(F.abs()**2, int(60*n/sr)+20)+m2.max()*1e-7) if w else F
        Z = torch.zeros(n*UP//2+1, dtype=torch.complex64, device=dev); Z[:len(G)] = G; y = torch.fft.irfft(Z, n*UP); e = torch.sqrt(smooth(y*y, (1 << 14)*UP//2)); y = torch.where(e > 1e-9, y/(e+1e-12), torch.zeros_like(y)); out.append(y)
    return out
def lines(y, pw, sr):
    z = y.clamp(-4, 4)**pw; n = len(y); S = torch.fft.rfft(z-z.mean()).abs()**2; k = min(len(S), int(48300*n/(UP*sr))); S = S[:k]; b = S[:k//301*301].reshape(-1, 301).median(1).values; b = b.repeat_interleave(301); b = torch.cat([b, b[-1:].expand(k-len(b))]); return S/(b+1e-20)
def place(y, r, sr, D=24):
    n = int((len(y)-8)*r/(UP*sr)); o = []; t = torch.arange(n, device=dev, dtype=torch.float64); k = 24 if n < 300000 else 4
    for d in range(0, D, k):
        q = (t[None]+torch.arange(d, d+k, device=dev, dtype=torch.float64)[:, None]/D)*(UP*sr/r); i = q.long(); w = (q-i).float(); v = y[i]*(1-w)+y[i+1]*w; s = v.var(1); o.append(torch.stack([((v-v.mean(1, keepdim=True))**4).mean(1)/(s*s+1e-20), s], 1))
    return torch.cat(o).cpu().numpy().astype(float)
swing = lambda v: float((v.max()-v.min())/(v.mean()+1e-20))
if __name__ == "__main__":
    out = pathlib.Path(sys.argv[2]); done = {l.split("\t")[0] for l in open(out)} if out.exists() else set(); o = open(out, "a")
    if not done: o.write("id\tside\tcodec\tfs\tcurve\trate\tstretches\tline\tK\tK wrong\tV\tV wrong\tplace\tblock multiple\tCLOCK\tfile\n")
    for l in open(P/sys.argv[1]):
        i, d, ch, _, f = l.rstrip("\n").split("\t"); ch = min(int(ch), 2); d = float(d)
        if i in done or (sys.argv[3:] and not any(s in f for s in sys.argv[3:])): continue
        t0 = time.time(); c, sr = probe(P/f); base = 50. if c == "opus" else sr/1152 if c == "mp3" else sr/1024; name = f.split("/")[-1][:50]; T = N/sr
        if d <= T*2: a = cut(P/f, ch, sr, 0, 2*N); h = a.shape[1]//2//2*2; A = [a[:, :h], a[:, h:2*h]]
        else: K = min(10, int(d/T)); A = [cut(P/f, ch, sr, s) for s in np.linspace(0, d-T-1, K)]
        A = [a[:, :a.shape[1]//1024*1024] for a in A if a.shape[1] > 9000 and np.abs(a).max() > 3e-4]
        if not A: o.write(f"{i}\t-\t{c}\t{sr}\tsilent"+"\t"*10+f"\t{name}\n"); continue
        nm = [s for s, _ in max((sides(a) for a in A), key=len)]
        for k, s in enumerate(nm):
            X = []
            for a in A:
                q = sides(a); v = dict(q).get(s); v = a[k % len(a)] if v is None and s != "L-R" else v
                if v is not None and np.abs(v).max() > 3e-4: X.append(v)
            if not X: o.write(f"{i}\t{s}\t{c}\t{sr}\tsilent"+"\t"*10+f"\t{name}\n"); continue
            hit = {}
            for j, x in enumerate(X):
                W = waves(x, sr)
                for cu, (y, pw) in {"4": (W[0], 4), "w4": (W[1], 4), "w2": (W[1], 2)}.items():
                    R = lines(y, pw, sr); g = (torch.nonzero(R > 25)[:, 0]).cpu().numpy(); fr = g*sr/len(x); v = R[torch.tensor(g, device=dev)].cpu().numpy() if len(g) else []
                    for a, b in sorted(zip(fr, v), key=lambda z: -z[1])[:400]:
                        if a >= 50: hit.setdefault(cu, []).append((float(a), float(b), j))
                del W
            rows = {}
            for cu, H in hit.items():
                H.sort(key=lambda z: -z[1]); fa, va, ja = map(np.array, zip(*H)); used = []; tol = max(.06, 1.5*sr/min(len(x) for x in X))
                for a, b, j in H:
                    if any(abs(a-u) < .5 for u in used) or abs(a/base-round(a/base))*base < .07: continue
                    g = {}
                    for q in np.flatnonzero(np.abs(fa-a) <= tol): g[ja[q]] = max(g.get(ja[q], 0), va[q])
                    if len(g) >= 2: used.append(a); rows.setdefault(round(a, 1), (cu, a, len(g), sorted(g.values())[-2]))
                    if len(used) >= 60: break
            for a in ROUND: rows.setdefault(round(a, 1), ("round", a, 0, 0.))
            Y = [waves(x, sr)[0] for x in X[:: max(1, len(X)//4)][:4]]; n0 = 0
            for cu, a, ns, st in sorted(rows.values(), key=lambda z: -z[3]):
                mult = abs(a/base-round(a/base))*base < .07; T4 = []
                for y in Y:
                    k0 = place(y, a, sr); kw = [place(y, a*e, sr) for e in (.9863, 1.0137)]; K = swing(k0[:, 0]); Kw = max(swing(u[:, 0]) for u in kw); T4.append((K >= .03 and K >= 4*Kw, K, Kw, swing(k0[:, 1]), max(swing(u[:, 1]) for u in kw), int(k0[:, 0].argmax())))
                ok = sum(t[0] for t in T4) >= 2; b = max(T4, key=lambda t: t[1] if t[0] else -1/(1+t[1]))
                if ok: n0 += 1; o.write(f"{i}\t{s}\t{c}\t{sr}\t{cu}\t{a:.3f}\t{ns}/{len(X)}\t{st:.0f}\t{b[1]:.3f}\t{b[2]:.3f}\t{b[3]:.3f}\t{b[4]:.3f}\t{b[5]}\t{round(a/base) if mult else ''}\t{sum(t[0] for t in T4)}/{len(T4)}\t{name}\n")
            if not n0: o.write(f"{i}\t{s}\t{c}\t{sr}\tnone"+"\t"*10+f"\t{name}\n")
            del Y
        o.flush(); torch.cuda.empty_cache(); print(i, name, len(A), "stretches %.0f s" % (time.time()-t0), flush=True)
