"""second.py VIDEO FILE... : second check, sharing no code with the others, straight from the video. The time stamp certificate in each FILE (found by its own standard beginning, 943 bytes) is turned into a wave of 4,419.19 values a second and laid on every sample of 3,190 to 3,199 s by correlation.
Said beforehand: the right certificate gives over 0.95 at one place, near 3,198.08 s (3,197.955 s + 432 + 121 values); its last 260 bytes, the key, alone over 0.9; the same bytes backwards, and other files' certificates in the key, under 0.4."""
import sys, subprocess, numpy as np
from scipy.signal import oaconvolve
FS = 44100; R = 4419.19; T = 3190
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(T), "-t", "9", "-i", sys.argv[1], "-map", "0:a:0", "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype("f8")
def wave(b): n = int(len(b)*FS/R); t = np.arange(n)*R/FS; return np.array([np.dot(np.sinc(q-np.arange(max(0, int(q)-30), min(len(b), int(q)+31))), b[max(0, int(q)-30):int(q)+31]) for q in t])
def lay(b):
    w = wave(np.clip(b, 0, 255)-128.); w = np.clip(w, -128, 127); w = w-w.mean(); n = len(w); c = np.r_[0, np.cumsum(x)]; c2 = np.r_[0, np.cumsum(x*x)]; v = (c2[n:]-c2[:-n])-(c[n:]-c[:-n])**2/n; r = oaconvolve(x, w[::-1], "valid")/np.sqrt(np.maximum(v, 1e-3*n)*(w@w)); i = int(r.argmax()); a = r[i]; r[max(0, i-200):i+200] = 0; return f"{a:.3f} at {T+i/FS:.4f} s (next place {r.max():.3f})"
for f in sys.argv[2:]:
    d = open(f, "rb").read(); i = d.rfind(b"Microsoft Time-Stamp PCA0\x1e\x17\r"); i = d.rfind(b"\xa0\x03\x02\x01\x02\x02", 0, i); c = np.frombuffer(d[i-4:i-4+943], "u1").astype(float); k = c[400:660]
    print(f.split("/")[-1], "| certificate", lay(c), "| key and its surroundings, 260 bytes", lay(k), "| backwards", lay(k[::-1]), flush=True)
