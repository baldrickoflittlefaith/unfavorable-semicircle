"""sound.py REST.npy FROM SECONDS OUT.mp3 : a stretch of the remainder, highest value -14 dB, soft ends."""
import sys, subprocess, numpy as np; from snd import *
x = np.load(sys.argv[1]).astype(float); a, d = float(sys.argv[2]), float(sys.argv[3]); x = x[int(a*SR):int((a+d)*SR)]; n = SR//2; e = np.ones(len(x)); e[:n] = np.linspace(0, 1, n); e[-n:] = np.linspace(1, 0, n); x = x*e; x *= 10**(-14/20)/np.abs(x).max()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-map_metadata", "-1", "-c:a", "libmp3lame", "-b:a", "128k", sys.argv[4]], input=x.astype("<f4").tobytes(), check=True); print("highest value after coding %.1f dB" % (20*np.log10(np.abs(read(sys.argv[4])).max())))
