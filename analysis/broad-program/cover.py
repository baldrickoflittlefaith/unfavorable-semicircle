"""cover.py BROAD.npy OUT.tsv FOLDER [back] : how much of BROAD do the files of a folder explain? Pieces of 1,024 values every 0.25 s on every byte; lines of three or more pieces."""
import sys, os, numpy as np, torch
sys.path.insert(0, __file__.rsplit("/", 2)[0]+"/hull-broad-bytes"); from solver import kern, cuts, dev
x = np.load(sys.argv[1], mmap_mode="r"); R = 4419.19; n = 1024; T = np.arange(.02, 3198.05, .25); F = []; b = []; p = 0
for f in sorted(os.listdir(sys.argv[3])):
    q = os.path.join(sys.argv[3], f)
    if os.path.isfile(q): d = np.fromfile(q, "u1"); d = d[::-1] if "back" in sys.argv else d; F.append((p, f, len(d))); b += [d, np.zeros(2048, "u1")]; p += len(d)+2048
b = np.concatenate(b); st = np.array([a for a, _, _ in F]); m = len(T); P = cuts(x, np.r_[T, T+.5/R], R, n, 1).clamp(0, 255); sd = P[:m].std(1).cpu().numpy(); P = P-P.mean(1, keepdim=True); P = P/P.norm(dim=1, keepdim=True).clamp(min=1); N = 1 << 19; h = kern(torch.arange(-40, 41, device=dev, dtype=torch.float32), .955, 60); FH = torch.fft.rfft(h, N); B = torch.zeros(2*m, device=dev); A = torch.zeros(2*m, device=dev, dtype=torch.long)
for a in range(0, len(b), N-n-100):
    c = torch.from_numpy(b[a:a+N-100].astype("f4")).to(dev); L = len(c)
    if L < 2*n: continue
    w = torch.fft.irfft(torch.fft.rfft(c, N)*FH, N).roll(-40)[:L].clamp(0, 255); z = w.double(); S = torch.cat([z.new_zeros(1), z.cumsum(0)]); Q = torch.cat([z.new_zeros(1), (z*z).cumsum(0)]); v = (Q[n:]-Q[:-n]-(S[n:]-S[:-n])**2/n).clamp(min=n*9.).sqrt().float(); G = torch.fft.rfft(w-w.mean(), N)
    for i in range(0, 2*m, 32):
        r = torch.fft.irfft(G[None]*torch.fft.rfft(P[i:i+32], N).conj(), N)[:, :L-n+1]/v; q, k = r.max(1); g = q > B[i:i+32]; B[i:i+32] = torch.where(g, q, B[i:i+32]); A[i:i+32] = torch.where(g, a+k, A[i:i+32])
B = B.cpu().numpy().reshape(2, m); A = A.cpu().numpy().reshape(2, m); j = B.argmax(0); B = B[j, np.arange(m)]; A = A[j, np.arange(m)]; I = np.searchsorted(st, A, "right")-1; O = A-st[I]-T*R; ok = (B >= .45) & (sd >= 5); run = np.zeros(m, int); L = []
for i in np.where(ok)[0]:
    for l in reversed(L[-40:]):
        if l["f"] == I[i] and T[i]-T[l["i"][-1]] <= 3 and abs(O[i]-l["o"]) <= 3: l["i"].append(i); l["o"] = O[i]; break
    else: L.append({"f": I[i], "i": [i], "o": O[i]})
L = [l for l in L if len(l["i"]) >= 3]; e = sorted(i for l in L for i in l["i"]); d = sd >= 5; tot = {}
for l in L: tot[F[l["f"]][1]] = tot.get(F[l["f"]][1], 0)+len(l["i"])
print("%d files, %d bytes. %d pieces, %d with a spread of 5 or more; over 0.45: %d; on lines: %d = %.1f%% of those" % (len(F), sum(z for _, _, z in F), m, d.sum(), ok.sum(), len(e), 100*len(e)/d.sum())); print("by file (pieces of a quarter second):", sorted(tot.items(), key=lambda t: -t[1])[:30])
with open(sys.argv[2], "w") as o:
    for l in L: i = l["i"]; o.write("%.2f\t%.2f\t%d\t%s\t%d\t%d\t%.2f\n" % (T[i[0]], T[i[-1]]+n/R, len(i), F[l["f"]][1], A[i[0]]-st[l["f"]], A[i[-1]]+n-st[l["f"]], np.median(B[i])))
