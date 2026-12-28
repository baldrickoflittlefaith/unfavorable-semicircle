"""The matches at 0.18 times (⊕BROTHER 2 faster than CRIMP): are they steady buzzes? Pitch of both, and how much a buzz fits itself one, two, five turns on."""
from common import *
def period(x, lo, hi):
    x = x-x.mean(); n = len(x); F = np.fft.rfft(x*np.hanning(n), 8*n); a = np.fft.irfft(abs(F)**2)[:n//2]; a /= a[0]; k = np.arange(int(SR/hi), int(SR/lo)); j = k[a[k].argmax()]; return SR/j, a[j]
B, C = read("SNB 2"), read("CRIMP"); ff = lambda x, f: np.fft.irfft(np.fft.rfft(x)*(np.fft.rfftfreq(len(x), 1/SR) < f)*(np.fft.rfftfreq(len(x), 1/SR) > 20), len(x))
for t in (149.5, 151.75, 153.5, 161.5, 173.25): print("⊕BROTHER 2 at %.2f s: repeats %.1f times a second (%.2f)" % ((t,)+period(ff(B[int(t*SR):int((t+.25)*SR), 0], 2300), 60, 400)))
for t in (2, 28.5, 32, 45, 54, 63, 80):
    for c in (0, 1): print("CRIMP at %.1f s %s: repeats %.2f times a second (%.2f)" % ((t, "LR"[c])+period(ff(C[int(t*SR):int((t+1.4)*SR), c], 415), 20, 90)))
