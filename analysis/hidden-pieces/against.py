"""against.py NAME SIDE RECORD PIECE T0 [window in pieces] : each piece of a soundtrack looked up in the record it was made from. Windows of the given size are compared as waves (150 to 3,000 Hz) with the record up to 0.25 s before and after the same moment (T0 = seconds the soundtrack begins later); how far the best place lies from the even course; and the same with windows cut half a piece off the joins."""
import sys, numpy as np; from sounds import *; from follow import find
from scipy.signal import butter, sosfiltfilt
def look(a, b, c, n, R):
    """likeness and place of a[c:c+n] in b[c-R:c+R+n]"""
    c = c[(c-R > 0) & (c+n+R < min(len(a), len(b)))]; V = np.zeros(len(c)); L = np.zeros(len(c), int); S2 = np.zeros(len(c)); N = 1 << int(np.ceil(np.log2(2*R+2*n)))
    for q in np.array_split(np.arange(len(c)), max(1, len(c)//400)):
        A = np.stack([a[i:i+n] for i in c[q]]); B = np.stack([b[i-R:i+R+n] for i in c[q]]); r = np.fft.irfft(np.conj(np.fft.rfft(A, N))*np.fft.rfft(B, N), N)[:, :2*R+1]; k = np.concatenate([np.zeros((len(q), 1)), np.cumsum(B*B, 1)], 1); e = k[:, n:n+2*R+1]-k[:, :2*R+1]; C = r/np.sqrt(e*(A*A).sum(1)[:, None]+1e-12); i = np.abs(C).argmax(1); V[q] = C[np.arange(len(q)), i]; L[q] = i-R; far = np.abs(np.arange(2*R+1)[None]-i[:, None]) > 60; S2[q] = np.where(far, np.abs(C), 0).max(1)
    return c, V, L, S2
if __name__ == "__main__":
    f, ch, sr, _ = find(sys.argv[1]); P_ = float(sys.argv[4]); T0 = float(sys.argv[5]); w = float(sys.argv[6]) if len(sys.argv) > 6 else .8; so = butter(3, [150, 3000], "band", fs=44100, output="sos"); a = sosfiltfilt(so, read(f, 0, 600, ch, 44100)[int(sys.argv[2])].astype(float)); b = sosfiltfilt(so, read(sys.argv[3], 0, 600, 1, 44100)[0].astype(float)); d = int(T0*44100); b = np.r_[np.zeros(max(0, d)), b[max(0, -d):]]; R = 11025; print("windows of %.1f pieces" % w)
    for ph in np.arange(8)/8:
        c = np.round((np.arange(8, len(a)//P_-8)+ph)*P_).astype(int); c, V, L, S2 = look(a, b, c, int(w*P_), R); g = np.abs(V) > S2+.12; print("  windows begin at %.3f of a piece: likeness middle %.3f (sign + in %.0f%%), clear %.0f%%; place of the clear ones: 5, 25, 50, 75, 95%%: %s samples" % (ph, np.median(np.abs(V)), 100*(V[g] > 0).mean(), 100*g.mean(), np.percentile(L[g], [5, 25, 50, 75, 95]).astype(int) if g.any() else "-"), flush=True)
        if ph == 0: np.savez("SCRATCH/hidden-pieces/against.npz", c=c, V=V, L=L, S2=S2)
