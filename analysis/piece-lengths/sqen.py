"""sqen.py [WORK SPEECH.npy] : SQEN and RESQEN. (1) the exact rate of the dips; (2) their shape; (3) does the sound just after a dip repeat the sound just before it, as raising the pitch does? For every eighth of the piece, best likeness of 400 samples with 80 to 1,400 samples earlier.
Controls: SQEN itself raised by SoundTouch's 1.7 rule by 2.05 semitones (3,839.4 samples), and lowered by SoX's rule to 0.8043 (3,839.4)."""
import sys, os, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H+"/../hidden-pieces"]; from sounds import read; import laid, rules
from scipy.signal import butter, sosfiltfilt, resample_poly
R = H+"/../../one-offs/second-channel/"; fs = 44100
def loud(x, h=32): m = len(x)//h; e = sosfiltfilt(butter(3, [200, 9000], "band", fs=fs, output="sos"), x)**2; v = np.log(e[:m*h].reshape(m, h).mean(1)+1e-3*e.mean()); w = int(.15*fs/h)|1; return v-np.convolve(np.pad(v, w//2, "edge"), np.ones(w)/w, "valid")
def rate(x, P0, h=32):
    v = loud(x, h); t = (np.arange(len(v))+.5)*h; T = np.arange(P0-12, P0+12, .02); f = lambda v, t: sum(np.abs(np.exp(-2j*np.pi*q*np.outer(1/T, t))@v)**2 for q in (1, 2, 3, 4)); n = 12; B = np.array([[np.exp(-2j*np.pi*q*np.outer(1/T, tt))@vv for q in (1, 2, 3, 4)] for vv, tt in zip(np.array_split(v, n), np.array_split(t, n))]); S = (np.abs(B.sum(0))**2).sum(0); P = T[S.argmax()]
    J = [T[(np.abs(B.sum(0)-B[i])**2).sum(0).argmax()] for i in range(n)]; return P, np.std(J)*(n-1)**.5, S.max()/np.median(S)
def study(n, x, P0):
    P, e, z = rate(x, P0); v = loud(x, 16); t = (np.arange(len(v))+.5)*16; b = ((t/P) % 1*120).astype(int); m = np.bincount(b, v)/np.bincount(b)*4.343; d = m.argmin(); m = np.roll(m, 60-d); m -= np.median(m); hw = (m < m.min()/2).sum()*P/120
    y = sosfiltfilt(butter(3, [100, 9000], "band", fs=fs, output="sos"), x); K = int(len(x)/P)-2; o = []
    for ph in range(16):
        q = []
        for k in range(1, K):
            i = int((k+(d+.5)/120+ph/16)*P)+200; a = y[i:i+400]; s = y[i-1400:i-80+400]
            if len(a) < 400 or len(s) < 1720 or a.std() < 1e-4: continue
            c = np.correlate(s, a, "valid"); g = np.r_[0, np.cumsum(s*s)]; q.append((c/np.sqrt((g[400:]-g[:-400])*(a@a)+1e-12)).max())
        o.append(np.median(q))
    print("%-34s length %.2f +- %.2f samples (%.4f a second), strength %.0f | dip %.1f dB, half depth %.0f samples wide | best likeness with 2 to 32 ms before, by sixteenths from the dip: %s" % (n, P, e, fs/P, z, m.min(), hw, " ".join("%.2f" % q for q in o))); print("      loudness round the dip, dB, every 1/120 piece (32 samples):", " ".join("%.1f" % q for q in m[42:79]), flush=True)
if __name__ == "__main__":
    a = read(R+"SQEN.mp4", 0, 60, 1, fs)[0].astype(float); c = read(R+"RESQEN-GG5xjCIIaEE.webm", 0, 60, 1, fs)[0].astype(float); study("SQEN (MP4)", a, 3839.5); study("RESQEN (WebM)", c, 3839.5)
    p = 2**(2.05/12); r = rules.st(fs, 1/p); y = laid.stretch(a, p, "1.7", *r)[0][0]; y = np.interp(np.arange(int(len(y)/p)-1)*p, np.arange(len(y)), y); study("control: raised 2.05, SoundTouch", y, r[0]/p)
    p = .8043; r = rules.sox(fs, 1/p); y = laid.stretch(a, p, "sox", *r)[0][0]; y = np.interp(np.arange(int(len(y)/p)-1)*p, np.arange(len(y)), y); study("control: lowered to 0.8043, SoX", y, r[0]/p)
