"""Reading a sound of the third channel, and the likeness of a sound with itself d later (used by steps.py)."""
import subprocess, numpy as np
from scipy.signal import fftconvolve
A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐"
def snd(n, s, t, how="mono", R=16000):
    af = ["-ac", "1"] if how == "mono" else ["-af", "pan=mono|c0=" + how]
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(s), "-t", str(t), "-i", A + n + ".mp4", "-map", "0:a:0", *af, "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float)
def curve(x, R, top):
    x = x - x.mean(); n = len(x); m = min(int(top * R), n // 2); a = fftconvolve(x, x[::-1])[n - 1:n - 1 + m]; e = np.r_[0, np.cumsum(x * x)]; i = np.arange(m); late = e[n] - e[i]; early = e[n - i]
    return a / np.sqrt(late * early), 10 * np.log10((late + early + 2 * a) / late)
