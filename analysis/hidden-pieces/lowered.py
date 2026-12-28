"""lowered.py SOUND SIDE RECORD : is the sound a record lowered in pitch (length kept, any delay), or sped up (pitch kept)? Pictures of pitch and time; every quarter semitone from 0 to 60 down, and every speed from 1 to 12."""
import sys, numpy as np; from sounds import *; from follow import find
from scipy.fft import rfft, irfft, next_fast_len
def cq(x, sr, f0, oct, hop=50, per=48, N=8192):
    w = np.hanning(N); H = sr/hop; k = int((len(x)-N)/H); n = per*oct; b = f0*2**(np.arange(n)/per)*N/sr; j = np.minimum(b.astype(int), N//2-1); g = np.clip(b-j, 0, 1); o = np.zeros((n, k), "f4")
    for i in range(k): s = int(i*H); S = np.abs(rfft(x[s:s+N]*w))**2; o[:, i] = np.log(S[j]*(1-g)+S[j+1]*g+1e-9*S.max()+1e-12)
    return o
def even(o, m=50): o = o-np.stack([np.convolve(c, np.ones(m)/m, "same") for c in o]); o -= o.mean(0); return o/(o.std()+1e-9)
f, ch, sr, _ = find(sys.argv[1]); a = read(f, 0, 600, ch, 8000 if False else 44100)[int(sys.argv[2])].astype(float); g, ch2, sr2, _ = find(sys.argv[3]); b = read(g, 0, 600, ch2, 44100)[0].astype(float)
from scipy.signal import resample_poly
al = resample_poly(a, 1, 8); A = cq(al, 44100/8, 40, 5, N=1024)          # 40 to 1,280 Hz
B = cq(b, 44100, 40, 8, N=4096); A = even(A); T = []
def test(BB, tag):
    n = min(len(A), len(BB)); C = even(BB[:n]); N = next_fast_len(A.shape[1]+C.shape[1]); r = irfft((rfft(A[:n], N, axis=1)*np.conj(rfft(C, N, axis=1))).sum(0), N); L = np.r_[np.arange(0, A.shape[1]), np.arange(-C.shape[1], 0)]; r = r[L]; ov = np.minimum(A.shape[1], L+C.shape[1])-np.maximum(0, L); ok = ov > .5*min(A.shape[1], C.shape[1]); z = r[ok]/np.sqrt(ov[ok]*n); i = int(z.argmax()); T.append((z[i]/np.median(np.abs(z))*.6745, z[i], tag, L[ok][i]/50))
for s in range(0, 61*4): 
    if B[s*48//48*1:].shape[0] >= 96: test(B[s:], "lowered %.2f semitones" % (s/4))
for v in np.exp(np.arange(0, np.log(12), .004)): t = np.arange(int(B.shape[1]/v))*v; test(B[:, t.astype(int)], "sped up %.3f times" % v)
T.sort(reverse=True); print(sys.argv[1], "against", sys.argv[3].split("/")[-1], "|", "; ".join("%s: %.1f spreads (likeness %.3f, delay %.1f s)" % (q[2], q[0], q[1], q[3]) for q in T[:4]))
