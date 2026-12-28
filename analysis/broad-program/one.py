"""one.py BROAD.npy FILE [STEP] [back] : one file against the whole of BROAD: a piece of 256 values every STEP seconds on every byte of the file; prints the pieces over 0.75 and the lines they form. back: the file reversed (control)."""
import sys, numpy as np, torch
sys.path.insert(0, __file__.rsplit("/", 2)[0]+"/hull-broad-bytes"); from solver import kern, cuts, dev
x = np.load(sys.argv[1], mmap_mode="r"); R = 4419.19; n = 256; st = float(sys.argv[3]) if len(sys.argv) > 3 else .25; T = np.arange(.02, 3198.3, st); b = np.fromfile(sys.argv[2], "u1")
if "back" in sys.argv: b = b[::-1].copy()
P = cuts(x, np.r_[T, T+.5/R], R, n, 1).clamp(0, 255); sd = P.std(1); P = P-P.mean(1, keepdim=True); P = P/P.norm(dim=1, keepdim=True).clamp(min=1); m = len(T); N = 1 << 19; h = kern(torch.arange(-40, 41, device=dev, dtype=torch.float32), .955, 60); FH = torch.fft.rfft(h, N); B = np.zeros(m); A = np.zeros(m, int); S2 = N-n-100
W = []
for a in range(0, len(b), S2):
    c = torch.from_numpy(b[a:a+N-100].astype("f4")).to(dev); L = len(c)
    if L < 2*n: continue
    w = torch.fft.irfft(torch.fft.rfft(c, N)*FH, N).roll(-40)[:L].clamp(0, 255); z = w.double(); S = torch.cat([z.new_zeros(1), z.cumsum(0)]); Q = torch.cat([z.new_zeros(1), (z*z).cumsum(0)]); v = (Q[n:]-Q[:-n]-(S[n:]-S[:-n])**2/n).clamp(min=n*9.).sqrt().float(); F = torch.fft.rfft(w-w.mean(), N)
    for i in range(0, 2*m, 32):
        r = torch.fft.irfft(F[None]*torch.fft.rfft(P[i:i+32], N).conj(), N)[:, :L-n+1]/v; q, p = r.max(1); q = q.cpu().numpy(); p = p.cpu().numpy()
        for j in range(len(q)):
            k = (i+j) % m
            if q[j] > B[k]: B[k] = q[j]; A[k] = a+p[j]
sd = sd[:m].cpu().numpy(); print(m, "pieces;", int((sd > 20).sum()), "with a spread over 20; over 0.75 among them", int(((B > .75) & (sd > 20)).sum()), "; over 0.9", int(((B > .9) & (sd > 20)).sum())); D = A-T*R; last = None
for i in range(m):
    if B[i] > .8 and sd[i] > 20: print("%8.2f s %.3f byte %9d offset %11.0f spread %3.0f" % (T[i], B[i], A[i], D[i], sd[i]))
