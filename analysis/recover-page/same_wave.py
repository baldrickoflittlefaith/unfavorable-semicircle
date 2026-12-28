"""Tests L and M of CHECKS.txt.   nice python3 -B same_wave.py tones.npz RECOVER.webm > same_wave.txt      (tones.npz is written by tones.py)"""
import sys, subprocess, resource, numpy as np
from scipy.signal import resample
resource.setrlimit(resource.RLIMIT_AS, (3 << 30,) * 2); np.set_printoptions(legacy="1.25", linewidth=230)
k = np.load(sys.argv[1]); rng = np.random.default_rng(3); z = lambda a: (a - a.mean()) / a.std()
def fit(a, b): r = np.fft.irfft(np.fft.rfft(z(a)) * np.conj(np.fft.rfft(z(b))), len(a)) / len(a); return r.max(), int(r.argmax()), r.min()
def test(name, a, b):
    F = np.abs(np.fft.rfft(b - b.mean())); ch = np.array([fit(a, np.fft.irfft(F * np.exp(2j * np.pi * rng.random(len(F))), len(b)))[0] for _ in range(10000)]); f = fit(a, b)
    print(name, "likeness %.4f (shift %d) | upside down %.3f | reversed %.3f | random phases: middle %.3f, highest %.3f, as high %.2f%%" % (f[0], f[1], -f[2], fit(a, b[::-1])[0], np.median(ch), ch.max(), 100 * (ch >= f[0]).mean()))
for c in ("copy", "arch"): test(f"L. {c}: tone 1 against tone 2,", resample(k[c + "1"], 54), k[c + "2"])
L = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", sys.argv[2], "-vn", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype(float)[:, 0]
r = np.array([q.mean() for q in np.array_split(L[76800:153065], 110)]); test("M. left round against tone 1,", k["copy1"], r); test("M. left round against tone 2,", k["copy2"], resample(r, 54))
