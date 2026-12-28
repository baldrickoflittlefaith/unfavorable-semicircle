"""Detector B: does the sound change at a steady beat?  TORCHPYTHON -B beat.py LIST OUT.tsv [ID ...]
Loudness of 32 bands (100 to 3,600 Hz) every 10 ms, in decibels, floor 50 dB under the top. Change at t = distance between the average of the w before and the w after. Per stretch of 60 s (half overlapping) the strength of every rate from 0.1 to 20 a second (steps of 1/120 Hz, with its second and third multiple), against the middle of its neighbourhood."""
import sys, os, numpy as np, torch, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from recur import load, channels, R, dev
def bands(x):
    M = 256; H = R//100; w = torch.hann_window(M, device=dev); fr = np.fft.rfftfreq(M, 1/R); ed = np.geomspace(100, 3600, 33); B = np.array([((fr >= a) & (fr < max(b, a+32))).astype("f4") for a, b in zip(ed[:-1], ed[1:])]); B /= np.maximum(B.sum(1, keepdims=True), 1); B = torch.tensor(B, device=dev); o = []
    for i in range(0, len(x)-M, H*20000):
        y = torch.tensor(x[i:i+H*19999+M].astype("f4"), device=dev); o.append(((torch.fft.rfft(y.unfold(0, M, H)*w).abs()**2)@B.T).cpu())
    s = torch.cat(o).numpy(); return 10*np.log10(np.maximum(s, s.max()*1e-5))
def change(S, w):
    c = np.concatenate([np.zeros((1, S.shape[1])), np.cumsum(S.astype(float), 0)]); a = (c[w:-w]-c[:-2*w])/w; b = (c[2*w:]-c[w:-w])/w; return np.pad(np.sqrt(((a-b)**2).mean(1)), (w, w), mode="edge")
def beat(f, dur=60):
    """changed after the first run (see CHECKS.txt): every rate is measured against the middle of its neighbourhood, and must itself stand out"""
    n = int(dur*100); st = max(1, n//2); Z = 12000; K = np.arange(12, 2401); P = []; J = np.stack([np.clip((np.arange(2, 7201)*q).round().astype(int), 1, 6000) for q in np.linspace(.8, 1.25, 41)])
    for i in range(0, max(1, len(f)-n+1), st):
        y = f[i:i+n]; F = np.abs(np.fft.rfft((y-y.mean())*np.hanning(len(y)), Z)); m = np.median(F[J], 0); G = F[np.minimum(np.arange(2, 7201), 6000)]/(m+1e-9); g = lambda k: np.minimum(G[k-2], 12); P.append(np.where(g(K) > 3, g(K)+np.where(2*K <= 5000, g(2*K), 0)+np.where(3*K <= 5000, g(3*K), 0), 0))
    P = np.array(P); b = K[P.argmax(1)]; v = P.max(1); c = np.bincount(b, minlength=2403); c = np.convolve(c, [.5, 1, .5], "same"); best = c.argmax(); near = (np.abs(b-best) <= max(1, .002*best)) & (v > 0); return best/120, near.mean(), np.median(v[near]) if near.any() else 0, len(P)
if __name__ == "__main__":
    ids = set(sys.argv[3:]); done = {l.split("\t")[0] for l in open(sys.argv[2])} if os.path.exists(sys.argv[2]) else set()
    for l in open(sys.argv[1]):
        q = l.rstrip("\n").split("\t")
        if q[0] in done or (ids and q[0] not in ids): continue
        x = load(q[-1], min(2, int(q[2]))); rows = []
        for nm, c in channels(x) if len(x) > 3*R else []:
            if np.abs(x[:, c]).max() < 1e-3: continue
            S = bands(x[:, c])
            for w in (3, 10, 40):
                if len(S) > 4*w+300: r, sh, v, m = beat(change(S, w), min(60, len(S)/100)); rows.append((nm, w/100, r, 1/r, sh, v, m))
        with open(sys.argv[2], "a") as o:
            for r in rows or [("-", 0, 0, 0, 0, 0, 0)]: o.write("%s\t%s\t%s\t%g\t%.4f\t%.4f\t%.2f\t%.1f\t%d\t%s\n" % ((q[0], q[1])+r+(q[-1].split("/")[-1][:50],)))
