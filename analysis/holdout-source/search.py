"""search.py ASM.npz LIST OUT.tsv [RATE] : the decoded sound of HOLDOUT, all noises at their places (gaps without weight), against every soundtrack. Graphics card, about 2 GB.
RATE: numbers a second at which the soundtrack is read (44100). Columns: soundtrack, channel, likeness, second, backwards, noises shuffled."""
import sys, subprocess, pathlib, numpy as np, torch
P = pathlib.Path(__file__).resolve().parents[2]; torch.cuda.set_per_process_memory_fraction(.2); dev = "cuda"; d = np.load(sys.argv[1]); RATE = int(sys.argv[4]) if len(sys.argv) > 4 else 44100; N = 1 << 21
def band(x, a=.004, b=.25): F = np.fft.rfft(x); q = np.arange(len(F))/len(x); return np.fft.irfft(F*(q > a)*(q < b), len(x))
h = d["h1"]; ok = np.isfinite(h); e = np.flatnonzero(np.diff(np.r_[0, ok.astype(int), 0])); runs = [(a, b) for a, b in zip(e[::2], e[1::2]) if b-a > 500 and np.nanstd(h[a:b]) > 3]
seg = [(a+i, a+min(i+1250, b-a)) for a, b in runs for i in range(0, b-a-400, 1250)]; S = [band(np.clip(h[a:b]-np.median(h[a:b]), -60, 60)) for a, b in seg]; S = [s/np.linalg.norm(s) for s in S]; g = np.random.default_rng(1); L = max(b for a, b in seg)+10
def tem(parts): t = np.zeros(L); [t.__setitem__(slice(a, a+len(s)), s) for (a, b), s in zip(seg, parts)]; return t
T = [tem(S), tem(S)[::-1]]+[tem([S[i] for i in g.permutation(len(S))]) for _ in range(3)]; W = [(t != 0)*1. for t in T]
def ft(t): b = torch.zeros(N, device=dev); b[:L] = torch.tensor(t.astype("f4").copy(), device=dev); return torch.fft.rfft(b).conj()
F = [ft(t) for t in T]; G = [ft(w) for w in W]; nt = [float((t**2).sum())**.5 for t in T]
def scan(y, best, base):
    y = band(y); n = len(y); m = n-L
    if m <= 0: y = np.r_[y, np.zeros(L+1-n)]; m = 1 if n < L else m; n = len(y)
    z = torch.zeros(N, device=dev); z[:n] = torch.tensor(y.astype("f4"), device=dev); s = torch.fft.rfft(z); s2 = torch.fft.rfft(z*z)
    for k in range(len(T)): c = torch.fft.irfft(s*F[k], N)[:m]; en = torch.fft.irfft(s2*G[k], N)[:m].clamp(min=0); c = (c/torch.sqrt(en+1e-5*L*1e-3+en.max()*1e-4)/nt[k]).abs(); i = int(c.argmax()); v = float(c[i]); best[k] = max(best[k], (v, (base+i)/RATE))
if __name__ == "__main__":
    out = open(sys.argv[3], "a"); done = {l.split("\t")[-1].strip() for l in open(sys.argv[3])}; print(len(seg), "noises in the template")
    for l in open(P/sys.argv[2]):
        q = l.rstrip("\n").split("\t"); ch, f = min(int(q[2]), 2), q[-1]
        if f in done: continue
        p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(P/f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(RATE), "-f", "f32le", "-"], stdout=subprocess.PIPE); B = [[(0., 0.)]*len(T) for _ in range(ch)]; tail = np.zeros((0, ch), "f4"); base = 0
        while True:
            b = p.stdout.read((N-len(tail))*4*ch); a = np.concatenate([tail, np.frombuffer(b[:len(b)//(4*ch)*4*ch], "<f4").reshape(-1, ch)])
            if base == 0: a = np.concatenate([np.zeros((L//2, ch), "f4"), a])[:N] if len(a) < N-L//2 else a
            for c in range(ch):
                if len(a) > 2000 and np.abs(a[:, c]).max() > 1e-4: scan(a[:, c], B[c], base)
            if len(b) == 0 or len(a) < N: break
            base += len(a)-L; tail = a[-L:].copy()
        for c in range(ch): out.write("%s\t%d\t%.3f\t%.3f\t%.3f\t%.3f\t%s\n" % (q[0], c, *B[c][0], B[c][1][0], max(v[0] for v in B[c][2:]), f))
        out.flush()
