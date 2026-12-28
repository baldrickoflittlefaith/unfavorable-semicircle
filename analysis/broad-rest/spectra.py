"""spectra.py BROAD.npy LIST : is the layer's mean spectrum that of a held sound at another speed? LIST: one sound file a line. Up to 6 pieces of 20 s of each file."""
import sys, subprocess, numpy as np
from concurrent.futures import ThreadPoolExecutor
FS = 44100; n = 1 << 16; D = 48; w = np.hanning(n); f = np.fft.rfftfreq(n, 1/FS)
def spec(u):
    if len(u) < n: u = np.pad(u, (0, n-len(u)))
    return np.mean([np.abs(np.fft.rfft((u[i:i+n]-u[i:i+n].mean())*w))**2 for i in range(0, len(u)-n+1, n//2)], 0)
E = np.arange(np.log2(6), np.log2(20000), 1/D)
def logs(p): c = np.r_[0, np.cumsum(p)]; F = lambda g: np.interp(g, np.r_[f, f[-1]+f[1]]-f[1]/2, c); a, b = F(2**(E-.5/D)), F(2**(E+.5/D)); return np.log10((b-a)/(2**(E+.5/D)-2**(E-.5/D))+1e-3)
def smooth(v): m = D; k = np.ones(m)/m; return v-np.convolve(np.pad(v, m//2, mode="edge"), k, "same")[m//2:m//2+len(v)]      # slope and level removed over an octave
x = np.load(sys.argv[1], mmap_mode="r"); B = smooth(logs(spec(x[1295*FS:1350*FS].astype(float)))); lo, hi = np.searchsorted(E, np.log2([28, 560])); B = B[lo:hi]; B = B-B.mean(); B /= np.linalg.norm(B)
def dur(p):
    try: return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
    except ValueError: return 0.
def one(p):
    d = dur(p); out = []
    for t in (np.linspace(0, d-20, 6) if d > 60 else [0]):
        u = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.2f" % t, "-t", "20", "-i", p, "-vn", "-ac", "1", "-ar", str(FS), "-f", "s16le", "-"], capture_output=True).stdout, "<i2").astype(float)
        if len(u) < 8000 or u.std() < 5: continue
        v = smooth(logs(spec(u))); W = np.lib.stride_tricks.sliding_window_view(v, len(B)); W = W-W.mean(1, keepdims=True); s = W@B/np.linalg.norm(W, axis=1).clip(1e-6); i = s.argmax(); out.append((s[i], 2**(E[i]-E[lo]), t, p))
    return max(out) if out else (0, 1, 0, p)
L = open(sys.argv[2]).read().splitlines()
with ThreadPoolExecutor(3) as ex: A = sorted(ex.map(one, L), reverse=True)
print(len(L), "files; best likeness of the spectrum, speed against the layer, at second, file")
for a in A[:40]: print("%.3f  x%.3f  %6.0f  %s" % (a[0], a[1], a[2], a[3].split("/", 1)[-1][-90:]))
