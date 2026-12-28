"""align.py RETIO RECORD [lo hi window_s] : place of the record in RETIO, window by window, as waves; straight line through the clear ones."""
import sys, numpy as np; from snd import *; from scipy.signal import butter, sosfiltfilt
a = read(sys.argv[1]); b = read(sys.argv[2]); lo, hi, W = [float(v) for v in sys.argv[3:6]] if len(sys.argv) > 5 else (150, 3000, .5)
s = butter(3, [lo, hi], "band", fs=SR, output="sos"); a = sosfiltfilt(s, a); b = sosfiltfilt(s, b); w = int(W*SR); R = int(3*SR); T = []
N = 1 << int(np.ceil(np.log2(2*R+2*w))); bb = np.r_[np.zeros(R), b, np.zeros(2*R+2*w+len(a))]
for c in range(0, len(a)-w, w//2):
    x = a[c:c+w]; y = bb[c:c+2*R+w]
    if (y**2).sum() < 1e-9 or (x**2).sum() < 1e-9: continue
    r = np.fft.irfft(np.conj(np.fft.rfft(x, N))*np.fft.rfft(y, N), N)[:2*R+1]; e = np.cumsum(np.r_[0, y*y]); v = r/np.sqrt((e[w:w+2*R+1]-e[:2*R+1])*(x*x).sum()+1e-9); i = int(np.abs(v).argmax()); far = np.abs(np.arange(len(v))-i) > 100; d = 0.
    if 0 < i < 2*R: q = np.abs(v[i-1:i+2]); d = .5*(q[0]-q[2])/(q[0]-2*q[1]+q[2])
    T.append((c+w/2, i+d-R, v[i], np.abs(v[far]).max()))
T = np.array(T); m = np.median(T[:, 1]); h = np.bincount(((T[:, 1]+R)//4).astype(int)); m = (h.argmax()+.5)*4-R; ok = np.abs(T[:, 1]-m) < 40
for _ in range(6): p = np.polyfit(T[ok, 0], T[ok, 1], 1); ok = np.abs(T[:, 1]-np.polyval(p, T[:, 0])) < 3
near = np.abs(T[:, 1]-np.polyval(p, T[:, 0])); print("%s against %s, %g to %g Hz, windows of %g s: %d; on one line within 2 samples: %d (%.0f%%), chance %.2f | record place = RETIO place %+.3f samples, drift %+.3f per million | same sign %.0f%%; likeness on the line middle %.3f, off it %.3f; scatter about the line %.2f samples" % (sys.argv[1].split("/")[-1][:14], sys.argv[2].split("/")[-1], lo, hi, W, len(T), (near < 2).sum(), 100*(near < 2).mean(), len(T)*4/(2*R), p[1], p[0]*1e6, 100*(T[near < 2, 2] > 0).mean(), np.median(np.abs(T[near < 2, 2])), np.median(np.abs(T[near >= 2, 2])) if (near >= 2).any() else 0, near[near < 3].std()))
n = len(a); q = [((T[:, 0] >= i*n/10) & (T[:, 0] < (i+1)*n/10)) for i in range(10)]; print("  tenths of the sound, share on the line and middle distance:", "  ".join("%.0f%% %+.2f" % (100*(near[k] < 2).mean(), np.median((T[:, 1]-np.polyval(p, T[:, 0]))[k & (near < 3)])) for k in q))
