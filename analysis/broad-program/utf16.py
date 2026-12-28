"""utf16.py BROAD.npy OUT.npy : where in BROAD is every second value zero (two-byte letters)? For each window of 64 values the share of the sound's variation that every second value alone explains, best of 20 starts."""
import sys, numpy as np, torch
sys.path.insert(0, __file__.rsplit("/", 2)[0]+"/hull-broad-bytes"); from solver import kern, cuts, dev
x = np.load(sys.argv[1], mmap_mode="r"); R = 4419.19; per = 3; n = 64; pos = torch.arange(0, n, 1/per, device=dev, dtype=torch.float64); k = torch.arange(-20, n+20, 2, device=dev, dtype=torch.float64)
P = [torch.linalg.svd(kern(pos[:, None]-(k+s/10)[None], .955, 60), full_matrices=False) for s in range(20)]; P = [(U[:, S > .05]).float() for U, S, _ in P]
N = int(len(x)/44100*R)-200; out = []; B = 4096; st = 32
for a in range(100, N-n, st*B):
    t = np.arange(a, min(a+st*B, N-n), st)/R; z = cuts(x, t, R, n, per)[0:]; e0 = (z**2).sum(1); v = z.var(1)*z.shape[1]; r = torch.stack([(e0-((z@p)**2).sum(1)) for p in P], 1); b, s = r.min(1); out.append(torch.stack([b/v.clamp(min=1), s.float(), z.mean(1), z.std(1)], 1).cpu().numpy())
o = np.concatenate(out); np.save(sys.argv[2], o); g = (o[:, 3] > 6); print(len(o), "windows,", g.sum(), "with a spread over 6; unexplained share: middle %.3f" % np.median(o[g, 0])); h = g & (o[:, 0] < .02); print("under 0.02:", h.sum(), "; dimensions of the fit", [p.shape[1] for p in P][:3])
w = np.where(h[:-2] & h[1:-1] & h[2:])[0]; prev = -99
for i in w:
    if i > prev+3: print("%.2f s: mean height %.0f, spread %.0f, start %d" % ((100+i*st)/R, o[i, 2], o[i, 3], o[i, 1]))
    prev = i
