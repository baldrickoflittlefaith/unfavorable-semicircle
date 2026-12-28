"""search.py NOISES_DIR HULL.npy OUT : are samples of ⊕BELT, ⊕BROTHER and ⊕RATE pieces of season 15's noises (which hold BRILL 49999's file), or of HULL's file? Free speed.
5 loud pieces a soundtrack, from its louder side, laid at 1,084 speeds (1 to 32 times slower, steps of 0.32%), 400 values long, slid along the library (of a noise over 10 s only the first 10 s). Control: the same pieces backwards. Reach: 24 pieces of the library itself, slowed and coded as AAC by us.
Run with the torch python."""
import sys, os, glob, subprocess, numpy as np, torch
from lib import *
dev = "cuda"; rng = np.random.default_rng(2); N = 400
def dec(f, sr=44100): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-ar", str(sr), "-ac", "2", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype("f8")
lib = []; tag = []; seen = []
for f in sorted(glob.glob(sys.argv[1]+"/*")):
    x = dec(f)[:441000]
    for c in (0, 1):
        y = x[:, c]
        if y.std() < 1e-3: continue
        m = 2**int(np.log2(len(y))); s = np.abs(np.fft.rfft(y[:16384], 16384)); s /= np.linalg.norm(s)+1e-9
        if any(float(s@q) > .97 for q in seen): continue
        seen.append(s); lib.append(y); tag.append(os.path.basename(f)[:8]+"LR"[c])
h = np.load(sys.argv[2]).astype("f8"); h = h.reshape(len(h), -1)[:, 0]; r = 1829.725; q = len(h)/20.3 if len(h) > 5e5 else 48000.; lib.append(np.interp(np.arange(0, len(h)-1, 48000/r), np.arange(len(h)), h)); tag.append("HULL")
start = np.cumsum([0]+[len(l)+N for l in lib]); Y = np.concatenate([np.r_[l/l.std(), np.zeros(N)] for l in lib]); M = len(Y); F = min(2**20*k for k in (1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 27, 32, 36, 48, 64) if 2**20*k >= M+N); print("library: noises", len(lib)-1, "+ HULL,", M, "values", tag, flush=True)
Yt = torch.tensor(Y, device=dev, dtype=torch.float32); YF = torch.fft.rfft(Yt, F); cs = torch.cumsum(torch.tensor(np.r_[0, Y*Y], device=dev), 0); cm = torch.cumsum(torch.tensor(np.r_[0, Y], device=dev), 0); E = (cs[N:]-cs[:-N]-(cm[N:]-cm[:-N])**2/N).clamp(min=N*.02).sqrt().float()
A = []; who = []; LEN = int(N*32.5)
for l in open(LIST):
    p = l.rstrip("\n").split("\t")[4]
    if "stabilitory-newing" not in p: continue
    nm = p.split("/")[-1]; x, sr = sound(nm)
    if sr != 44100: x = dec(ROOT+"/"+p)
    x = np.asarray(x); e = np.add.reduceat((x**2), np.arange(0, len(x), 4410), axis=0)[:-1]; ch = int(e[:, 1].sum() > e[:, 0].sum()); z = e[:, ch]; ok = np.flatnonzero(z[:-7] > np.percentile(z, 60)); pick = np.sort(rng.choice(ok, min(5, len(ok)), replace=False)); used = len(pick) == 5
    if not used: print('left out, too few loud places:', len(x), 'samples', flush=True); continue
    for k in pick: a = k*4410; A.append(np.pad(x[a:a+LEN, ch], (0, max(0, LEN-len(x[a:a+LEN]))))); who.append((nm.split(".")[0][:14], "LR"[ch], round(a/44100, 2)))
n0 = len(A)
for i in range(24):
    j = int(rng.integers(len(lib))); k = float(np.exp(rng.uniform(0, np.log(24)))); o = int(rng.integers(0, max(1, len(lib[j])-1000))); L_ = lib[j]; o = next((q for q in rng.integers(0, max(1, len(L_)-1000), 500) if L_[q:q+1000].std() > .3*L_.std()), o); s = L_[o:o+1000]; y = at(s/np.abs(s).max()*.4, np.arange(0, 1000, 1/k)); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "2", "-i", "-", "-c:a", "aac", "-b:a", "96k", W+"/own.m4a"], input=np.c_[y, y].astype("<f4").tobytes()); y = dec(W+"/own.m4a")[:, 0]; A.append(np.pad(y[:LEN], (0, max(0, LEN-len(y))))); who.append(("ours", tag[j], round(k, 3)))
A = np.stack(A); A = np.concatenate([A, A[:, ::-1]]); X = torch.tensor(A.copy(), device=dev, dtype=torch.float32); B = len(X); best = torch.zeros(B, device=dev); where = torch.zeros((B, 2), device=dev, dtype=torch.float64); print("pieces", n0, "+ 24 ours; and backwards", flush=True)
Ks = np.exp(np.arange(0, np.log(32), .0032))
for c, k in enumerate(Ks):
    # a gentle low-pass at half the value rate, then the values; backwards pieces are read from their end so that both use the same stretch
    t = torch.arange(N, device=dev)*float(k)
    P = []
    for hlf in (0, 1):
        Z = X if hlf == 0 else X.flip(1); Z = Z[:B//2] if hlf == 0 else X[:B//2]
        i = t.long(); f = (t-i).float(); v = Z[:, i]*(1-f)+Z[:, i+1]*f
        P.append(v if hlf == 0 else v.flip(1))
    P = torch.cat(P); P = P-P.mean(1, keepdim=True); P = P/P.norm(dim=1, keepdim=True).clamp(min=1e-6)
    for b in range(0, B, 16):
        r = torch.fft.irfft(YF*torch.fft.rfft(P[b:b+16], F).conj(), F)[:, :M-N+1]/E; m, a = r.abs().max(1); u = m > best[b:b+16]; best[b:b+16] = torch.where(u, m, best[b:b+16]); where[b:b+16][u] = torch.stack([torch.full_like(a, 1).double()*float(k), a.double()], 1)[u]
    if c % 50 == 0: import time; print(time.strftime('%H:%M:%S'), "speed", c, len(Ks), "%.3f" % k, flush=True)
best = best.cpu().numpy(); where = where.cpu().numpy(); H = B//2; d = lambda i: (who[i % H], round(float(best[i]), 3), round(float(where[i, 0]), 3), tag[int(np.searchsorted(start, where[i, 1], "right"))-1])
f, g = best[:n0], best[H:H+n0]; print("forwards: middle %.3f highest %.3f | backwards: middle %.3f highest %.3f" % (np.median(f), f.max(), np.median(g), g.max())); print("best forwards:"); [print("  ", d(i)) for i in np.argsort(-f)[:15]]; print("best backwards:"); [print("  ", d(H+i)) for i in np.argsort(-g)[:5]]; print("ours:"); [print("  ", d(i)) for i in range(n0, H)]
