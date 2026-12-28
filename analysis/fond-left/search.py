"""Is another soundtrack, at some other speed, inside FOND's left channel?  PY -B search.py LOOP.f32 LO HI TARGET ...     (torch, a GPU)
TARGET is NAME=FILE[@start,seconds]. LO to HI: how many times slower the target is made (under 1: faster). One-bit comparison: NP pieces of D seconds (environment, 16 and 4) of the averaged loop, band 20 to 400 Hz,
against the whole target, both sides, forwards and (as the yardstick) time-reversed. Also upside down (sign of the score). Score 1 = same crossings, 0 = unrelated."""
import sys, subprocess, numpy as np, torch
G = torch.device("cuda"); torch.cuda.set_per_process_memory_fraction(.09); torch.backends.cuda.cufft_plan_cache[0].max_size = 4
SR = 44100; FS = 1024; F0, F1 = 20, 400; D = float(__import__("os").environ.get("D", 4)); NP = int(__import__("os").environ.get("NP", 16))
def band(X, dur, n, q=1.):
    """spectrum X of a sound lasting dur s -> n points of it lasting dur*q, band F0..F1, one bit"""
    f = torch.arange(n // 2 + 1, device=G) / (dur * q); Y = torch.zeros((X.shape[0], n // 2 + 1), dtype=torch.complex64, device=G); k = min(Y.shape[1], X.shape[1]); g = ((f >= F0) & (f <= F1)); Y[:, :k] = X[:, :k] * g[:k]; y = torch.fft.irfft(Y, n=n, dim=1); return torch.sign(y) * (y.abs() > 1e-3 * y.std(1, keepdim=True))
def spec(x): return torch.fft.rfft(torch.tensor(x, device=G), dim=1)
def good(n):
    n = int(n)
    while True:
        m = n
        for p in (2, 3, 5, 7):
            while m % p == 0: m //= p
        if m == 1 and n % 2 == 0: return n
        n += 1
def load(s):
    f, _, a = s.partition("@"); o = ["-ss", a.split(",")[0], "-t", a.split(",")[1]] if a else []
    if f.endswith(".f32"): x = np.fromfile(f, "f4")[None]; return x[:, int(float(a.split(",")[0]) * SR):][:, :int(float(a.split(",")[1]) * SR)] if a else x
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *o, "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "f4").reshape(-1, 2).T.copy()
    if np.abs(x[0] - x[1]).max() < 1e-3: x = x[:1]
    return x[x.std(1) > 1e-9]
if __name__ == "__main__":
    m = np.fromfile(sys.argv[1], "f4"); dur = len(m) / SR; n = int(dur * FS); y = band(spec((m - m.mean())[None]), dur, n)[0]; L = int(D * FS); st = (np.linspace(0, dur - D - .1, NP) * FS).astype(int); P = torch.stack([y[a:a + L] for a in st]); P = P / P.norm(dim=1, keepdim=True)
    lo, hi = float(sys.argv[2]), float(sys.argv[3]); qs = np.exp(np.arange(np.log(lo), np.log(hi), .7 / (F1 * D)))
    for t in sys.argv[4:]:
        nm, s = t.split("=", 1); x = load(s)
        if not len(x): print(nm, "silent"); continue
        x = x - x.mean(1, keepdims=True); T = x.shape[1] / SR; X = spec(x); best = [np.zeros((NP, 4)), np.zeros((NP, 4))]
        for q in qs:
            n0 = int(T * q * FS)
            if n0 < L + 10: continue
            z = band(X, T, n0 & ~1, q); N = good(z.shape[1] + L)
            c = torch.cat([torch.zeros((len(z), 1), device=G), (z ** 2).double().cumsum(1).float()], 1); v = (c[:, L:] - c[:, :-L]).clamp(min=L * .2).sqrt()
            for back in (0, 1):
                w = z.flip(1) if back else z; Z = torch.fft.rfft(w, n=N, dim=1); del w; vv = v.flip(1) if back else v
                bs = max(1, min(NP, int(2e7 // (N * len(z)))))
                for a in range(0, NP, bs):
                    r = torch.fft.irfft(Z[:, None] * torch.fft.rfft(P[a:a + bs], n=N, dim=1).conj()[None], n=N, dim=2)[:, :, :vv.shape[1]] / vv[:, None]; r = r.permute(1, 0, 2).reshape(r.shape[1], -1); _, j = r.abs().max(1); b = r.gather(1, j[:, None])[:, 0].cpu().numpy(); j = j.cpu().numpy(); B = best[back][a:a + bs]; k = np.abs(b) > np.abs(B[:, 0]); B[k] = np.stack([b, np.full(len(b), q), (j % vv.shape[1]) / FS / q, j // vv.shape[1]], 1)[k]
        f, b = best; o = np.argsort(-np.abs(f[:, 0])); print(f"{nm} ({T:.1f} s, {len(x)} side(s)), {lo:g} to {hi:g} times slower: highest {np.abs(f[:,0]).max():.3f}, middle {np.median(np.abs(f[:,0])):.3f}; reversed {np.abs(b[:,0]).max():.3f}, {np.median(np.abs(b[:,0])):.3f}", flush=True)
        for i in o[:4]: print("    loop %7.2f s: %+.3f at %.4f times slower, target %.3f s, side %d" % (st[i] / FS, *f[i]), flush=True)
