"""A look at the four 'possible' finds in BRINE: with the sound laid on its best place, how well does each quarter second agree? A copy agrees all along; a look-alike word only where it is loud.
python3 -I brine_look.py BANK.npz"""
import sys, subprocess, glob, numpy as np
R = 4000; BP = "highpass=f=250:p=2,highpass=f=250:p=2,lowpass=f=1700:p=2"; b = np.load(sys.argv[1])["bank"]
def rd(a, x=None): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error"] + a + ["-ar", str(R), "-f", "f32le", "-"], input=x, capture_output=True).stdout, np.float32).astype(float)
Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; T4 = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/"
for f, ch, s in ((Y+"160096", 1, 82), (Y+"953125", 1, 68), (Y+"260265", 1, 60), (Y+"260265", 1, 50), (Y+"254167", 1, 54), (T4+"♐574016", 0, 36), (T4+"♐574016", 0, 94), (T4+"♐574016", 0, 73)):
    p = glob.glob(f + "*")[0]; x = rd(["-i", p, "-vn", "-af", f"pan=mono|c0=c{ch}," + BP]); t = rd(["-f", "s16le", "-ar", "44100", "-ac", "1", "-i", "-", "-af", BP], np.clip(b[s-1], -32768, 32767).astype(np.int16).tobytes())[1000:8200]
    n = len(t); N = 1 << int(np.ceil(np.log2(len(x)+n))); c = np.r_[0, np.cumsum(x**2)]; r = np.fft.irfft(np.fft.rfft(x, N) * np.conj(np.fft.rfft(t, N)), N)[:len(x)-n] / (np.sqrt(c[n:len(x)] - c[:len(x)-n] + 1e-9) * np.linalg.norm(t)); k = int(np.abs(r).argmax()); u = x[k:k+n]; w = 1000
    print(p.split("/")[-1], "sound", s, "at %.2f s, whole %.2f" % (k / R - .25, r[k]), "| by quarter second:", [round(float((u[i:i+w] @ t[i:i+w]) / (np.linalg.norm(u[i:i+w]) * np.linalg.norm(t[i:i+w]) + 1e-9)), 2) for i in range(0, n - w + 1, w)], "| loudness of the sound there:", [int(1000 * np.sqrt((t[i:i+w]**2).mean())) for i in range(0, n - w + 1, w)])
