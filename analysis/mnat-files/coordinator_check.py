"""coordinator_check.py VIDEO JFXWEBKIT.DLL : written apart. The right side of BRILL 49999 as bytes of the library, 5,000 a second.
The report's lines say: byte = 16,362,787 + 5000 t (0:00 to 3:21), 15,963,296 + 5000 t (4:40 to 9:08), 22,377,975 - 5000 t (15:03 to 16:34). Pieces of 5 s at 7, 24, 41 s ... (not the places used before). Each is laid on 20,000 places on either side of the foretold one. Where is the best place, and how does it compare with the best place elsewhere? Also with the same file at a constant 1,000,000 bytes off."""
import subprocess, sys, numpy as np
from scipy.signal import butter, sosfiltfilt
from scipy.fft import rfft, irfft
F = np.fromfile(sys.argv[2], "u1").astype(float); R = 5000; W = 20000; T = 5
def side(t): x = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(t),"-t",str(T+1),"-i",sys.argv[1],"-ac","2","-ar","50000","-f","f32le","-"],capture_output=True).stdout,"<f4").reshape(-1,2)[:,1].astype(float); return sosfiltfilt(butter(4,(200,2200),"band",fs=50000,output="sos"),x)[::10][:T*R]
def fit(x, b0):
    g = sosfiltfilt(butter(4,(200,2200),"band",fs=R,output="sos"), F[b0-W-200:b0+W+len(x)+200])[200:-200]; n = 1 << 17
    c = irfft(rfft(g, n)*np.conj(rfft(x, n)), n)[:2*W+1]; q = np.r_[0, np.cumsum(g**2)]; return c/np.sqrt(np.maximum(q[len(x):len(x)+2*W+1]-q[:2*W+1], 1)*(x@x))
for name, a, b, c0, s in (("forwards", 0, 201, 16362787, 1), ("forwards", 280, 548, 15963296, 1), ("backwards", 903, 994, 22377975, -1)):
    P = [t for t in range(7, 1300, 17) if a <= t and t+T+1 <= b]; r = []; off = []
    for t in P:
        x = side(t); x = x if s > 0 else x[::-1]; c = [np.abs(fit(x, c0+s*R*t-(0 if s > 0 else len(x))+d)) for d in (0, 1000000)]
        k = int(c[0].argmax()); far = np.delete(c[0], slice(max(0, k-5), k+6)).max(); r.append((k-W, c[0][k], far)); off.append(c[1].max())
    ok = [abs(k) <= 3 for k, _, _ in r]; print("%s from %d s: %d of %d pieces have their best of 40,001 places within 3 bytes of the foretold one; places %s; likeness there %s; best elsewhere %s; 1,000,000 bytes off at most %.2f" % (name, a, sum(ok), len(P), [k for k, _, _ in r], " ".join("%.2f" % v for _, v, _ in r), " ".join("%.2f" % v for _, _, v in r), max(off)))
