"""Written separately from common.py (no graphics card, no equaliser). Pieces of ⊕BROTHER 2 between 2:28 and 3:00, sped up by many factors and laid along CRIMP's left side as plain waves;
the same for a true case, CLEAN 0 (16.005 times). Also the strongest pitches of both sounds. PY -B lead_check.py > lead_check.txt"""
import glob, subprocess, numpy as np
from scipy.signal import fftconvolve, resample, welch
R = 44100
def rd(g, c=0): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", glob.glob(g)[0], "-map", "0:a:0", "-af", f"pan=mono|c0=c{c}", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
def slide(y, p): p = p-p.mean(); n = len(p); s = np.r_[0, y.cumsum()]; q = np.r_[0, (y*y).cumsum()]; v = q[n:]-q[:-n]-(s[n:]-s[:-n])**2/n; r = fftconvolve(y, p[::-1], "valid"); e = v > .05*np.median(v[v > 1e-6]); return np.where(e, r/np.sqrt(np.maximum(v, 1e-9)*(p@p)), 0)
def band(x, lo, hi): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/R); F[(f < lo) | (f > hi)] = 0; return np.fft.irfft(F, len(x))
def run(name, slow, fast, times, d, speeds, lo, hi):
    print(name)
    for t in times:
        s = band(slow[int((t-.2)*R):int((t+d+.2)*R)], lo, hi)[int(.2*R):int((.2+d)*R)]; top = []
        for q in speeds:
            p = resample(s, int(round(len(s)/q))); y = band(fast, lo*q, min(hi*q, 17500)) if (round(q, 6) not in C) else C[round(q, 6)]; C[round(q, 6)] = y; r = slide(y, p); b = slide(y, p[::-1]); top.append((max(abs(r).max(), abs(b).max()), q))
        top.sort(reverse=True); print("  piece at %7.2f s: best %.2f at %.3f times, next speeds %s" % (t, *top[0], ", ".join("%.2f at %.3f" % z for z in top[1:4])), flush=True)
B, K = rd("stabilitory-newing-BROTHER/* BROTHER 2-*.webm"), rd("one-offs/second-channel/*CRIMP-*.webm"); K1 = np.concatenate([K[int(a*R):int(b*R)] for a, b in ((.7, 6), (28, 33.2), (42.3, 46), (60, 62))])
for n, x in (("⊕BROTHER 2, 2:20 to 3:00", B[140*R:180*R]), ("CRIMP, the parts used", K1)): f, p = welch(x, R, nperseg=8192); m = f > 800; p = p*f; i = [j for j in range(2, len(p)-2) if m[j] and p[j] == p[max(0, j-25):j+26].max()]; print(n, "strongest pitches above 800 Hz:", ", ".join("%.0f Hz" % f[j] for j in sorted(i, key=lambda j: -p[j])[:6]))
C = {}; c = rd("archive-org/unfavorablesemicircle_201912/youtube2/*CLEAN 0-*.webm"); run("CLEAN 0, known: 42 s stretch against the 2.65 s one, 16.005 times", c, c[int(2.6*R):int(5.4*R)], (45, 60, 75), .4, np.exp(np.arange(np.log(15.5), np.log(16.5), .0015)), 50, 1090)
C = {}; run("⊕BROTHER 2 against CRIMP, 5.8 to 6.7 times (the ratio of the two strong pitches is inside)", B, K1, (149, 155.2, 156.5, 158, 160.9, 163, 166, 175.5), .3, np.exp(np.arange(np.log(5.8), np.log(6.7), .0015)), 100, 2300)
