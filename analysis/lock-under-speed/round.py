"""round.py : part 1 a, b, d and part 6 of CHECKS.txt. The round on the right: its length, how well it foretells a pause, its pulses."""
from common import *
from scipy.signal import find_peaks
X = dec(LOCK, 2, 0, 62); D = 8; r = SR//D; y = bp(X[:, 1], 15, 330)[::D]; Q = [(p//D+30, q//D-30) for p, q in PAUSES]; dy = np.gradient(y)
def fit(v, Q, L):
    o = []
    for l in L: m, c = fold(v, l/D, Q, 1480); o.append(1-sum(((v[p:q]-at(m, l/D, np.arange(p, q)))**2).sum() for p, q in Q)/sum((v[p:q]**2).sum() for p, q in Q))
    return np.array(o)
L = np.arange(35440, 35600, .5); e = fit(y, Q, L); ew = fit(dy, Q, L); b = L[e.argmax()]; print("length, plain", b, "explained", round(e.max(), 4), "| weighted", L[ew.argmax()], round(ew.max(), 4))
o = [];
for k in range(4): R = Q[:k]+Q[k+1:]; o.append((L[fit(y, R, L).argmax()], L[fit(dy, R, L).argmax()]))
print("length with one pause left out (plain, weighted):", o)
per = float(L[ew.argmax()]); print("used:", per)
for nm, v in (("plain", y), ("weighted", dy)):
    a = []
    for k in range(4):
        m, c = fold(v, per/D, Q[:k]+Q[k+1:], 1480); i = np.arange(*Q[k]); ok = at((c > 0)*1., per/D, i) > .99; q = [cor(v[i][ok], at(m, per/D, i+s)[ok]) for s in range(0, int(per/D), 5)]; a.append((round(cor(v[i][ok], at(m, per/D, i)[ok]), 3), round(float(ok.mean()), 2), round(max(q[60:-60]), 3)))
    print("round without a pause, laid on that pause,", nm, "(likeness, share heard, best at another shift over 50 ms away):", a)
def onb(v): return fold(v, per/D, Q, int(per/D))[0]
bands = ((15, 60), (60, 120), (120, 200), (200, 330))
for lo, hi in bands:
    v = bp(X[:, 1], lo, hi)[::D]; print(lo, hi, "Hz: level", round(float(db(rms(np.concatenate([v[p:q] for p, q in Q])))), 1), "dB, explained by the round", round(float(fit(v, Q, [per])[0]), 3))
z = bp(X[:, 1], 15, 1000)  # full rate round for later
M, c = fold(z, per, PAUSES, int(per)); np.save(W+"round.npy", M); print("places never heard", int((c < .5).sum())); np.save(W+"per.npy", per)
s = M[::D]; h = np.r_[s, s, s]; n = len(s); env = np.abs(h)
print("round in 24 steps, mean and loudness:", [(round(float(a.mean()), 2), round(float(rms(a)), 2)) for a in np.array_split(M, 24)])
a = np.fft.irfft(np.abs(np.fft.rfft(M-M.mean()))**2); a /= a[0]; k = find_peaks(a[:len(a)//2+1], distance=1500)[0]; print("round on itself, turned (samples, likeness):", [(int(i), round(float(a[i]), 2)) for i in k[np.argsort(-a[k])][:6]], "| a third:", round(per/3, 1), round(float(a[int(per/3)]), 3))
for i in (2, 3, 4): print("part of the power in every", i, "-th line of the round (all if the round is", i, "equal parts):", round(float((np.abs(np.fft.rfft(M-M.mean()))**2)[::i].sum()/(np.abs(np.fft.rfft(M-M.mean()))**2).sum()), 3))
P = np.abs(np.fft.rfft(M-M.mean()))**2; o = np.argsort(-P)[:10]; print("strongest lines (number in the round, Hz, share):", [(int(i), round(i*SR/per, 1), round(float(P[i]/P.sum()), 3)) for i in o])
print("largest, smallest of the raw sound in the pauses:", [(round(float(X[p:q, 1].max()), 3), round(float(X[p:q, 1].min()), 3)) for p, q in PAUSES], "LOCK before:", X[5*SR:25*SR, 1].max().round(3), X[5*SR:25*SR, 1].min().round(3))
