"""second.py: second route for SLIM's right side, without a decoder and without the reading at 285 places. Marks in CHECKS.txt. Reads the MP4 copies at 22,800 places a second (80 a value)."""
import subprocess, pathlib, numpy as np; from scipy.optimize import curve_fit
P = pathlib.Path(__file__).resolve().parents[2]/"viewer/mp4/series"; N = 80
for n in (1, 0):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(P/f"slim-{n}.mp4"), "-map", "0:a:0", "-af", "pan=mono|c0=c1", "-ar", str(285*N), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype("f8")*128; T = 4*N; o = []
    for k in range(0, len(x)-8*T, 8*T):   # the tone: height of its top, and the share of time cut off at the floor
        s = x[k:k+8*T]; top = np.median(s.reshape(8, T).max(1)); f = (s < -122).mean()
        if 0 < top < 20 and .2 < f < .45 and s.reshape(8, T).max(1).std() < 1.5: a = np.cos(np.pi*(1-f)); A = (top+122)/(1-a); o.append((top-A, A))
    o = np.median(o, 0); print(f"SLIM {n}: tone from {'its top and its time under -122'}: middle %.1f, size %.1f (VOX -82.5 and 90.9, IMA -68 and 120)" % tuple(o))
    m = x[:len(x)//T*T].reshape(-1, T).mean(1); r = np.ptp(x[:len(x)//T*T].reshape(-1, T), axis=1); q = []; b = []
    flat = (r < 5) & (m < 118); e = np.diff(np.r_[0, flat.astype(int), 0])
    for i, j in zip(np.flatnonzero(e == 1), np.flatnonzero(e == -1)):
        if j-i < 50: continue
        i0 = i-5; y = m[i0:i0+20]; t = np.arange(20)*4.   # starts before the calm part, where the step is still large
        u = m[i0:i0+50]; late = np.polyfit(np.arange(20, 50)*4., u[20:], 1); d = np.polyval(late, t)-y; w = d[1:12]
        if (w < .8).any() or w[0] < 3: continue
        q.append(np.exp(np.polyfit(t[1:12], np.log(w), 1)[0])); b.append(late[0])
    print("   %d ramps: shrinking by %.3f a value (middle; half of them %.3f to %.3f), VOX 0.909; later rise %.3f a value" % (len(q), np.median(q), *np.percentile(q, [25, 75]), np.median(b)))
