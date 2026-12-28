"""Shared: the soundtracks, the kurtosis clock at all rates, peaks. numpy, scipy, ffmpeg."""
import os, glob, subprocess, numpy as np
from scipy.fft import rfft, irfft, next_fast_len
from scipy.ndimage import median_filter
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(os.path.dirname(H)); W = os.environ["WORK"]; UP = 4
BELT = [0, 1, 10, 12, 14, 15, 16, 18, 19, 20, 22, 6]; BRO = [12, 13, 15, 18, 45, 48, 0, 19, 16, 32, 1]
def files():
    d = {f"BE{n}": f"{P}/stabilitory-newing-BELT/⊕BELT {n}.mp4" for n in BELT}
    d.update({f"BR{n}": glob.glob(f"{P}/stabilitory-newing-BROTHER/⊕ BROTHER {n}-*.webm")[0] for n in BRO})
    r = [l.split("\t")[4].strip() for l in open(f"{P}/analysis/side-difference/list.tsv") if "RATE" in l and "stabil" in l]
    if r: d["RATE"] = f"{P}/{r[0]}"
    return d
def decode(f, sr):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-ar", str(sr), "-ac", "2", "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(b[:len(b)//8*8], np.float32).reshape(-1, 2)
SR = 44100
def load(k):
    p = f"{W}/au/{k}.npy"
    if not os.path.exists(p): np.save(p, decode(files()[k], SR))
    return np.load(p, mmap_mode="r")
def clock(x, sr=SR, lo=400., hi=44000., top=None):
    """rates, swing of the kurtosis relative to its surroundings (Z), share of the kurtosis that swings. x one side; top: keep pitches below it only."""
    x = np.asarray(x, float); x = x-x.mean(); n = len(x); F = rfft(x)
    if top: F[int(top*n/sr):] = 0
    y = irfft(np.r_[F, np.zeros(n*UP//2+1-len(F))], n*UP)*UP; w = np.hanning(n*UP); w /= w.sum(); y -= (w*y).sum()
    N = next_fast_len(2*n*UP); a2 = rfft(w*y*y, N); a4 = rfft(w*y**4, N); f = np.arange(len(a2))*sr*UP/N; m2, m4 = a2[0].real, a4[0].real
    s = np.abs(a4/m4-2*a2/m2); i = (f >= lo) & (f <= hi); s = s[i]; f = f[i]; bg = median_filter(s, 201, mode="nearest")
    return f, s/bg, s
def peaks(f, z, k=5, gap=8):
    o = []; z = z.copy(); d = gap*max(1, 1)
    for _ in range(k): j = int(z.argmax()); o.append((float(f[j]), float(z[j]))); z[max(0, j-d):j+d+1] = 0
    return o
