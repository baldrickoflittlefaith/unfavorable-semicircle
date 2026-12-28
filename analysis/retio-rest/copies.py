"""copies.py SOUND RECORD START OUT.npz [HZ_LO HZ_HI] : copies of the record at every pitch (-24 up to +48 down, 1/8 semitone) whose delay may grow evenly: likeness for each pitch and delay (-1 to +1.5 s) by 10 s, then summed along straight lines (stretch 0.99 to 1.01). Spreads over delays far off."""
import sys, numpy as np; from snd import *; import search; from scipy.fft import rfft, irfft
search.HOP = 100; HOP = 100
def table(a, b, lo=100., hi=700.):
    nr = int(96*np.log2(hi/lo)); A = search.even(search.cq(a, lo, nr, 8192, 96), 81); B = search.even(search.cq(b, lo/4, min(nr+576, int(96*np.log2(16000/lo*4))), 8192, 96), 81); n = min(A.shape[1], B.shape[1]); W = 1000; st = np.arange(0, n-W+1, W); out = np.zeros((577, len(st), 251), "f4")
    BB = np.pad(B[:, :n], ((0, 0), (400, 400))); N = 2048; ref = np.zeros((577, len(st)), "f4")
    for q, s in enumerate(st):
        FZ = np.conj(rfft(A[:, s:s+W], N, axis=1)); eA = (A[:, s:s+W]**2).sum(1); FB = rfft(BB[:, s:s+W+800], N, axis=1)
        for sh in range(-192, 385):
            rr = 192+sh+np.arange(nr); ok = (rr >= 0) & (rr < len(B)); x = irfft((FZ[ok]*FB[rr[ok]]).sum(0), N)[:801][::-1]       # index 400 = delay 0; higher = later in the sound
            far = np.r_[x[:250], x[600:]]; out[sh+192, q] = (x[300:551]-far.mean())/eA[ok].sum(); ref[sh+192, q] = far.std()/eA[ok].sum()
    return st/HOP+W/2/HOP, out, ref
def lines(t, out, ref, parts=None):
    """for each pitch: best (score in spreads, start delay, stretch)"""
    k = np.arange(len(t)) if parts is None else parts; sl = np.arange(-.01, .01001, .0002); R = []
    for p in range(out.shape[0]):
        S = np.zeros((len(sl), 251))
        for i, s in enumerate(sl):
            for q in k: d = int(round(s*t[q]*HOP)); S[i] += np.roll(out[p, q], -d) if abs(d) < 200 else 0
        S = S[:, 50:200]; i, j = np.unravel_index(S.argmax(), S.shape); R.append((p/8-24, S[i, j]/np.sqrt((ref[p, k]**2).sum()), (j+50-100)*10, 1+sl[i], S[i, j]/len(k)))
    return np.array(R)
def show(R, n=10):
    o = np.argsort(-R[:, 1]); u = []
    for i in o:
        if all(abs(R[i, 0]-R[j, 0]) > .6 for j in u): u.append(i)
        if len(u) == n: break
    return "; ".join("%+.3f st down (x%.4f) %.1f spreads, starts %+d ms, %.4f long" % (R[i, 0], 2**(-R[i, 0]/12), R[i, 1], R[i, 2], R[i, 3]) for i in u)+" | median of all pitches %.1f" % np.median(R[:, 1])
if __name__ == "__main__":
    a = np.load(sys.argv[1]).astype(float) if sys.argv[1].endswith("npy") else read(sys.argv[1]); b = shift(read(sys.argv[2]), float(sys.argv[3]), 0, len(a)); f = [float(v) for v in sys.argv[5:7]] or [100., 700.]; t, o, r = table(a, b, *f); np.savez_compressed(sys.argv[4], t=t, o=o, r=r); print(sys.argv[1].split("/")[-1][:20], "with", sys.argv[2].split("/")[-1])
    for nm, k in (("whole", np.arange(len(t))), ("0-100 s", np.flatnonzero(t < 100)), ("100-200 s", np.flatnonzero(t > 100))): print(" ", nm, ":", show(lines(t, o, r, k)), flush=True)
