"""Known pairs for search.py, NOT finds: a stretch of a video's sound, slowed Q times, amplified, squeezed to +0.5 and -0.8 and saved as Vorbis.  python -B known.py WORK NAME FILE START SECONDS Q     writes WORK/known-NAME.f32"""
import sys, subprocess, numpy as np
from scipy.signal import resample
W, n, f, a, d, q = sys.argv[1:7]; SR = 44100
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", a, "-t", d, "-i", f, "-map", "0:a", "-af", "pan=mono|c0=c0", "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout, "f4"); x = resample(x - x.mean(), int(len(x) * float(q)))
y = np.tanh(3 * x / x.std()); y = np.where(y > 0, .5 * y, .8 * y).astype("f4"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-c:a", "libvorbis", "-b:a", "96k", W + "/k.ogg"], input=y.tobytes(), check=True)
open(f"{W}/known-{n}.f32", "wb").write(subprocess.run(["ffmpeg", "-v", "error", "-i", W + "/k.ogg", "-f", "f32le", "-ac", "1", "-ar", "44100", "-"], capture_output=True, check=True).stdout)
