"""elsewhere.py LETTERS.npz KEY.npy LIST OUT.tsv : the average of each character (middle 0.9 s) against every soundtrack at normal speed, forwards and backwards. Graphics card, under 2 GB."""
import sys, subprocess, pathlib, numpy as np, torch
from scipy.signal import resample_poly
P = pathlib.Path(__file__).resolve().parents[2]; torch.cuda.set_per_process_memory_fraction(.12); dev = "cuda"; d = np.load(sys.argv[1]); key = np.load(sys.argv[2], allow_pickle=True).item(); pad = int(d["pad"]); T = 9920; N = 1 << 22
X = np.array([resample_poly(a[pad+2205:pad+2205+T*4], 1, 4)[:T] for a in d["avg"]]); X = X/np.sqrt((X**2).sum(1, keepdims=True)); Y = np.concatenate([X, X[:, ::-1]]); F = []
for t in Y: b = torch.zeros(N, device=dev); b[:T] = torch.tensor(t.astype("f4"), device=dev); F.append(torch.fft.rfft(b).conj())
def scan(y, best, base):
    n = len(y); b = np.zeros(N, "f4"); b[:n] = y; c2 = np.concatenate([[0], np.cumsum(y.astype(float)**2)]); m = n-T
    if m <= 0: return
    e = torch.tensor(np.sqrt(c2[T:T+m]-c2[:m]).astype("f4"), device=dev); s = torch.fft.rfft(torch.tensor(b, device=dev)); e = e+max(.003*T**.5*1., 1e-3)
    for k, f in enumerate(F):
        c = (torch.fft.irfft(s*f, N)[:m]/e).abs(); v, i = c.max(0)
        if float(v) > best[k][0]: best[k] = (float(v), (base+int(i))/11025)
out = open(sys.argv[4], "a"); done = {l.split("\t")[0] for l in open(sys.argv[4])}; n34 = len(X)
for l in open(P/sys.argv[3]):
    q = l.rstrip("\n").split("\t"); i, ch, f = q[0], min(int(q[2]), 2), q[-1]
    if i in done: continue
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(P/f), "-map", "0:a:0", "-ac", str(ch), "-ar", "11025", "-f", "f32le", "-"], stdout=subprocess.PIPE); S = [[(0., 0.)]*len(F) for _ in range(ch)]; tail = np.zeros((0, ch), "f4"); base = 0
    while True:
        b = p.stdout.read((N-len(tail))*4*ch); a = np.concatenate([tail, np.frombuffer(b[:len(b)//(4*ch)*4*ch], "<f4").reshape(-1, ch)])
        for c in range(ch):
            if len(a) > T and np.abs(a[:, c]).max() > 1e-3: scan(a[:, c], S[c], base)
        if len(b) == 0 or len(a) < N: break
        base += len(a)-T; tail = a[-T:].copy()
    for c in range(ch):
        fw = [v[0] for v in S[c][:n34]]; bw = max(v[0] for v in S[c][n34:]); g = int(np.argmax(fw)); hit = [key[h] for h in range(n34) if fw[h] > .5 and fw[h] > 1.5*bw]
        out.write("%s\t%d\t%r\t%.3f\t%.2f\t%.3f\t%s\t%s\n" % (i, c, key[g], fw[g], S[c][g][1], bw, "".join(hit).replace(" ", "_"), f.split("/")[-1][:60]))
    out.flush()
