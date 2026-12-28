"""cross.py : (1) samples of RATE found in BELT, step for step, 200 values, 0.9; backwards as control. (2) The places in BELT that hold the sound of BROTHER 32 (analysis/sn-samples): a clock there? (3) RATE against BROTHER 16: the exact ratio of speeds, by the waves."""
import pickle
from records import *
L = 200; B = pickle.load(open(f"{W}/BE/values.pkl", "rb")); R = pickle.load(open(f"{W}/RATE/values.pkl", "rb")); lens = [len(v[5]) for v in B]; start = np.cumsum([0]+[l+L for l in lens]); Y = np.concatenate([np.r_[v[5]/(v[5].std()+1e-9), np.zeros(L)] for v in B]); M = next_fast_len(len(Y)+L); YF = rfft(Y, M); c = np.cumsum(np.r_[0, Y]); q = np.cumsum(np.r_[0, Y*Y]); E = np.sqrt(np.maximum(q[L:]-q[:-L]-(c[L:]-c[:-L])**2/L, .1*L)); bad = np.zeros(len(E), bool)
for i in range(len(B)): bad[max(0, start[i]+lens[i]-L+1):start[i+1]] = True
def best(t): t = t-t.mean(); s = irfft(YF*np.conj(rfft(t, M)), M)[:len(E)]/E/(np.linalg.norm(t)+1e-9); s[bad] = 0; return np.maximum.reduceat(s, start[:-1])
f, b = [], []; T = {}
for v in R[::3]:
    if len(v[5]) < L: continue
    o = (len(v[5])-L)//2; t = v[5][o:o+L]; a, z = best(t), best(t[::-1]); f.append(a.max()); b.append(z.max())
    for i in np.flatnonzero((a >= .9) & (z < .7)): T.setdefault(B[i][0], set()).add((round(v[2], 1), round(B[i][2], 1), round(12*np.log2(v[4]/B[i][4]), 2)))
print(f"RATE in BELT: {len(f)} sounds tried, {sum(np.array(f) >= .9)} at 0.9 or more, backwards {sum(np.array(b) >= .9)} (highest {max(b):.2f});", {k: (len(s), sorted(s)[:4]) for k, s in T.items()})
for k, c_, t in (("BE12", 0, 317.84), ("BE12", 0, 324.37), ("BE12", 1, 308.38), ("BE14", 0, 105.60), ("BE14", 0, 210.39), ("BE14", 0, 94.98), ("BE14", 1, 139.12), ("BE14", 1, 143.25), ("BE15", 1, 306.55), ("BE15", 1, 150.21), ("BE16", 1, 351.66), ("BE20", 0, 335.63)):
    x = np.array(load(k)[int(t*SR):int((t+.26)*SR), c_], float); r, *g, ok = judge2(x); print("  the sound of BROTHER 32 in", k, "LR"[c_], t, f"best rate {r:.0f} swing {g[0]:.3f} ratio {g[1]:.1f} without lines {g[2]:.3f} {g[3]:.1f}", "CLOCK" if ok else "no")
from scipy.signal import resample_poly
b16 = resample_poly(np.asarray(load("BR16"))[:, 0], 1, 6).astype(float); ra = np.asarray(load("RATE"))[:, 0]; F = rfft(ra[:SR*200]); F[int(2200*200):] = 0; ra = resample_poly(irfft(F, SR*200), 1, 6); sr = SR/6; N = next_fast_len(len(b16)+8000); BF = rfft(b16, N); cs = np.sqrt(np.convolve(b16**2, np.ones(1), "same").cumsum()); res = []
for t in np.arange(12, 190, 9.):
    x = ra[int(t*sr):int((t+.8)*sr)]; sc = []
    for q in np.arange(1.124, 1.1401, .0005):
        y = np.interp(np.arange(0, len(x)-1, q), np.arange(len(x)), x); y -= y.mean(); h = irfft(BF*np.conj(rfft(y, N)), N)[:len(b16)-len(y)]; e = np.cumsum(np.r_[0, b16**2]); e = np.sqrt(np.maximum(e[len(y):]-e[:-len(y)], 1e-6))[:len(h)]; sc.append((float((h/e).max()/np.linalg.norm(y)), q))
    res.append(max(sc))
print('all pieces:', [(round(s, 2), round(float(q), 4)) for s, q in res]); res = [r for r in res if r[0] > .6] or res; print("RATE is slower than BROTHER 16 by", np.round(np.median([q for _, q in res]), 4), "in the middle of", len(res), "pieces of 0.8 s;", [(round(s, 2), round(float(q), 4)) for s, q in res])
