"""coordinator_check.py : written apart. Is there voice-like sound in CREM after 37.7 s? Loudness in 20 ms steps against the true pauses, and pitch: highest autocorrelation at 70 to 350 Hz in 40 ms, compared with the
line parts (1.2 to 34 s) and with noise of the same spectrum (phases drawn at random, seed 1)."""
import numpy as np, subprocess, glob
f = glob.glob("**/*CREM-*.webm", recursive=True); f = [g for g in f if "RESQEN" not in g and "wiki" not in g][0]; R = 16000
x = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-ac","1","-ar",str(R),"-t","45","-f","f32le","-"],capture_output=True).stdout, np.float32).astype(float)
def meas(x):
    t, l, c = [], [], []
    for i in range(0, len(x)-960, 320):
        p = x[i:i+960]-x[i:i+960].mean(); t.append((i+480)/R); l.append(10*np.log10((p**2).mean()+1e-12)); a = p[:640]
        c.append(max((a[:640-k]@p[k:640])/np.sqrt((a[:640-k]@a[:640-k])*(p[k:640]@p[k:640])+1e-12) for k in range(46, 229)))
    return map(np.array, (t, l, c))
t, l, c = meas(x); q = np.percentile(l[(t > 1.3) & (t < 40.8)], 10); print("pause level %.1f dB" % q)
r = np.random.default_rng(1); s = x[int(1.3*R):int(40.8*R)]; F = np.fft.rfft(s); n = np.fft.irfft(np.abs(F)*np.exp(2j*np.pi*r.random(len(F))), len(s)); tn, ln, cn = meas(n)
lim = np.percentile(cn, 95); print("pitch limit from the noise (95%%): %.2f" % lim)
for a, b in ((1.3, 34), (34, 37.7), (37.7, 39.7), (39.7, 40.7), (40.9, 44)):
    k = (t >= a) & (t < b); L = k & (l > q+6); print("%.1f to %.1f s: loud %.2f s of %.2f; of the loud steps with pitch %.0f%%; loudest %.0f dB over the pauses" % (a, b, L.sum()*.02, b-a, 100*(c[L] > lim).mean() if L.any() else 0, l[k].max()-q))
