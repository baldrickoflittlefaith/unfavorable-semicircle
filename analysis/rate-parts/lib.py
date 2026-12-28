"""Shared by the scripts of analysis/rate-parts. torch with a graphics card, scipy, ffmpeg."""
import os, subprocess, numpy as np, torch
from pathlib import Path
P = Path(__file__).resolve().parents[2]; D = Path(__file__).resolve().parent; SR = 4000; G = "cuda"; LO, HI = 60., 1500.
RATEF = P / "one-offs/stabilitory-newing/RATE.webm"; B2, B3 = 1.00267, .8102; torch.set_num_threads(1); torch.cuda.set_per_process_memory_fraction(.6)
def dec(f, sr=SR, ch=2, a=None, d=None): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *(["-ss", str(a)] if a is not None else []), *(["-t", str(d)] if d else []), "-i", str(f), "-map", "0:a:0", "-ar", str(sr), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout, "<f4").reshape(-1, ch).T.copy()
def even(x, w=40.):                              # numpy wave at SR -> evened spectrum (local average over w Hz), LO to HI; by blocks of 8 s with soft joins so that loud beats do not set the spectrum
    n = 8 * SR; h = n // 2; win = np.sin(np.pi * (np.arange(n) + .5) / n); y = np.zeros(len(x) + 2 * n); z = np.pad(x, (n, n)); f = np.fft.rfftfreq(n, 1 / SR); k = max(1, int(w * n / SR)); m = (f > LO) & (f < HI)
    for a in range(0, len(z) - n, h):
        s = z[a:a + n] * win
        if np.abs(s).max() < 1e-5: continue
        X = np.fft.rfft(s); p = np.abs(X) ** 2; c = np.r_[0, np.cumsum(p)]; i = np.arange(len(p)); lo = np.maximum(i - k // 2, 0); hi = np.minimum(i + k // 2 + 1, len(p)); a_ = (c[hi] - c[lo]) / (hi - lo); y[a:a + n] += np.fft.irfft(X / np.sqrt(a_ + 1e-4 * a_.max() + 1e-20) * m, n) * win
    return y[n:-n].astype("f4")
def level(y, w=.25): k = int(w * SR); c = np.r_[0, np.cumsum(y.astype("f8") ** 2)]; i = np.arange(len(y)); return np.sqrt((c[np.minimum(i + k, len(y))] - c[np.maximum(i - k, 0)]) / (2 * k)).astype("f4")
def ready(x): y = even(x); l = level(y); return y / np.maximum(l, .05 * np.median(l[l > 0]) if (l > 0).any() else 1)      # loudness evened too
def speeds(T, lo=.25, hi=4.): return np.exp(np.arange(np.log(lo), np.log(hi), .9 / (HI * T)))
def resample(t, s):                              # torch wave t played s times faster (band-limited in the spectrum)
    n = len(t); m = max(16, int(round(n / s))); X = torch.fft.rfft(t); Y = torch.zeros(m // 2 + 1, dtype=X.dtype, device=t.device); k = min(len(X), len(Y)); Y[:k] = X[:k]; return torch.fft.irfft(Y, m)
def many(t, S):                                  # like resample for a list of nearly equal speeds, by interpolation in an 8 times finer copy: list of waves
    n = len(t); X = torch.fft.rfft(t, 2 * n); f = torch.arange(len(X), device=t.device) / (2 * n); X = X * (f < .49 / max(1., float(max(S)))); Y = torch.zeros(8 * n + 1, dtype=X.dtype, device=t.device); Y[:len(X)] = X; u = torch.fft.irfft(Y, 16 * n) * 8; o = []
    for s in S: q = torch.arange(max(16, int(round(n / s))), device=t.device) * (8 * float(s)); k = q.long().clamp(max=16 * n - 2); w = q - k; o.append(u[k] * (1 - w) + u[k + 1] * w)
    return o
def search(y, refs, S, every, back=False, batch=48):
    """y: ready wave (numpy); refs: list of waves at SR; S: speeds. For each ref: rows (start s, speed, likeness), the best in every `every` s; likeness = correlation where at least half of the piece's length has sound"""
    N = 1 << int(np.ceil(np.log2(len(y) + 4 * max(map(len, refs)) + 16))); Yt = torch.tensor(y, device=G); F = torch.fft.rfft(Yt, N); E = torch.nn.functional.pad((Yt.double() ** 2).cumsum(0), (1, 0)); bl = int(every * SR); nb = len(y) // bl + 1; out = []
    for r in refs:
        r = torch.tensor(np.ascontiguousarray(r[::-1] if back else r), device=G); bv = torch.zeros(nb, device=G); bs = torch.zeros(nb, dtype=torch.long, device=G); bp = torch.zeros(nb, dtype=torch.long, device=G)
        for g in range(0, len(S), batch):
            T = many(r, S[g:g + batch]); Z = torch.zeros((len(T), N), device=G)
            for i, t in enumerate(T): Z[i, :len(t)] = t / t.norm()
            C = torch.fft.irfft(torch.fft.rfft(Z).conj() * F, N)[:, :len(y)]; del Z
            Ls = torch.tensor([len(t) for t in T], device=G)[:, None]; n = len(y); ix = torch.arange(n, device=G)[None]; e = (E[(ix + Ls).clamp(max=n)] - E[None, :n]).float(); C = C.abs() / torch.maximum(e, .5 * Ls).sqrt(); C = torch.where(ix + Ls <= n, C, torch.zeros_like(C)); C = torch.nn.functional.pad(C, (0, nb * bl - n)).view(len(T), nb, bl); v, p = C.max(2); v, k = v.max(0); p = p.gather(0, k[None])[0]; u = v > bv; bv = torch.where(u, v, bv); bs = torch.where(u, g + k, bs); bp = torch.where(u, p + torch.arange(nb, device=G) * bl, bp); del C, e
        out.append(np.c_[(bp / SR).cpu().numpy(), np.asarray(S)[bs.cpu().numpy()], bv.cpu().numpy()])
    return out
QS = np.array([2 ** ((q / 4 + d) / 12) for q in range(-96, 97) for d in (-.012, 0., .012)])
def matrix(Y, ref, S, floor, back=False, batch=24, bin_=.05):
    """like search, but every speed keeps its own best value in every bin_ s. Y = prepared (see spec). -> rows (start s, speed index, likeness) above floor, and the highest value"""
    F, E, n, N = Y; r = torch.tensor(np.ascontiguousarray(ref[::-1] if back else ref), device=G); bl = int(bin_ * SR); nb = n // bl + 1; out = []; top = 0.
    for g in range(0, len(S), batch):
        T = [resample(r, s) for s in S[g:g + batch]]; Z = torch.zeros((len(T), N), device=G)
        for i, t in enumerate(T): Z[i, :len(t)] = t / t.norm()
        C = torch.fft.irfft(torch.fft.rfft(Z).conj() * F, N)[:, :n]; del Z
        for i, t in enumerate(T):
            L = len(t); e = (E[L:] - E[:-L]).float(); c = C[i, :len(e)].abs() / e.clamp(min=.5 * L).sqrt(); c = torch.nn.functional.pad(c, (0, nb * bl - len(c))).view(nb, bl); v, p = c.max(1); k = torch.nonzero(v > floor)[:, 0]; top = max(top, float(v.max()))
            if len(k): out.append(torch.stack([(p[k] + k * bl) / SR, torch.full_like(v[k], g + i), v[k]], 1).cpu().numpy())
        del C
    return (np.concatenate(out) if out else np.zeros((0, 3), "f4")), top
def spec(y, longest):
    N = 1 << int(np.ceil(np.log2(len(y) + longest + 16))); Y = torch.tensor(y, device=G); return torch.fft.rfft(Y, N), torch.nn.functional.pad((Y.double() ** 2).cumsum(0), (1, 0)), len(y), N
def peaks(rows, S, dt=.12):                      # strongest first; others of nearly the same start and speed dropped
    rows = rows[np.argsort(-rows[:, 2])]; keep = []; st = 12 * np.log2(np.asarray(S)[rows[:, 1].astype(int)])
    for i in range(len(rows)):
        if all(abs(rows[i, 0] - rows[j, 0]) > dt or abs(st[i] - st[j]) > .4 for j in keep): keep.append(i)
    return [(float(rows[i, 0]), float(st[i]), float(rows[i, 2])) for i in keep]
