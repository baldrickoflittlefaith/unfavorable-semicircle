"""One recording? The steady background of all 100 sounds, in quiet moments: its level and colour, group against group.  python -B one.py SIDES.npz"""
import sys, numpy as np
z = np.load(sys.argv[1]); M = ((z["L"].astype(float) + z["R"])/2)[:, 1024:-1024]; R = 44100; h = 4410; w = np.hanning(h); f = np.fft.rfftfreq(h, 1/R); n = M.shape[1]//2205 - 1
S = np.abs(np.fft.rfft(np.stack([[x[i*2205:i*2205+h] for i in range(n)] for x in M])*w))**2; bands = [(480, 600), (600, 750), (750, 900), (900, 1050)]; B = np.stack([S[..., (f >= a) & (f < b)].sum(-1) for a, b in bands], -1); v = B.sum(-1); q = v < 2*np.quantile(v, .1)
runs = {"574016 run": [36, 45, 51, 52, 95, 26, 71, 48, 6, 1], "18..68": [18, 82, 30, 97, 13, 68], "76..34": [76, 54, 39, 34], "38 60 50": [38, 60, 50], "11 47": [11, 47], "56 64": [56, 64]}; k = sum(runs.values(), []); runs["the other 73"] = [j for j in range(1, 101) if j not in k]
L = np.array([10*np.log10(B[j][q[j]].mean(0)) for j in range(100)]); H = np.array([[10*np.log10(B[j][np.flatnonzero(q[j])[a::2]].mean(0)) for a in (0, 1)] for j in range(100)])
print("quiet moments (0.1 s, half overlapping) per sound: least", q.sum(1).min(), "middle", int(np.median(q.sum(1)))); print("spread of the 100 sounds, dB, at", bands, L.std(0).round(2), "| spread expected from so few moments", (np.array([10*np.log10(B[j][q[j]]).std(0)/np.sqrt(q[j].sum()/1.5) for j in range(100)]).mean(0)).round(2))
for nm, g in runs.items(): i = np.array(g) - 1; print(f"{nm:13s} level, dB from the average of all:", (L[i].mean(0) - L.mean(0)).round(2), "+-", (L[i].std(0, ddof=1)/np.sqrt(len(i))).round(2))
print("furthest single sounds:", [(int(j+1), (L[j] - L.mean(0)).round(1).tolist()) for j in np.argsort(-np.abs(L - L.mean(0)).max(1))[:6]])
