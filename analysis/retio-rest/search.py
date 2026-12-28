"""search.py SOUND RECORD OUT.npz [seconds of a window] : stretches of the sound (100 to 700 Hz) against the record at every speed (0.1 to 10 times as long, steps of 1%) and pitch (-24 semitones up to +36 down, quarters), forwards and backwards. Pictures of pitch and time, evened; spreads over all delays."""
import sys, numpy as np; from snd import *; from scipy.fft import rfft, irfft, next_fast_len
HOP = 20
def cq(x, f0, n, N, per=48):
    w = np.hanning(N); H = SR/HOP; k = int((len(x)-N)/H); b = f0*2**(np.arange(n)/per)*N/SR; j = b.astype(int); g = b-j; o = np.zeros((n, k), "f4")
    for i in range(k): s = int(i*H); S = np.abs(np.fft.rfft(x[s:s+N]*w))**2; o[:, i] = np.log(S[j]*(1-g)+S[j+1]*g+1e-4)
    return o
def even(o, m): c = np.cumsum(np.pad(o, ((0, 0), (m//2+1, m//2)), "edge"), 1); o = o-(c[:, m:]-c[:, :-m])/m; o = o-o.mean(0); return o/(o.std(0)+.3)
if __name__ == "__main__":
    W = int(float(sys.argv[4])*HOP) if len(sys.argv) > 4 else 25*HOP; a = read(sys.argv[1]); b = read(sys.argv[2]); A = even(cq(a, 100, 134, 16384), 81)[::2]
    B0 = cq(b, 25, 48*8, 8192); st = np.linspace(20, A.shape[1]-W-60, 8).astype(int); R = []; Z = np.stack([A[:, s:s+W] for s in st]); Z -= Z.mean(2, keepdims=True); eZ = (Z**2).sum((1, 2)); off = 96   # row of 100 Hz in B0
    for sg in (1, -1):
        for r in np.exp(np.arange(np.log(.1), np.log(10.01), .01)):
            m = int(B0.shape[1]*r)
            if m < 60: continue
            t = np.arange(m)/r
            if r < 1: k = max(1, int(round(1/r))); c = np.cumsum(np.c_[np.zeros(len(B0)), B0], 1); q0 = np.clip((t-k/2).astype(int), 0, B0.shape[1]-k); B = (c[:, q0+k]-c[:, q0])/k
            else: j = np.minimum(t.astype(int), B0.shape[1]-2); g = np.clip(t-j, 0, 1); B = B0[:, j]*(1-g)+B0[:, j+1]*g
            B = even(B, 81)[:, ::sg]; N = next_fast_len(m+W); FB = rfft(B, N, axis=1, workers=2).astype("c8"); FZ = np.conj(rfft(Z, N, axis=2, workers=2)).astype("c8")
            for sh in range(-48, 145):                                     # quarter semitones; record lowered by sh/4
                rr = off+sh+np.arange(0, 134, 2); ok = (rr >= 0) & (rr < 384)
                if ok.sum() < 40: continue
                x = irfft(np.einsum("srf,rf->sf", FZ[:, ok], FB[rr[ok]]), N, axis=1, workers=2)[:, :max(m-W//2, 30)]; sd = np.sqrt(eZ*ok.mean()*ok.sum()/1)[:, None]; i = x.argmax(1); mad = 1.48*np.median(np.abs(x-np.median(x, 1, keepdims=True)), 1)
                for s in range(8): R.append((sg, r, sh/4, s, x[s, i[s]]/mad[s], x[s, i[s]]/eZ[s], i[s]/HOP, st[s]/HOP))
        print("done", sg, flush=True)
    R = np.array(R, "f4"); np.savez_compressed(sys.argv[3], R=R)
    for s in range(8):
        q = R[R[:, 3] == s]; o = np.argsort(-q[:, 5])[:400]; u = []
        for i in o:
            if all(abs(q[i, 2]-q[j, 2]) > .6 or abs(np.log(q[i, 1]/q[j, 1])) > .06 or q[i, 0] != q[j, 0] for j in u): u.append(i)
        print("stretch at %5.1f s: " % q[0, 7]+"; ".join("%s x%.2f long, %+.2f st down, like %.3f (%.0f spreads) at %.1f s" % ("fwd" if q[i, 0] > 0 else "BACK", q[i, 1], q[i, 2], q[i, 5], q[i, 4], q[i, 6]) for i in u[:5]))
