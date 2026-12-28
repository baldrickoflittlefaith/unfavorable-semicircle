"""R1 to R3 of CHECKS.txt: events, their beat, parts, repeats.  PYTHON -B o_rhythm.py > o_rhythm.txt      writes o_events.tsv and WORK/o_ev.npz"""
from o_lib import *; rng = np.random.default_rng(2)
Y = np.load(W/"best.npy").astype(float); K = np.load(W/"best_mark.npy"); hop = 441; win = 1764; ED = np.geomspace(90, 3000, 25); f = np.fft.rfftfreq(4096, 1/R); w = np.hanning(win)
def bands(x): 
    F = np.lib.stride_tricks.sliding_window_view(np.pad(x, win//2), win)[::hop]; o = []
    for a in range(0, len(F), 4000): X = np.abs(np.fft.rfft(F[a:a+4000]*w, 4096))**2; o.append(np.stack([X[:, (f >= p) & (f < q)].mean(1) for p, q in zip(ED, ED[1:])], 1))
    return np.concatenate(o)
E_ = bands(Y); T = len(E_); bad = np.array([(K[max(0, i*hop-win//4):i*hop+win//4+1] % 4 == 0).any() for i in range(T)]); flo = np.percentile(E_[~bad], 20, axis=0); D = np.clip(db(E_/flo), 0, 40)      # dB over the noise
D[bad] = np.nan; hs = np.zeros(T, bool); hs[:28] = True; hs[2495:2760] = True; D[hs] = np.nan; good = ~np.isnan(D[:, 0]); D0 = np.where(good[:, None], D, 0); m = D0[good].mean(0); Z = np.where(good[:, None], D-m, 0); np.savez(W/"o_bands.npz", D=D, good=good)
L = 90
def match(t):
    """correlation of the pattern t (L x 24) with every place"""
    t = t-t.mean(); n = T-L+1; num = np.zeros(n)
    for b in range(24): num += np.correlate(Z[:, b], t[:, b], "valid")
    e = np.convolve((Z**2).sum(1), np.ones(L), "valid"); s = np.convolve(Z.sum(1), np.ones(L), "valid"); c = num/np.sqrt((t**2).sum()*(e-s*s/L/24)+1e-9); c[np.convolve(~good, np.ones(L), "valid") > 10] = np.nan; return c
def peaks(c, gap=90, least=.35):
    o = []; q = np.nan_to_num(c, nan=-1).copy()
    while (i := int(q.argmax())) >= 0 and q[i] > least: o.append(i); q[max(0, i-gap+1):i+gap] = -1
    return np.array(sorted(o))
lo = np.convolve(np.nan_to_num(Z[:, 8:].mean(1)), np.ones(40)/40, "same"); ev = peaks(np.r_[lo/lo.max()][:T-L+1], 110, .3)-10; ev = ev[(ev > 0) & (ev < T-L)]
for k in range(12): t = np.nanmean([np.where(good[i:i+L, None], Z[i:i+L], np.nan) for i in ev], 0); c = match(t); ev = peaks(c)
on = ev*hop/R; print("events", len(ev), "| fit to the average, 10/50/90%:", np.round(np.percentile(c[ev], [10, 50, 90]), 2).tolist()); iv = np.diff(on); mid = (on[1:]+on[:-1])/2; ok = (iv < 2.6); part = mid > 27.6
print("intervals under 2.6 s:", ok.sum(), "of", len(iv), "| 10/50/90%", np.round(np.percentile(iv[ok], [10, 50, 90]), 2).tolist(), "| spread (s) %.3f"%iv[ok].std(), "| part A (files 0-10) median %.2f of %d, part B %.2f of %d"%(np.median(iv[ok & ~part]), (ok & ~part).sum(), np.median(iv[ok & part]), (ok & part).sum()))
q = ok & part; a, b = mid[q], iv[q]; s = np.polyfit(a, b, 1)[0]; z = np.array([np.polyfit(a, rng.permutation(b), 1)[0] for _ in range(20000)]); print(f"R1 slope in part B {s*100:.3f} s for every 100 s; shuffled as steep {(1+(np.abs(z) >= abs(s)).sum())/20001:.5f}")
for u in range(5): k = q & (mid >= 27.6+u*41) & (mid < 27.6+(u+1)*41); print(f"   {27.6+u*41:.0f} to {27.6+(u+1)*41:.0f} s: {k.sum()} intervals, median {np.median(iv[k]):.2f}, spread {iv[k].std():.2f}")
r1 = np.corrcoef(iv[:-1][q[:-1] & q[1:]], iv[1:][q[:-1] & q[1:]])[0, 1]; print(f"   neighbouring intervals agree at {r1:.2f} (a machine with a fixed beat and errors of reading gives -0.5)")
np.savez(W/"o_ev.npz", ev=ev, t=t, fit=c[ev]); open(H/"o_events.tsv", "w").write("begins_s\tfile\tfit_to_average\n"+"".join(f"{a:.2f}\t{int(a*R//STEP)}\t{b:.2f}\n" for a, b in zip(on, c[ev])))
# R2: six measures for every file
C = pieces(); B = bp(C, 250, 3000); fl = [i for i in range(101) if SEQ[i] >= 0]; M = []
for i in fl:
    d = D[int((i*STEP+EDGE)/hop):int((i*STEP+LEN-EDGE)/hop)]; d = d[~np.isnan(d[:, 0])]; e = d[:, 8:].mean(1); loud = e > np.percentile(e, 70); x = B[SEQ[i]]; near = np.abs(mid-(i*STEP/R+1.13)) < 4.6; q_ = ok & near; pc = np.abs(np.fft.rfft(C[SEQ[i]][2000:-2000], 1 << 17))**2; ff = np.fft.rfftfreq(1 << 17, 1/R); en = db(E_[int((i*STEP+EDGE)/hop):int((i*STEP+LEN-EDGE)/hop)])
    k = (ff > 300) & (ff < 600); M.append([np.percentile(e, 90), np.median(iv[q_]) if q_.any() else np.nan, 12*np.log2((ff[k]*pc[k]).sum()/pc[k].sum()/440), d[loud][:, 16:].mean()-d[loud][:, 8:16].mean(), db(pc[(ff > 30) & (ff < 200)].mean()), np.percentile(en[:, 10:18].mean(1), 15)])
M = np.array(M); M = np.where(np.isnan(M), np.nanmedian(M, 0), M); M = (M-M.mean(0))/M.std(0); nm = ["loudness of events", "interval", "tone height", "spectral balance", "rumble", "noise floor"]; f_ = np.array(fl); PB = f_ >= 12; X_ = M[PB]
def step(x):
    n = len(x); k = np.arange(8, n-7); c = np.r_[np.zeros((1, 6)), np.cumsum(x, 0)]; d = np.abs(c[k]/k[:, None]-(c[n]-c[k])/(n-k)[:, None])/np.sqrt(1/k+1/(n-k))[:, None]; i = np.unravel_index(d.argmax(), d.shape); return d.max(), k[i[0]], i[1]
v = step(X_); nul = sorted(step(X_[rng.permutation(len(X_))])[0] for _ in range(2000)); print(f"R2 largest step in files 12 to 100: {v[0]:.2f} at file {12+v[1]}, {nm[v[2]]}; wrong orders 95% {nul[1900]:.2f}, 99% {nul[1980]:.2f}, highest {nul[-1]:.2f}")
print("   (the interval is taken over 4.6 s on both sides, so neighbouring files share it and its steps are favoured; without it:", end=" "); X2 = X_.copy(); X2[:, 1] = 0; v = step(X2); nul = sorted(step(X2[rng.permutation(len(X2))])[0] for _ in range(2000)); print(f"{v[0]:.2f} at file {12+v[1]}, {nm[v[2]]}; 99% {nul[1980]:.2f})")
dA = M[~PB].mean(0)-X_.mean(0); runs = [np.abs(X_[i:i+11].mean(0)-np.delete(X_, range(i, i+11), 0).mean(0)).max() for i in range(len(X_)-10)]; print("   files 0 to 10 against 12 to 100, in spreads:", {n: round(float(x), 2) for n, x in zip(nm, dA)}, f"| largest {np.abs(dA).max():.2f}; runs of 11 files within part B: 95% {np.percentile(runs, 95):.2f}, highest {max(runs):.2f}")
# R3: repeated passages, pattern of loudness of events
yb = resample_poly(bp(Y*(K != 4), 250, 3000), 1, 6); r = R/6; n4 = int(4*r); FF = sf.next_fast_len(len(yb)+n4); G = sf.rfft(yb, FF); cs = np.r_[0, np.cumsum(yb**2)]; top = []
for s in range(int(.5*r), len(yb)-n4, n4//2):
    x = yb[s:s+n4]
    if s/r+4 > 25 and s/r < 27.7: continue
    c = sf.irfft(G*np.conj(sf.rfft(x, FF)), FF)[:len(yb)-n4]/np.sqrt((cs[n4:len(yb)]-cs[:len(yb)-n4])*(x@x)+1e-12); c[max(0, s-int(.3*r)):s+int(.3*r)] = 0; i = int(np.abs(c).argmax()); top.append((abs(float(c[i])), round(s/r, 1), round(i/r, 1)))
print("R3 waves, 4 s against the rest: highest", [(round(a, 2), b, c) for a, b, c in sorted(top, reverse=True)[:3]], "(0.8 = a copy)")
E16 = np.stack([np.nan_to_num(Z[:, 8:14].mean(1)), np.nan_to_num(Z[:, 14:].mean(1))], 1)
def rep(E2):
    e = E2[::4]; n = 400; best = 0
    for s in range(0, len(e)-n, 200):
        x = e[s:s+n]-e[s:s+n].mean(0); c = sum(np.correlate(e[:, b], x[:, b], "valid") for b in (0, 1)); en = np.sqrt(np.convolve((e**2).sum(1), np.ones(n), "valid")*(x**2).sum()+1e-9); c = c/en; c[max(0, s-300):s+300] = 0; best = max(best, float(c.max()))
    return best
off = 12*STEP/hop; seg = [E16[int(i*STEP/hop):int((i+1)*STEP/hop)][:230] for i in range(12, 101)]; seg = [np.pad(s, ((0, 230-len(s)), (0, 0))) for s in seg]; v = rep(np.concatenate(seg)); nul = sorted(rep(np.concatenate([seg[j] for j in rng.permutation(89)])) for _ in range(200)); print(f"   pattern of 16 s: best repeat {v:.2f}; wrong orders middle {nul[100]:.2f}, highest {nul[-1]:.2f}")
