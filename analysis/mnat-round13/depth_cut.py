"""Test 13 of CHECKS.txt: was DEPTH's recording cut off at 506 Hz? nice PY -B analysis/mnat-round13/depth_cut.py > analysis/mnat-round13/depth_cut.txt   (from the project folder)"""
import subprocess, numpy as np; from scipy.signal import welch, butter, sosfiltfilt
SR = 44100
def dec(f, a=0, t=230): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(a), "-t", str(t), "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, "<f4").astype(float)
def aac(x): b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "pipe:0", "-ac", "2", "-c:a", "aac", "-b:a", "96k", "-f", "adts", "pipe:1"], input=x.astype("<f4").tobytes(), capture_output=True).stdout; return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "aac", "-i", "pipe:0", "-af", "pan=mono|c0=c0", "-f", "f32le", "pipe:1"], input=b, capture_output=True).stdout, "<f4").astype(float)
E = 506 * 2 ** (np.arange(-8, 10) / 3)
def bands(x): f, p = welch(x, SR, nperseg=16384); return np.array([10 * np.log10(p[(f >= a) & (f < b)].mean() + 1e-20) for a, b in zip(E, E[1:])])
def voiced(x, lo, hi, r=11025):
    "likeness of the band with itself one voice period (from the band under 400 Hz) later, loud pieces of 40 ms, against the same pieces taken with a period of another piece"
    from scipy.signal import resample_poly; y = resample_poly(x, 1, 4); b = sosfiltfilt(butter(6, [70, 400], "band", fs=r, output="sos"), y); h = sosfiltfilt(butter(6, [lo, hi], "band", fs=r, output="sos"), y); n = 441; o = []; per = []
    e = np.array([(b[i:i + n] ** 2).mean() for i in range(0, len(b) - 2 * n, n)]); k = np.flatnonzero(e > np.quantile(e, .7)) * n
    for i in k: c = [np.corrcoef(b[i:i + n], b[i + d:i + d + n])[0, 1] for d in range(r // 250, r // 75)]; per.append(r // 250 + int(np.argmax(c)))
    f = lambda P: np.median([np.corrcoef(h[i:i + n], h[i + d:i + d + n])[0, 1] for i, d in zip(k, P)]); rng = np.random.default_rng(1); return f(per), np.quantile([f(rng.permutation(per)) for _ in range(50)], .98)
J = "one-offs/twitter/depth-joined/DEPTH concat-EZjXKBDxSE0.mp4"; T = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/♐574016.mp4"; V = "one-offs/second-channel/CREM-XCDr5WjuMbw.webm"
s = dec(V, 0, 60); cut = sosfiltfilt(butter(12, 506, fs=SR, output="sos"), s)
for lab, x in (("DEPTH joined", dec(J)), ("574016", dec(T, 0, 60)), ("CREM, voice, stored again", aac(s)), ("CREM cut at 506 Hz, stored again", aac(cut)), ("CREM cut at 506 Hz, weak hiss, stored again", aac(cut + np.random.default_rng(2).normal(size=len(cut)) * cut.std() * .003))):
    b = bands(x); fall = b[:-1] - b[1:]; i = 7; print(f"{lab}: level by thirds of an octave from {E[0]:.0f} Hz:", " ".join(f"{v-b.max():.0f}" for v in b)); print(f"      fall over 506 Hz {b[i]-b[i+1]:.1f} dB, over two thirds {b[i]-b[i+2]:.1f}; steepest anywhere {fall[3:].max():.1f} above {E[1:][3+fall[3:].argmax()]:.0f} Hz"); print("      likeness with the voice's period, 600 to 1,000 Hz: %.2f (other periods at most %.2f); 1,000 to 1,500 Hz: %.2f (%.2f)" % (*voiced(x, 600, 1000), *voiced(x, 1000, 1500)))
