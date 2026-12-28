"""mirror.py TEMPFOLDER : LONE. Is the line at 2 x 1,294 a clock, or a tone and noise cut off together? c(d) = agreement of the wave at 1,294+d with the wave at 1,294-d (0 to 1; chance shown), bands of d.
OURS: noise from 300 to 1,700 Hz and a tone of 1,294 Hz, added, made too loud and cut off, saved as Vorbis; and values at 2,588 a second joined smoothly."""
import sys, subprocess, pathlib, numpy as np
from scipy.signal import butter, sosfilt
from values import load
T = pathlib.Path(sys.argv[1]); sr = 44100
def mirror(x, f0, N=44100):
    w = np.hanning(N); X = np.array([np.fft.rfft(x[i:i+N]*w)*np.exp(-2j*np.pi*0) for i in range(0, len(x)-N+1, N)]); k = round(f0*N/sr); o = []
    for a, b in ((3, 20), (20, 60), (60, 150), (150, 300), (300, 500), (500, 900)):
        d = np.arange(a, b)*N//sr; p = X[:, k+d]*X[:, k-d]; ph = np.exp(2j*np.pi*0); n = np.sqrt((np.abs(X[:, k+d])**2).mean()*(np.abs(X[:, k-d])**2).mean()); o.append((a, b, abs(p.mean())/n, 1/np.sqrt(p.size)))
    return " ".join("%d-%d Hz %.2f (%.2f)" % q for q in o)
def vorbis(z):
    (T/"ours.f32").write_bytes(z.astype("<f4").tobytes()); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", str(T/"ours.f32"), "-c:a", "libvorbis", "-b:a", "96k", str(T/"ours.ogg")], check=True); return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(T/"ours.ogg"), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
if __name__ == "__main__":
    x, _ = load("LONE", "one", 17, 16); print("LONE 17 to 33 s:", mirror(x, 1294)); x, _ = load("LONE", "one", 52, 20); print("LONE 52 to 72 s:", mirror(x, 1294)); print("   the same round 1,250 Hz:", mirror(x, 1250))
    g = np.random.default_rng(2); n = sr*20; t = np.arange(n)/sr; z = sosfilt(butter(6, (300, 1700), "bandpass", fs=sr, output="sos"), g.normal(size=n)); z /= z.std()
    for loud in (0., 1., 3.): y = z+1.4*np.sin(2*np.pi*1294*t); y = np.clip(y*loud, -1, 1)*.6 if loud else y*.15; print(f"OURS noise and tone, {'cut off, gain %g' % loud if loud else 'not cut off'}:", mirror(vorbis(y), 1294))
    v = g.integers(-128, 128, 60000)/160.; u = t*2588; i = u.astype(int); y = sum(v[np.clip(i+d, 0, 59999)]*np.sinc(.9545*(u-i-d))*np.cos(np.pi*np.clip((u-i-d)/34, -.5, .5))**2 for d in range(-15, 17)); print("OURS joined values, 2,588 a second, cut off:", mirror(vorbis(np.clip(2*y, -1, 1)), 1294))
