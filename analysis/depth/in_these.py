"""Follow-up to H: every sound's best place in the files that had a find. Peaks, not only the best. python3 -I in_these.py BANK.npz LIMIT CHANNEL FILE..."""
import sys, subprocess, numpy as np
R = 4000; BP = "highpass=f=250:p=2,highpass=f=250:p=2,lowpass=f=1700:p=2"; b = np.load(sys.argv[1])["bank"]; lim = float(sys.argv[2]); ch = int(sys.argv[3])
def rd(a, x=None): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error"] + a + ["-ar", str(R), "-f", "f32le", "-"], input=x, capture_output=True).stdout, np.float32).astype(float)
T = np.stack([rd(["-f", "s16le", "-ar", "44100", "-ac", "1", "-i", "-", "-af", BP], np.clip(x, -32768, 32767).astype(np.int16).tobytes())[1000:8200] for x in b])
for f in sys.argv[4:]:
    x = rd(["-i", f, "-vn", "-af", f"pan=mono|c0=c{ch}," + BP]); n = T.shape[1]; N = 1 << int(np.ceil(np.log2(len(x) + n))); X = np.fft.rfft(x, N); c = np.r_[0, np.cumsum(x**2)]; e = np.sqrt(np.maximum(c[n:] - c[:-n], 1e-9)); hit = []
    for i, t in enumerate(T):
        for back in (0, 1):
            r = np.abs(np.fft.irfft(X * np.conj(np.fft.rfft(t[::-1] if back else t, N)), N)[:len(e)]) / (e * np.linalg.norm(t))
            for _ in range(5):
                k = int(r.argmax())
                if r[k] < lim: break
                hit.append((round(k / R - .25, 2), i + 1, round(float(r[k]), 2), back)); r[max(0, k-2000):k+2000] = 0
    g = sorted(h for h in hit if not h[3]); print(f.split("/")[-1], "| length %.1f s" % (len(x) / R), "| finds", len(g), "| backwards", sum(h[3] for h in hit), "| different sounds", len({h[1] for h in g})); print("   start, sound, score:", [h[:3] for h in g])
