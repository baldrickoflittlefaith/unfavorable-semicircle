"""reading.py READING.mp3|mp4 BYTES.npz KEY.npy : test 5 of CHECKS-source.txt. Are the numbers or the bare values of the noises found in the known reading of the alphabet, at any rate from 4,000 to 48,000 values a second?
Likeness is taken for every place of the reading: 1 is identical. Planted: 1,249 pairs of the reading at 22,317 a second, stored as 16-bit numbers (loudest 256 x 8), opened as bytes, each byte wrong by 16 units (standard deviation)."""
import sys, subprocess, numpy as np
from scipy.fft import rfft, irfft, next_fast_len
b = np.load(sys.argv[2])["b"]; key = np.load(sys.argv[3], allow_pickle=True).item(); I = {v: k for k, v in key.items()}
def reading(r): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
X = reading(48000); X = X-X.mean(); FX = rfft(X); N = len(X)
def at(rate): m = int(round(N*rate/48000)); k = min(len(FX), m//2+1); F = np.zeros(m//2+1, complex); F[:k] = FX[:k]; return irfft(F, m)*m/N
def numbers(v, low, high): u = v.reshape(-1, 4); return (u[:, low]-256*(u[:, high] > 128))
S = {}
import re
# loud channel of the noises that have two loud halves: places from numbers_test.txt (cut 0: low at 0 and 2; cut 1: low at 1 and 3, record moved by one)
for m in re.finditer(r"^'(.)'.*?\| cut (\d)", open("analysis/holdout-file/numbers_test.txt").read(), re.M):
    if m[1] in "stv":
        v = np.roll(b[I[m[1]]], -int(m[2])); v = v[:4996]
        for h in (0, 2): S["%s numbers %d" % (m[1], h//2+1)] = numbers(v, h, h+1)
for k in "ea": S["%s bare values" % k] = b[I[k]][:4996]-128
g = np.random.default_rng(4); y = at(22317.); a = int(20.4*22317) if len(sys.argv) < 5 else int(np.argmax(np.convolve(y*y, np.ones(1249), 'valid'))); q = y[a:a+1249]; q = np.round(q/abs(q).max()*2048).astype("<i2"); raw = np.frombuffer(np.stack([q, q], 1).tobytes(), "u1").astype(float)+g.normal(0, 16, 4996); raw = np.clip(raw, 0, 255)
u = raw.reshape(-1, 4); hi = np.round(u[:, 1]); S["PLANTED, sign only as in HOLDOUT"] = u[:, 0]-256*(hi > 128)
q2 = np.round(q/16.).astype("<i2"); raw = np.clip(np.frombuffer(np.stack([q2, q2], 1).tobytes(), "u1").astype(float)+g.normal(0, 16, 4996), 0, 255); S["PLANTED, quiet (under 128)"] = numbers(raw, 0, 1)
q = at(22317.)[a:a+4996]; S["PLANTED, bare values"] = q/abs(q).max()*127+g.normal(0, 16, 4996)
if len(sys.argv) > 4: S = {k: v for k, v in S.items() if 'PLANTED' in k}; print('planted cases from the loudest stretch, at %.2f s' % (a/22317))
best = {k: [0, 0, 0, 0] for k in S}; rates = 4000*1.002**np.arange(int(np.log(12)/np.log(1.002))+1)
T = {k: ((v-v.mean())/np.linalg.norm(v-v.mean())).astype('f4') for k, v in S.items()}
for r in rates:
    y = at(r); n = next_fast_len(len(y)+5000, True); Y = rfft(y.astype('f4'), n, axis=0); c = np.r_[0, np.cumsum(y)]; c2 = np.r_[0, np.cumsum(y*y)]; E = {}
    for m in {len(v) for v in T.values()}: s = c[m:]-c[:-m]; e = c2[m:]-c2[:-m]-s*s/m; E[m] = np.sqrt(np.maximum(e, 1e-4*e.max()))
    for k, v in T.items():
        m = len(v)
        for d, w in ((0, v), (2, v[::-1])):
            z = abs(irfft(Y*np.conj(rfft(w, n)), n)[:len(E[m])]/E[m]); j = int(z.argmax())
            if z[j] > best[k][d]: best[k][d] = z[j]; best[k][d+1] = r if d == 0 else 0; best[k][1] = r if d == 0 else best[k][1]
print("%d rates from %.0f to %.0f. HIT: over 0.5 and over 1.5 times backwards" % (len(rates), rates[0], rates[-1]))
for k, v in best.items(): print("  %-34s forwards %.3f at %.0f a second   backwards %.3f   %s" % (k, v[0], v[1], v[2], "HIT" if v[0] > .5 and v[0] > 1.5*v[2] else "-"))
print("likeness of a number to the next one: " + "  ".join("%s %.2f" % (k, np.corrcoef(v[:-1], v[1:])[0, 1]) for k, v in S.items())); print("the reading, at 44,100: %.3f" % np.corrcoef(at(44100.)[:-1], at(44100.)[1:])[0, 1])
