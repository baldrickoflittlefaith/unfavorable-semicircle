"""Question 2, step 2: the sides of DIAGONAL's values, laid on every soundtrack at several rates.   PY -B diag_search.py WORK planted|all|long > diag_search-*.txt     (torch with a graphics card; at most 3 GB on it)"""
import subprocess, sys, csv, time, numpy as np, torch
from pathlib import Path
from scipy.signal import resample_poly
P = Path(__file__).resolve().parents[2]; W = Path(sys.argv[1]); S = 48000; R = 802.1085; G = "cuda"; torch.set_num_threads(1); N = 1 << 21; Q = 32768; RATES = (8000., 11025., 22050., 44100., 48000., 1829.76, 4419.2)[:5 if sys.argv[2] == 'long' else 7]; HOP = N - int(Q / min(RATES) * S) - 1000
def dec(f, sr, ch, *a): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *a, "-i", str(f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout, "<f4").reshape(-1, ch).T
def sides(x, sr, ph=None):          # sides at the ticks; the phase is a quarter tick from the densest crossings, on the side where fewest lie
    T = sr / R; q = x > 0; c = np.flatnonzero(q[1:] != q[:-1]); h = np.histogram((c / T) % 1, 50, (0, 1))[0]; k = np.convolve(np.r_[h, h, h], np.ones(9), "same")[50:100].argmin(); ph = (k + .5) / 50 if ph is None else ph; n = int(len(x) / T) - 1; return q[((np.arange(n) + ph) * T).astype(int)], ph
def pieces(b, k=4): return [int(a) for a in np.linspace(0, len(b) - Q, k)]     # k pieces, evenly spread
def white(F, r):                     # spectrum evened over r / 200 Hz
    k = max(3, int(r / 200 / S * N)); p = torch.nn.functional.pad((F.abs().double() ** 2).cumsum(-1), (1, 0)); n = F.shape[-1]; i = torch.arange(n, device=G); a, b = (i - k // 2).clamp(min=0), (i + k // 2 + 1).clamp(max=n); m = ((p[..., b] - p[..., a]) / (b - a)).float(); return F / torch.sqrt(m + 1e-7 * m.amax(-1, keepdim=True) + 1e-12)
def templates(b, starts):           # for each rate: spectra of every piece, forward, backward, mixed
    g = np.random.default_rng(3); T = {}
    for r in RATES:
        L = int(Q / r * S); f = torch.fft.rfftfreq(N, 1 / S, device=G); band = ((f > r / 200) & (f < min(.48 * r, 20000))).float(); Z = []
        for a in starts:
            p = b[a:a + Q].astype("f4") * 2 - 1; m = np.concatenate([p[i * 400:(i + 1) * 400] for i in g.permutation(Q // 400 + 1)])[:Q]
            for z in (p, p[::-1], m): i = np.minimum((np.arange(L) * r / S).round().astype(int), Q - 1); z = z[i]; Z.append(np.pad(z - z.mean(), (0, N - L)))
        F = white(torch.fft.rfft(torch.tensor(np.array(Z), device=G)), r) * band; z = torch.fft.irfft(F, N)[:, :L]; q = 2 * z.std(dim=1, keepdim=True); F = torch.fft.rfft(torch.clamp(z, -q, q), N) * band; e = torch.fft.irfft(F, N)[:, :L].norm(dim=1); T[r] = (L, band, F.conj() / e[:, None])
    return T
def lay(x, T):                      # highest likeness of every template in one block -> {rate: (values, places)}
    X = torch.fft.rfft(torch.tensor(x, device=G), N); o = {}
    for r, (L, band, F) in T.items():
        Xr = white(X, r) * band; y = torch.fft.irfft(Xr, N); q = float(2 * y[y.abs() > 1e-6].std()) if (y.abs() > 1e-6).any() else 1.; y = torch.clamp(y, -q, q); Xr = torch.fft.rfft(y); c = torch.nn.functional.pad((y.double() ** 2).cumsum(0), (1, 0)); e = (c[L:] - c[:-L]).float()[:N - L]; C = torch.fft.irfft(Xr * F, N)[:, :N - L] / torch.sqrt(e + .3 * L * (y ** 2).mean()); v, i = C.abs().max(1); o[r] = (v.cpu().numpy(), i.cpu().numpy())
    return o
def stream(f, ch, most=1e9):                  # blocks of one soundtrack, not all in memory
    p = subprocess.Popen(["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:a:0", "-t", str(min(most, 1e6)), "-ac", str(ch), "-ar", str(S), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL); buf = np.zeros((0, ch), "f4"); at = 0
    while True:
        need = (N - len(buf)) * 4 * ch; d = p.stdout.read(need); buf = np.r_[buf, np.frombuffer(d[:len(d) // (4 * ch) * 4 * ch], "<f4").reshape(-1, ch)]
        if len(buf) > 2000: yield at, np.pad(buf, ((0, N - len(buf)), (0, 0)))
        if len(d) < need: break
        buf = buf[HOP:]; at += HOP
def search(f, ch, T, k, most=1e9):
    best = {r: (np.zeros(3 * k), np.zeros(3 * k)) for r in RATES}
    for at, B in stream(f, ch, most):
        chs = [B[:, 0].copy()] + ([B[:, 1].copy()] if ch == 2 and np.abs(B[:, 0] - B[:, 1]).max() > .01 else [])
        for x in chs:
            for r, (v, i) in lay(x, T).items(): m = v > best[r][0]; best[r][0][m] = v[m]; best[r][1][m] = (at + i[m]) / S
    return best
def slow(x):                         # 1 value of x at 44,100 = 1 tick; smooth; overloaded so that 13% is high; Vorbis
    f = 16; n = int(len(x) * 44100 / R) - 200; u = resample_poly(np.pad(x, 60, mode="edge"), f, 1)[60 * f:]; y = np.interp(np.arange(n) * R / 44100 * f, np.arange(len(u)), u); y = np.clip((y - np.quantile(y, .87)) / y.std() * 200, -1, 1).astype("<f4"); (W / "p.f32").write_bytes(y.tobytes()); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", str(W / "p.f32"), "-c:a", "libvorbis", "-q:a", "4", str(W / "p.ogg")], stdin=subprocess.DEVNULL); return dec(W / "p.ogg", 44100, 1)[0]
if __name__ == "__main__":
    SC = P / "one-offs/second-channel"
    if sys.argv[2] == "planted":
        for name, f, s0 in (("SQEN", SC / "SQEN.mp4", 5), ("WINGSET", SC / "WINGSET-AFsdkATR-Jk.webm", 20)):
            x = dec(f, 44100, 1, "-ss", str(s0), "-t", "3.8")[0].astype("f8"); y = slow(x)
            for ph in (0.0, .25, .5): b, _ = sides(y, 44100, ph); st = pieces(b); T = templates(b, st); B = search(f, 1, T, 4); v, i = B[44100.]; print("%s, read at phase %.2f: pieces from %s s; forward %s at %s s (true place about %s); mixed, highest at any rate %.3f" % (name, ph, np.round(np.array(st) / 44100, 2), v[::3].round(3), i[::3].round(2), np.round(s0 + np.array(st) / 44100, 2), max(B[r][0][2::3].max() for r in RATES)), flush=True)
    else:
        b, ph = sides(dec(next(SC.glob("*DIAGONAL*")), 44100, 1, "-t", "212")[0][441:int(210.02 * 44100)], 44100); st = pieces(b); T = templates(b, st); print("phase read %.2f, high %.3f, pieces at" % (ph, b.mean()), st, flush=True); L = sorted((r for r in csv.reader(open(P / "analysis/side-difference/list.tsv"), delimiter="\t") if "DIAGONAL" not in r[4]), key=lambda r: float(r[1])); t0 = time.time()
        done = {q.split('\t')[0] for q in open(sys.argv[3])} if len(sys.argv) > 3 else set()          # a table from a broken run
        for r in L:
            if r[4].split('/')[-1] in done: continue
            if (sys.argv[2] == 'long') != (float(r[1]) > 370.6): continue       # up to 370.6 s with 'all', longer ones with 'long'
            B = search(P / r[4], min(int(r[2]), 2), T, 4, 900 if float(r[1]) > 4000 else 1e9)
            for q in RATES: v, i = B[q]; print("%s\t%.1f\t%.2f\t%s\t%s\t%s" % (r[4].split("/")[-1], float(r[1]), q, " ".join("%.3f" % a for a in v), " ".join("%.3f" % a for a in i), int(time.time() - t0)), flush=True)
