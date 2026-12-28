"""golden_sign.py DIR : which rate is right, 27.292180 (golden-source) or 27.292254? Asked without phases that carry a sign: for each unbroken run the loudness above 400 Hz (high.npy, 4,410 values a second) is multiplied by a wave of the trial rate and its overtones 1 to 4, and the strengths are added. Control: an artificial row of joins at a known rate."""
import sys, numpy as np
D = sys.argv[1]; fs = 4410.; u = np.load(D+"/high.npy", mmap_mode="r"); t, s, r = np.load(D+"/ph.npy").T; k = 0; runs = []
for i in range(1, len(t)+1):
    if i == len(t) or abs((s[i]-s[i-1]+.5) % 1-.5) > .03:
        if t[i-1]-t[k] >= 150: runs.append((t[k]+4, t[i-1]+6))
        k = i
F = np.arange(27.29180, 27.29270, .00001)
def power(x, a):
    n = len(x)//21*21; x = x[:n]-x[:n].mean(); g = (a+np.arange(n))/fs; o = np.zeros(len(F)); F0 = F.mean()
    for h in range(1, 5):
        z = (x*np.exp(-2j*np.pi*h*F0*g)); m = n//2205*2205; z = z[:m].reshape(-1, 2205).sum(1); c = (np.arange(len(z))+.5)*2205/fs; o += np.abs(np.exp(-2j*np.pi*h*np.outer(F-F0, c))@z)**2/(np.abs(z)**2).sum()
    return o
P = 0; Q = 0; C = 0; V = []
for a, b in runs:
    i = int(a*fs); x = np.log(np.asarray(u[i:int(b*fs)], "f8")+1e-5); x = x-np.convolve(x, np.ones(161)/161, "same"); p = power(x, i); V.append(p); P = P+p
    j = np.arange(len(x)); y = ((i+j)/fs*27.2922525 % 1 < .1)*1.+np.random.default_rng(len(x)).normal(size=len(x))*2; C = C+power(y, i)
V = np.array(V); rng = np.random.default_rng(1); best = [F[V[rng.integers(0, len(V), len(V))].sum(0).argmax()] for _ in range(1000)]
print(len(runs), "runs, %.0f s; best rate %.6f +- %.6f; strength there %.0f, at 27.292180 %.0f, at 27.290666 (44,100, 20.10 semitones) not on the list; artificial joins at 27.2922525 found at %.6f" % (sum(b-a for a, b in runs), F[P.argmax()], np.std(best), P.max(), P[np.abs(F-27.29218).argmin()], F[C.argmax()]))
