"""course.py RETIO RECORD START OUT.npy : one steady filter from the record (blocks of 2,048); the share explained by 10 s; loudness of what is left; the remainder is written as f4. Every second is taken away with a filter fitted WITHOUT its own 8 s."""
import sys, numpy as np; from snd import *; from take import frames
def remove(a, B, N=2048, folds=8, lam=1e-3):
    """a: sound; B: list of regressors on the same clock. Returns remainder and explained part."""
    H = N//4; A = frames(a, N, H); X = np.stack([frames(b, N, H) for b in B], 2); c = ((np.arange(len(A))*H+N/2)/SR//8).astype(int); P = np.zeros_like(A); GG = {}; CC = {}
    for k in range(folds): m = c % folds == k; GG[k] = np.einsum("tfi,tfj->fij", np.conj(X[m]), X[m]); CC[k] = np.einsum("tfi,tf->fi", np.conj(X[m]), A[m])
    for k in range(folds):
        m = c % folds == k; G = sum(GG[j] for j in GG if j != k); C = sum(CC[j] for j in CC if j != k); d = np.einsum("fii->fi", G).real; W = np.linalg.solve(G+lam*np.einsum("fi,ij->fij", d+1e-6, np.eye(X.shape[2])), C[..., None])[..., 0]; P[m] = np.einsum("tfi,fi->tf", X[m], W)
    w = np.sin(np.pi*(np.arange(N)+.5)/N); y = np.zeros(len(a)); z = np.full(len(a), 1e-9); q = np.fft.irfft(P, N, axis=1)*w
    for t in range(len(A)): y[t*H:t*H+N] += q[t]; z[t*H:t*H+N] += w*w
    y = y/np.maximum(z, 1); return a-y, y, A, P
if __name__ == "__main__":
    a = read(sys.argv[1]); b = shift(read(sys.argv[2]), float(sys.argv[3]), 0, len(a)); r, y, A, P = remove(a, [b]); np.save(sys.argv[4], r.astype("f4"))
    f = np.arange(A.shape[1])*SR/2048; t = (np.arange(len(A))*512+1024)/SR; j = (f >= 100) & (f < 700); B = frames(b, 2048, 512); db = lambda v: 10*np.log10(v+1e-9)
    print("share explained, all: "+", ".join("%d-%d Hz %.1f%%" % (lo, hi, 100*(1-(np.abs((A-P)[:, (f >= lo) & (f < hi)])**2).sum()/(np.abs(A[:, (f >= lo) & (f < hi)])**2).sum())) for lo, hi in BANDS+((100, 700),)))
    for k in range(0, 203, 10): m = (t >= k) & (t < k+10); e = (np.abs(A[m][:, j])**2).sum(); print("  %3d s: explained %5.1f%% of 100-700 Hz | level RETIO %.1f dB, record %.1f dB, ratio explained/record %.1f dB" % (k, 100*(1-(np.abs((A-P)[m][:, j])**2).sum()/e), db(e/m.sum()), db((np.abs(B[m][:, j])**2).sum()/m.sum()), db((np.abs(P[m][:, j])**2).sum())-db((np.abs(B[m][:, j])**2).sum())))
    ea = np.array([a[i:i+2205].std() for i in range(0, len(a)-2205, 2205)]); from scipy.signal import butter, sosfiltfilt; bb = sosfiltfilt(butter(3, [100, 700], "band", fs=SR, output="sos"), b); eb = np.array([bb[i:i+2205].std() for i in range(0, len(a)-2205, 2205)]); la, lb = np.log(ea+1e-4), np.log(eb+1e-4); hp = lambda v: v-np.convolve(v, np.ones(81)/81, "same"); u, v = hp(la)[40:3980], hp(lb)[40:3980]; print("loudness by 50 ms, slow part taken off: likeness RETIO to record at shifts", " ".join("%+d:%.2f" % (s*50, np.corrcoef(np.roll(v, s), u)[0, 1]) for s in range(-6, 13)))
