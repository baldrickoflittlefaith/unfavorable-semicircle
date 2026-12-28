"""edge.py VDIR: the band edge of SLIM's right side, from stretches without cutting. Clock test in CHECKS.txt. Writes nothing; prints level (dB) by 5 Hz."""
import sys, subprocess, numpy as np; sys.argv += ["."]*(len(sys.argv) < 2); sys.path.insert(0, __file__.rsplit("/", 1)[0]+"/../locus-values"); from read import A as SRC
def raw(nm, sr=4410): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(next(SRC.glob(f"♐{nm}-*.webm"))), "-map", "0:a:0", "-af", "pan=mono|c0=c1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype("f8")*128
if __name__ == "__main__":
    sr = 4410
    for nm in ("SLIM 0", "SLIM 1"):
        x = raw(nm); bad = np.abs(x) > 122; k = np.flatnonzero(np.diff(np.r_[1, bad.astype(int), 1])); 
        for lo, name in ((400, "at least 0.09 s"), (900, "0.2 s"), (3000, "0.7 s")):
            P = np.zeros(4097); c = 0
            for a, b in zip(k[:-1], k[1:]):
                if bad[a] or b-a < lo+20: continue
                s = x[a+10:b-10]; s = s-np.linspace(s[:5].mean(), s[-5:].mean(), len(s)); w = np.hanning(min(len(s), 8192)); s = s[:8192]; P += np.abs(np.fft.rfft(s*w, 8192))**2/(w**2).sum(); c += 1
            f = np.fft.rfftfreq(8192, 1/sr); print(nm, "uncut stretches of", name, c, ":", " ".join("%d:%.0f" % (h, 10*np.log10(P[(f >= h) & (f < h+10)].mean()/max(c, 1)+1e-9)) for h in range(0, 600, 10)))
