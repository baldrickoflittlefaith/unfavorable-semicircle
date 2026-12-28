"""complete.py BROAD.npy OUT.npy : the parts of BROAD's wave that are cut off are completed; the limit counts only as a bound (idea: mnat, hull_ue4.rs, MIT). Marks: CHECKS.txt, test B."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, numpy as np, torch
dev = "cuda"; torch.set_num_threads(1); FS = 44100; d = 4; N = 1 << 15; hop = N//2; x = np.load(sys.argv[1], mmap_mode="r"); y = (np.asarray(x[:3199*FS:d]).astype("f4")/16384*128+128); L = len(y); f = torch.fft.rfftfreq(N, d/FS, device=dev)
S = torch.where(f < 480, 60.**2*(5512/480), 65.**2*(5512/2130)); S[0] = 1e7; lam = 25/S; lam = torch.where(f > 2130, torch.full_like(f, 1e9), lam); G = 1/(1+lam)
def solve(y, it=1500):
    lo, hi = y < 1.5, y > 253.5; pr = lambda v: torch.fft.irfft(torch.fft.rfft(v-128)*G, N)+128; m = pr(y); u = m.clone(); T = torch.ones(len(y), 1, device=dev)
    for i in range(it):
        r = u-y; r = torch.where((u < 0) & (y < 15), 0*r, torch.where((u > 255) & (y > 240), 0*r, r)) if i > 300 else torch.where(lo, u.clamp(min=0.), torch.where(hi, (u-255).clamp(max=0.), r))
        new = pr(u-r); T2 = (1+(1+4*T*T).sqrt())/2; bad = ((u-new)*(new-m)).sum(1, keepdim=True) > 0; T2 = torch.where(bad, torch.ones_like(T2), T2); u = new+torch.where(bad, 0*T, (T-1)/T2)*(new-m); m, T = new, T2
    return m
if __name__ == "__main__":
    win = torch.hann_window(N, periodic=True, device=dev); up = torch.hann_window(N*d, periodic=True, device=dev); out = np.zeros((L+N)*d, "f4"); Y = np.pad(y, (0, 2*N), mode="edge"); st = list(range(0, L, hop)); mis = []
    for a in range(0, len(st), 24):
        z = torch.tensor(np.stack([Y[s:s+N] for s in st[a:a+24]]), device=dev); m = solve(z); c = m.clamp(0, 255); mis.append(((c-z)**2).mean(1).sqrt().cpu().numpy()); q = torch.fft.irfft(torch.nn.functional.pad(torch.fft.rfft(m-128), (0, N*d//2+1-(N//2+1))), N*d)*d; q = (q*up).cpu().numpy()
        for k, s in enumerate(st[a:a+24]): e = min(len(out), s*d+N*d); out[s*d:e] += q[k][:e-s*d]
    np.save(sys.argv[2], out[:L*d].astype("f2")); mis = np.concatenate(mis); print("windows %d; misfit of wave and completed wave, held at the limits (levels of 255): %s" % (len(mis), np.quantile(mis, [.1, .5, .9]).round(2))); ins = ((y > 1.5) & (y < 253.5)); print("inside the limits: %.3f; spread of the completed wave where cut off: %.1f, inside: %.1f" % (ins.mean(), out[:L*d:d][~ins].std(), out[:L*d:d][ins].std()))
