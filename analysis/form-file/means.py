"""The mean picture of each animated set. python3 -B means.py FORM2.npy OUTFOLDER     Undoes the equalizer (worked out from a noisy stretch, 200-220 s), then averages the pictures of a set. Nothing else is tuned; ends come from chain/set lists."""
import sys, numpy as np, scipy.signal as ss
from PIL import Image
x = np.load(sys.argv[1], mmap_mode="r")[0]; OUT = sys.argv[2]; N = 8192; r = lambda u, v: float(np.corrcoef(np.ravel(u), np.ravel(v))[0, 1])
a = np.asarray(x[200 * 44100:220 * 44100], float); f, p = ss.welch(a, 44100, nperseg=1024, nfft=N); lp = np.log(p); lp[f > 15000] = lp[np.flatnonzero(f <= 15000)[-1]]
c = np.fft.ifft(np.concatenate([lp, lp[-2:0:-1]]) / 2).real; w = np.zeros(N); w[0] = 1; w[1:N // 2] = 2; w[N // 2] = 1; INV = np.fft.ifft(np.exp(-np.fft.fft(c * w))).real[:2048]; LP = ss.firwin(101, 14900, fs=44100)
def white(a, b): s = np.asarray(x[a - 4096:b + 200], float); return ss.fftconvolve(ss.fftconvolve(s, INV)[:len(s)], LP, "same")[4096:4096 + b - a]
def pic(M, row, bs, fn, z):
    P = M.reshape(-1, row // bs, bs); T = [np.kron((P[:, :, j] - P[:, :, j].mean()) / P[:, :, j].std(), np.ones(z)) for j in range(bs)]
    Image.fromarray(np.clip(np.vstack([np.hstack([np.pad(t, 2) for t in T[i:i + 4]]) for i in range(0, bs, 4)]) * 50 + 128, 0, 255).astype(np.uint8)).save(OUT + "/" + fn)
SETS = (("A 34 pictures", 19719600 // 16 * 16, 262144, 34), ("B 46 pictures", 27759700 // 8 * 8 + 5, 131072, 46), ("C 47 pictures", 35977216, 131072, 47))
if __name__ == "__main__":
    for n, e, L, k in SETS:
        Q = white(e - k * L, e).reshape(k, L); odd, ev = Q[::2].mean(0), Q[1::2].mean(0); M = Q.mean(0); m = M - M.mean(); F = np.fft.rfft(m, 2 * L); ac = np.fft.irfft(np.abs(F) ** 2)[:8400] / np.arange(L, L - 8400, -1); ac /= ac[0]
        ks = [i for i in np.argsort(-ac[100:])[:60] + 100 if ac[i] == ac[i - 6:i + 7].max()][:6]
        print("%s: half against half r %.3f, one half slid by 8 rows %.3f; rows repeat best at" % (n, r(odd, ev), r(odd, np.roll(ev, 16384))), [(int(i), round(float(ac[i]), 2)) for i in ks]); np.save(OUT + "/mean_%s.npy" % n[0], M.astype("f4"))
