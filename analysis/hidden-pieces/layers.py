"""LAYERS=OUT.txt layers.py SOUND SIDE RECORD [lo hi Hz] : copies of a record inside a soundtrack at other pitches but the same length. For each pitch (1/8 semitone, 48 down to 24 up): likeness of the pictures of pitch and time within 1 s of the same moment, in units of the spread at all other delays."""
import sys, numpy as np; from sounds import *; from follow import find
from scipy.fft import rfft, irfft, next_fast_len
import record
f, ch, sr, _ = find(sys.argv[1]); lo, hi = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (40, 3000); a = read(f, 0, 600, ch, sr)[int(sys.argv[2])].astype(float); b = read(sys.argv[3], 0, 600, 1, 44100)[0].astype(float); n8 = 96
def cq8(x, sr, f0=20., n=n8*10, hop=50):
    N = 16384 if sr > 30000 else 8192; w = np.hanning(N); H = sr/hop; k = int((len(x)-N)/H); b = f0*2**(np.arange(n)/n8)*N/sr; o = np.zeros((n, k), "f4"); j = np.minimum(b.astype(int), N//2-1); g = np.clip(b-j, 0, 1)
    for i in range(k): s = int(i*H); S = np.abs(rfft(x[s:s+N]*w))**2; o[:, i] = np.log(S[j]*(1-g)+S[j+1]*g+1e-9)
    o -= o.mean(1, keepdims=True); return o-np.stack([np.convolve(c, np.ones(25)/25, "same") for c in o.T], 1)
A = cq8(a, sr); B = cq8(b, 44100); r0, r1 = int(n8*np.log2(lo/20)), int(n8*np.log2(hi/20)); rows = np.arange(r0, r1, 3); N = next_fast_len(A.shape[1]+B.shape[1]); FA = rfft(A, N, axis=1); FB = np.conj(rfft(B, N, axis=1)); T = []
for sh in range(-24*8, 48*8+1):
    r2 = rows+sh; ok = (r2 >= int(n8*np.log2(150/20))) & (r2 < int(n8*np.log2(9000/20)))
    if ok.sum() < 20: continue
    r = irfft((FA[rows[ok]]*FB[r2[ok]]).sum(0), N); r /= np.sqrt((A[rows[ok]]**2).sum()*(B[r2[ok]]**2).sum()); k = np.r_[np.arange(-50, 51)]; far = np.r_[r[200:3000], r[-3000:-200]]; i = int(r[k].argmax()); T.append((sh/8, r[k][i], (r[k][i]-far.mean())/far.std(), k[i]/50, ok.sum()))
T = np.array(T); np.savetxt(__import__("os").environ.get("LAYERS", "layers.txt"), T); u = []
for i in np.argsort(-T[:, 2]):
    if T[i, 2] < 6: break
    if all(abs(T[i, 0]-T[j, 0]) > .6 for j in u): u.append(i)
print(sys.argv[1].split("/")[-1], "layers over 6 spreads: "+("; ".join("lowered %.3f semitones (x %.4f): likeness %.3f, %.0f spreads, delay %.2f s" % (T[i, 0], 2**(-T[i, 0]/12), T[i, 1], T[i, 2], T[i, 3]) for i in u[:14]) or "none")+" | tried %d pitches, median of spreads %.1f" % (len(T), np.median(T[:, 2])))
