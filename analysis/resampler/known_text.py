"""known_text.py FOLDER BRINE0.webm OUT.npz: the public source files of the Web Inspector (QtWebKit v5.3.1), as text with Windows line ends, sought one by one in BRINE 0. Pitches above 0.9 of half the value rate are not used. OUT: bytes known, place in values."""
import sys, os, glob, subprocess, numpy as np
from scipy.fft import rfft, irfft, next_fast_len
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[2], "-map", "0:a:0", "-ac", "2", "-ar", "40000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").reshape(-1, 2); x = (a[:, 0] - .594 * a[:, 1]).astype("f8")
X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / 40000); X[(f > 2250) | (f < 60)] = 0; x = np.fft.irfft(X, len(x)); lines = [x[p::8] for p in range(8)]
def low(b): B = np.fft.rfft(b - b.mean()); f = np.fft.rfftfreq(len(b), 1 / 5000); B[(f > 2250) | (f < 60)] = 0; return np.fft.irfft(B, len(b))
def seek(s):
    n = len(s); best = (0, 0, 0, 0)
    for p, y in enumerate(lines):
        N = next_fast_len(len(y) + n); c = irfft(rfft(y, N) * np.conj(rfft(s, N)), N)[:len(y) - n + 1]; k = np.r_[0, np.cumsum(y * y)]; r = c / np.sqrt(np.maximum(k[n:] - k[:-n], 1e-9) * (s @ s)); i = int(r.argmax()); w = r.copy(); w[max(0, i - 6):i + 7] = 0
        if r[i] > best[0]: best = (float(r[i]), i, p, float(w.max()))
    return best
out = {}; F = sorted(g for g in glob.glob(sys.argv[1] + "/**/*", recursive=True) if os.path.isfile(g) and g.endswith((".js", ".css", ".html"))); print(len(F), "files; those present (likeness 0.85 or more, twice the next best), and the best of the others")
rest = []
for g in F:
    b = open(g, "rb").read(); b = b.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"); v = np.frombuffer(b, "u1").astype("f8")
    if len(v) < 1500: continue
    r, i, p, o = seek(low(v)); name = os.path.relpath(g, sys.argv[1])
    if r >= .85 and r >= 2 * o: out[name] = (i, p, v); print(f"{name:40s} {len(v):7d} bytes at value {i:7d}, eighth {p}: {r:.3f}, next {o:.3f}; backwards {seek(low(v[::-1]))[0]:.3f}", flush=True)
    else: rest.append((r, o, name))
print("others:", len(rest), "best:", *(f"{n} {r:.2f} ({o:.2f})" for r, o, n in sorted(rest)[::-1][:8])); print("known bytes", sum(len(v[2]) for v in out.values()))
np.savez_compressed(sys.argv[3], **{k.replace("/", "|"): np.r_[v[0], v[1], v[2]] for k, v in out.items()})
