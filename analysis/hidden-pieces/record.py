"""record.py NAME SIDE RECORD : pitch and speed of a soundtrack against a record. Both as loudness by time (50 a second) and pitch (48 steps an octave), evened; the record is moved in pitch, stretched in time and slid; the best likeness for each pitch."""
import sys, subprocess, numpy as np; from sounds import *; from follow import find
from scipy.fft import rfft, irfft, next_fast_len
def cq(x, sr, lo=30., n=48*8, hop=50):
    N = 16384 if sr > 30000 else 4096; w = np.hanning(N); H = sr/hop; k = int((len(x)-N)/H); f0 = lo*2**(np.arange(n)/48); b = f0*N/sr; o = np.zeros((n, k), "f4")
    for i in range(k):
        s = int(i*H); S = np.abs(rfft(x[s:s+N]*w))**2; j = np.minimum(b.astype(int), N//2-1); g = b-j; o[:, i] = np.log(S[j]*(1-g)+S[j+1]*g+1e-9)
    o -= o.mean(1, keepdims=True); o -= np.stack([np.convolve(c, np.ones(25)/25, "same") for c in o.T], 1); return o
if __name__ == "__main__":
    f, ch, sr, _ = find(sys.argv[1]); a = read(f, 0, 600, ch, sr)[int(sys.argv[2])].astype(float); b = read(sys.argv[3], 0, 600, 1, 44100)[0].astype(float); A = cq(a, sr); B = cq(b, 44100); T = []
    lo, hi = int(48*np.log2(50/30)), int(48*np.log2(1500/30)); rows = np.arange(lo, hi, 2)
    for sp in [float(v) for v in sys.argv[4:]] or np.arange(.97, 1.031, .0025):              # sp: how much longer the soundtrack is
        t = np.arange(int(B.shape[1]*sp))/sp; j = np.minimum(t.astype(int), B.shape[1]-2); g = t-j; C = B[:, j]*(1-g)+B[:, j+1]*g; N = next_fast_len(A.shape[1]+C.shape[1]); FA = rfft(A[rows], N, axis=1); FC = np.conj(rfft(C, N, axis=1)); ea = (A[rows]**2).sum()
        for sh in range(-12, 48*3):                                                                # record lowered by sh/4 semitones
            r2 = rows+sh; ok = r2 < C.shape[0]
            r = irfft((FA[ok]*FC[r2[ok]]).sum(0), N); i = int(r.argmax()); T.append((r[i]/np.sqrt((A[rows[ok]]**2).sum()*(C[r2[ok]]**2).sum()), sp, sh/4, (i if i < N//2 else i-N)/50))
    T.sort(reverse=True); print(sys.argv[1], "against", pathlib.Path(sys.argv[3]).name); [print("  likeness %.3f: soundtrack %.4f times as long, lowered by %.2f semitones (pitch x %.4f), begins %.2f s later" % (q[0], q[1], q[2], 2**(-q[2]/12), q[3])) for q in T[:6]]; best = T[0]; o = [q for q in T if abs(q[2]-best[2]) > 1]; print("  best at another pitch: %.3f (lowered by %.2f, %.4f, %.2f s)" % o[0])
