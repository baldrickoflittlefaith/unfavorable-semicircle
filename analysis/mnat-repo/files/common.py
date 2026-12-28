# Shared parts of the checks of mnat's records in the group "files". Every script is run as
#   PYTHON -I -B SCRIPT [paths]     PYTHON has numpy, scipy, matplotlib; ffmpeg is needed
import resource, subprocess, sys, os, glob
resource.setrlimit(resource.RLIMIT_AS, (3 * 10**9, 3 * 10**9))
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
def sound(path, rate=None, start=None, length=None, channels=2):
    c = ["ffmpeg", "-v", "error"]
    if start is not None: c += ["-ss", str(start)]
    if length is not None: c += ["-t", str(length)]
    c += ["-i", path, "-vn", "-ac", str(channels)]
    if rate: c += ["-ar", str(rate)]
    c += ["-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(c, stdout=subprocess.PIPE, check=True).stdout, np.float32).reshape(-1, channels)
def corr(a, b):
    a = a - a.mean(); b = b - b.mean()
    d = np.sqrt((a * a).sum() * (b * b).sum())
    return float((a * b).sum() / d) if d else 0.0
def slide(short, long):
    "correlation of short with every place of long (both 1-D)"
    from scipy.signal import fftconvolve
    s = short - short.mean(); n = len(s)
    c = fftconvolve(long, s[::-1], "valid")
    one = np.concatenate([[0], np.cumsum(long, dtype=float)]); two = np.concatenate([[0], np.cumsum(long.astype(float)**2)])
    v = (two[n:] - two[:-n]) - (one[n:] - one[:-n])**2 / n
    return c / np.sqrt(np.maximum(v, 1e-9) * (s * s).sum())
