"""read.py OUT_DIR SOUND ...: the 5,000 values a second of each sound, at the best of 40 starting places, left - 0.594 x right, which cancels the recording laid over the file (analysis/depth-bytes). Saves NAME.npy (900,000 values, zero mean, unit spread, value 0 = the first loud one is NOT assumed: the grid starts at time 0) """
import sys, pathlib, subprocess, numpy as np, scipy.fft as sf
O = pathlib.Path(sys.argv[1]); O.mkdir(exist_ok=True, parents=True)
for f in sys.argv[2:]:
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype("f8")
    x = a[:, 0]-.594*a[:, 1]; n = 7938000+44100; x = np.pad(x, (0, max(0, n-len(x))))[:n]        # 180 s and one more
    F = sf.rfft(x); N = 181*5000; K = N//2; ku = lambda v: ((v-v.mean())**4).mean()/v.var()**2
    def at(p): return sf.irfft(F[:K+1]*np.exp(2j*np.pi*np.arange(K+1)*p/N), N)                                          # exact resampling, start moved by p values
    ks = [ku(at(p/40)[2000:890000]) for p in range(40)]; p = int(np.argmin(ks)); v = at(p/40); e = np.flatnonzero(abs(v) > .3*v[:890000].std())
    P = np.abs(F)**2; band = [round(float(10*np.log10(P[181*h:181*(h+20)].mean()/P[181*1000:181*1500].mean())), 1) for h in (0, 20, 60, 200, 2000, 2200, 2300, 2350, 2400, 2430, 2460, 2480, 2500)]
    nm = pathlib.Path(f).stem.split("-")[0].replace(" ", "_") if "tomasf" not in f else "WAV_0"; np.save(O/(nm+".npy"), (v/v[:890000].std()).astype("f4"))
    print(nm, "start", p, "kurtosis", round(min(ks), 3), "worst", round(max(ks), 3), "sides", a.std(0).round(4).tolist(), "loud", int(e[0]), int(e[-1]), "band dB at 0,20,60,200,2000,2200,2300,2350,2400,2430,2460,2480,2500 Hz", band, flush=True)
