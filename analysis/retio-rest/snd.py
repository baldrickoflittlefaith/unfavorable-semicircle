"""snd.py : reading, and the lining up (START samples, DRIFT) found by align.py, shared by the other scripts."""
import subprocess, numpy as np
SR = 44100
def read(f, sr=SR, ch=1): return np.load(f).astype(float) if str(f).endswith("npy") else np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)
def shift(b, start, drift, n):
    """the record b on RETIO's clock: sample i of the result is b at (i-start)*(1+drift), by band-limited reading"""
    t = (np.arange(n)-start)*(1+drift); i = np.floor(t).astype(np.int64); g = t-i; o = np.zeros(n); W = 16
    for k in range(-W+1, W+1):
        j = i+k; u = g-k; w = np.where(np.abs(u) < W, np.sinc(u)*np.cos(np.pi*u/2/W)**2, 0); ok = (j >= 0) & (j < len(b)); o[ok] += b[j[ok]]*w[ok]
    return o
BANDS = ((20, 80), (80, 160), (160, 320), (320, 640), (640, 1280), (1280, 2500), (2500, 5000), (5000, 10000), (10000, 16000))
