"""phase.py DIR : phase of the joins along the sound, from the strength over 400 Hz folded at the piece length. Prints runs of one phase."""
import sys, numpy as np
D = sys.argv[1]; F = 27.292217; fs = 4410.; u = np.load(D+"/high.npy", mmap_mode="r"); W, H = 12., 2.; M = 64
def fold(t, w=W):
    a = int(t*fs); x = np.log(np.asarray(u[a:a+int(w*fs)], "f8")+1e-5); i = np.arange(a, a+len(x)); x = x-np.convolve(x, np.ones(161)/161, "same"); b = ((i/fs*F) % 1*M).astype(int); return np.bincount(b, x, M)/np.bincount(b, minlength=M)
if __name__ == "__main__":
    T = np.arange(0, 20029-W, H); G = np.array([fold(t) for t in T]); np.save(D+"/fold.npy", G)
    # template: aligned mean, by iteration
    q = np.fft.rfft(G, axis=1); tm = q[np.abs(q[:, 1]).argsort()[-2000:]]; tm = (tm*np.exp(-1j*np.angle(tm[:, 1])[:, None]*np.arange(M//2+1))).mean(0)
    for _ in range(10):
        c = np.fft.irfft(q*np.conj(tm), M*4, axis=1); s = c.argmax(1)/(M*4.); a = q*np.exp(2j*np.pi*s[:, None]*np.arange(M//2+1)); tm = (a/np.linalg.norm(q, axis=1)[:, None]).mean(0); tm[0] = 0
    r = c.max(1)*M*4/2/(np.linalg.norm(q[:, 1:], axis=1)*np.linalg.norm(tm))/M*1; np.save(D+"/ph.npy", np.c_[T, s, r]); w = np.fft.irfft(tm, M); print("shape of the fold:", " ".join("%.2f" % v for v in w/np.abs(w).max()))
    k = 0
    for i in range(1, len(T)+1):
        if i == len(T) or abs((s[i]-s[i-1]+.5) % 1-.5) > .03:
            if i-k >= 3: print("%8.0f to %8.0f s: phase %.3f to %.3f, fit %.2f" % (T[k], T[i-1]+W, s[k], s[i-1], np.median(r[k:i])))
            k = i
