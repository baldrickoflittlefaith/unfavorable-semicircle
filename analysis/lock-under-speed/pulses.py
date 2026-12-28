"""pulses.py : after lines.txt (neither description fits fully). Every pulse of the right side in the pauses by itself: when it comes, how it resembles the mean pulse, and where in its turn the tone near 58 Hz stands."""
from common import *
X = dec(LOCK, 2, 0, 62); D = 8; r = SR//D; y = bp(X[:, 1], 15, 330)[::D]
from scipy.signal import hilbert, find_peaks
en = sosfiltfilt(butter(3, 9, fs=r, output="sos"), y**2); w = int(.21*r)
P = []
for p, q in PAUSES:
    k = find_peaks(en[p//D:q//D], distance=int(.15*r))[0]+p//D; P += [i for i in k if i-w//2 >= p//D and i+w//2 <= q//D and en[i] > .2*en[p//D:q//D].max()]
P = np.array(P); print(len(P), "whole pulses; loudness peaks at s", np.round(P/r, 3), "\n gaps in samples", np.diff(P)*D)
t0 = P.copy(); ref = y[P[0]-w//2:P[0]+w//2].copy()
for it in range(6):
    S = []; Z = []
    for j, i in enumerate(P):
        z = range(-150, 151); c = [cor(ref, y[i+u-w//2:i+u+w//2]) for u in z]; u = int(np.argmax(c)); t0[j] = i+z[u]; S.append(c[u]); Z.append(y[t0[j]-w//2:t0[j]+w//2])
    ref = np.mean(Z, 0)
print("best likeness of each pulse to the mean pulse:", np.round(S, 2)); T = t0*D; print("their times, samples:", T); print("gaps:", np.diff(T)); per = 35514
print("gaps as shares of 11,838:", np.round(np.diff(T)/11838, 3)); print("place in the round of 35,514:", T % per)
C = np.array([[cor(a, b) for a in Z] for b in Z]); print("likeness of every pulse with every other at these times, lowest and middle:", round(float(C.min()), 3), round(float(np.median(C)), 3))
F = np.array([y[t-w//2:t+w//2] for t in P]); C2 = np.array([[cor(a, b) for a in F] for b in F]); print("the same at the times of greatest loudness:"); print(np.round(C2, 2))
