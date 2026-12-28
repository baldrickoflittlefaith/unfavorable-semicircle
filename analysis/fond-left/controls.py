"""Test sounds for clock.py, NOT finds.  PY -B controls.py WORK SOUNDS     SOUNDS holds saints_0.f32 (a public-domain tune) and alsavoice_0.f32 (a recorded test voice), 44.1 kHz.
Each is made 300 s long at most, amplified, squeezed to the levels +0.5 and -0.8, and saved as Vorbis at 128 kbit/s."""
import sys, subprocess, numpy as np
from scipy.signal import resample, butter, sosfilt
W, S = sys.argv[1:3]; SR = 44100; N = 300 * SR; r = np.random.default_rng(1)
def save(n, x, gain=30):
    x = x[:N] / x.std(); y = np.tanh(x * gain / 10); y = np.where(y > 0, .5 * y, .8 * y)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-c:a", "libvorbis", "-b:a", "96k", f"{W}/c.ogg"], input=y.astype("f4").tobytes(), check=True)
    open(f"{W}/{n}.f32", "wb").write(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{W}/c.ogg", "-f", "f32le", "-ac", "1", "-ar", "44100", "-"], capture_output=True, check=True).stdout)
def held(rate): return r.normal(size=int(300 * rate) + 2)[(np.arange(N) / SR * rate).astype(int)]
def smooth(rate): return resample(r.normal(size=300 * rate), N)
def slow(x, q): n = min(len(x), int(N / q)); return resample(x[:n], int(n * q))
def loop(f): x = np.fromfile(f"{S}/{f}_0.f32", "f4"); return x - x.mean()
save("held1000", held(1000)); save("held7350", held(7350)); save("smooth100", smooth(100)); save("smooth800", smooth(800))
save("noise", sosfilt(butter(2, 50, fs=SR, output="sos"), r.normal(size=N)))
for n in ("alsavoice", "saints"): save(n, loop(n)); save(n + "-slow8", slow(loop(n), 8))
