"""frames.py FILE OUT.npz [w h]: per frame of a video: background colour, equality with the frame before, strong dots, overlap of the dots with the frame before.
The rules are in CHECKS.txt. Run: nice python -B analysis/frame-rate/frames.py FILE OUT.npz"""
import subprocess, sys
import numpy as np
from scipy.ndimage import maximum_filter

def reader(path, w, h, every=20000):
    n = w * h * 3 // 2
    q = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", path, "-map", "0:v:0", "-fps_mode", "passthrough", "-enc_time_base", "1:90000", "-vf", f"crop={w}:{h}:0:0", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    while b := q.stdout.read(n * every): yield np.frombuffer(b[:len(b) // n * n], np.uint8).reshape(-1, n)
    q.wait()

def back(a):
    """mean of the pixels within 6 levels of the median, and the median"""
    m = np.partition(a, a.shape[1] // 2, axis=1)[:, a.shape[1] // 2].astype(np.int16)[:, None]; d = a - m; ok = np.abs(d) <= 6
    return m[:, 0] + (d * ok).sum(1) / ok.sum(1), d

def measure(path, w, h):
    s = w * h; o = []; last = None
    for a in reader(path, w, h):
        y, d = back(a[:, :s]); u, _ = back(a[:, s:s * 5 // 4]); v, _ = back(a[:, s * 5 // 4:])
        p = np.abs(d).reshape(-1, h, w).astype(np.uint8); dot = (p > 30) & (p > .3 * maximum_filter(p, (1, 5, 5)))
        b = np.concatenate([last[0], a]) if last else a; t = np.concatenate([last[1], dot]) if last else dot
        eq = (b[1:] == b[:-1]).all(1); both = (t[1:] & t[:-1]).sum((1, 2)); either = (t[1:] | t[:-1]).sum((1, 2))
        if not last: eq = np.r_[False, eq]; both = np.r_[0, both]; either = np.r_[0, either]
        o.append(np.c_[y, u, v, eq, dot.sum((1, 2)), both, either].astype(np.float32)); last = (a[-1:].copy(), dot[-1:].copy())
    return np.concatenate(o)

if __name__ == "__main__":
    path, out = sys.argv[1:3]
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip().strip(",").split(","))
    np.save(out, measure(path, w // 2 * 2, h // 2 * 2))
