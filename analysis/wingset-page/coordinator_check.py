"""coordinator_check.py : written apart. 1) Do WINGSET's pauses keep one beat of 1.911 s to the end? 2) Are there line pairs 215 Hz on either side of multiples of 2,400 Hz while the tone sounds (0:46 to 1:01)?
1: loudness at 300 to 3,000 Hz in 20 ms steps; its slow part removed; folded at every beat from 1.5 to 2.4 s, for three parts of the sound. The score is the spread of the folded loudness against that of the unfolded.
2: average spectrum of the tone passage, 1 Hz steps; height of the lines at k*2400 +- f (f = the tone, measured) over the median within 60 Hz. Control: the same at multiples of 2,100 to 2,700 Hz."""
import numpy as np, subprocess, glob
from scipy.signal import butter, sosfiltfilt, welch
f = [g for g in glob.glob("one-offs/second-channel/*WINGSET*") if g.endswith((".webm", ".mp4", ".mkv"))][0]; R = 44100
x = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-ac","1","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout, np.float32).astype(float); print("%.2f s" % (len(x)/R))
b = sosfiltfilt(butter(4, (300, 3000), "band", fs=R, output="sos"), x); n = R//50; l = np.log10(np.sqrt((b[:len(b)//n*n].reshape(-1, n)**2).mean(1))+1e-5); l = l-np.convolve(np.pad(l, 100, "edge"), np.ones(201)/201, "valid"); t = (np.arange(len(l))+.5)/50; B = np.arange(1.5, 2.4, .001)
def fold(k, p): i = ((t[k] % p)/p*24).astype(int); s = np.bincount(i, l[k], 24)/np.maximum(np.bincount(i, minlength=24), 1); return s.var()/l[k].var()
for a, e in ((2, 46), (75, 122), (122, len(x)/R), (0, len(x)/R)):
    k = (t >= a) & (t < e); s = np.array([fold(k, p) for p in B]); print("%.0f to %.0f s: best beat %.3f s, score %.3f; at 1.911: %.3f; median of all beats %.3f; beats doing better than 1.911 (more than 0.03 s away): %d of %d" % (a, e, B[s.argmax()], s.max(), fold(k, 1.911), np.median(s), (s[np.abs(B-1.911) > .03] > max(fold(k, p) for p in np.arange(1.896, 1.927, .001))).sum(), (np.abs(B-1.911) > .03).sum()))
F, S = welch(x[int(46.5*R):int(60.5*R)], R, nperseg=R, noverlap=R*3//4); S = 10*np.log10(S+1e-16); f0 = 150+S[150:300].argmax(); print("tone", f0, "Hz")
def lines(m): return np.array([S[k*m+s*f0-2:k*m+s*f0+3].max()-np.median(S[k*m+s*f0-60:k*m+s*f0+61]) for k in range(1, 5) for s in (-1, 1)])
print("2400: heights over the surroundings, dB:", np.round(lines(2400), 1)); c = {m: np.median(lines(m)) for m in range(2100, 2701, 5) if m != 2400}; print("median at 2400: %.1f dB; other multiples: median %.1f, highest %.1f at %d" % (np.median(lines(2400)), np.median(list(c.values())), max(c.values()), max(c, key=c.get)))
# added after the first run: the noise hid the lines, so only the quietest moments of the tone passage are used
w = 6000; P = np.arange(int(46.2*R), int(61*R)-w, 1000); hp = sosfiltfilt(butter(4, 1000, "high", fs=R, output="sos"), x); q = np.array([(hp[p:p+w]**2).mean() for p in P]); keep = P[q < np.quantile(q, .15)]; W = np.hanning(w)
S = np.mean([np.abs(np.fft.rfft(x[p:p+w]*W, 65536))**2 for p in keep], 0); S = 10*np.log10(S+1e-16); hz = R/65536
def at(v, half=6): i = int(v/hz); h = int(half/hz); m = int(100/hz); return S[i-h:i+h+1].max()-np.median(S[i-m:i+m+1])
def med(m): return np.median([at(k*m+s*214.8) for k in range(1, 5) for s in (-1, 1)])
c = {m: med(m) for m in range(2000, 2801, 7) if abs(m-2400) > 10}; print("quiet moments only (%d windows): heights at 2400*k -+ 215:" % len(keep), " ".join("%.0f:%.1f" % (k*2400+s*214.8, at(k*2400+s*214.8)) for k in range(1, 5) for s in (-1, 1)), "| median %.1f dB; %d other multiples: median %.1f, highest %.1f" % (med(2400), len(c), np.median(list(c.values())), max(c.values())))
