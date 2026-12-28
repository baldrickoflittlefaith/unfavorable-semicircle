"""copies.py H.f32 EDGES.npz OUT.npz : each piece's middle 0.9 s against the whole sound, at 11,025 a second (graphics card, under 2 GB). Then the same with every tenth piece backwards (luck)."""
import sys, numpy as np, torch
from scipy.signal import resample_poly
torch.cuda.set_per_process_memory_fraction(.12); dev = "cuda"; E = np.load(sys.argv[2]); x = np.memmap(sys.argv[1], "<f4", "r"); fs = 11025; n0 = int(5495.77*44100)//4*4
q = [resample_poly(np.array(x[max(0, a-4000):min(n0, a+(1 << 22)+4000)]), 1, 4)[(a-max(0, a-4000))//4:][:(min(n0, a+(1 << 22))-a)//4] for a in range(0, n0, 1 << 22)]; y = np.concatenate(q).astype("f4"); np.save(sys.argv[3].replace(".npz", "_11k.npy"), y)
n = len(y); T = int(.9*fs); N = 1 << 23; step = N-T; c2 = np.concatenate([[0], np.cumsum(y.astype(float)**2)])
edges = E["edge"]; K = len(edges); starts = np.array([int((e+.05)*fs) for e in edges]); good = [k for k in range(K) if starts[k]+T < n]
S = []
for a in range(0, n-T, step):
    b = np.zeros(N, "f4"); s = y[a:a+N]; b[:len(s)] = s; m = min(step, n-T-a); e = np.sqrt(c2[a+T:a+T+m]-c2[a:a+m]); S.append((a, m, torch.fft.rfft(torch.tensor(b, device=dev)).cpu(), torch.tensor(e.astype("f4"))))
def search(sel, back):
    rows = []; top = {k: 0. for k in sel}
    for a, m, F, e in S:
        F = F.to(dev); e = e.to(dev)+1e-3
        for k in sel:
            t = y[starts[k]:starts[k]+T]; t = t[::-1].copy() if back else t; b = torch.zeros(N, device=dev); b[:T] = torch.tensor(t, device=dev)/float(np.sqrt((t.astype(float)**2).sum())+1e-9)
            c = torch.fft.irfft(F*torch.fft.rfft(b).conj(), N)[:m]/e
            if back: top[k] = max(top[k], float(c.abs().max())); continue
            i = torch.nonzero(c.abs() > .35)[:, 0]
            if len(i) == 0: continue
            i = i.cpu().numpy(); v = c[torch.tensor(i, device=dev)].cpu().numpy(); o = np.argsort(-abs(v)); used = []
            for j in o:
                if all(abs(i[j]-u) > 60 for u in used): used.append(i[j]); rows.append((k, a+i[j], v[j]))
                if len(used) > 60: break
    return (top if back else np.array(rows))
if __name__ == "__main__":
    lb = search(good[::10], True); v = np.array(list(lb.values())); print("luck, backwards: median %.3f, 99%% %.3f, highest %.3f" % (np.median(v), np.quantile(v, .99), v.max()))
    r = search(good, False); np.savez(sys.argv[3], rows=r, starts=starts, T=T, luck=v); print(len(r), "matches")
