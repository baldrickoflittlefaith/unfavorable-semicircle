"""sound.py OUT FILE ...: the 5,000 values a second of each BRINE sound, at the best of 40 starting places (after analysis/brine-program/read.py). left - 0.594 x right in all, which cancels the second recording. Saves OUT/N.npy in the loudness of the video, times 1,000, so that one scale serves all videos."""
import sys, re, pathlib, subprocess, numpy as np, scipy.fft as sf
O = pathlib.Path(sys.argv[1]); O.mkdir(exist_ok=True, parents=True); ku = lambda v: ((v-v.mean())**4).mean()/v.var()**2
for f in sys.argv[2:]:
    a = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype("f8")
    n = int(re.search(r"BRINE (\d+)", f)[1]); x = a[:, 0]-.594*a[:, 1]; m = 181*44100; x = np.pad(x, (0, max(0, m-len(x))))[:m]
    F = sf.rfft(x); N = 181*5000; K = N//2; at = lambda p: sf.irfft(F[:K+1]*np.exp(2j*np.pi*np.arange(K+1)*p/N), N); ks = [ku(at(p/40)[2000:890000]) for p in range(40)]; p = int(np.argmin(ks)); v = at(p/40)
    np.save(O/f"{n}.npy", (v*1000).astype("f4")); print(n, "start", p, "of 40, kurtosis", round(min(ks), 3), "worst", round(max(ks), 3), flush=True)
