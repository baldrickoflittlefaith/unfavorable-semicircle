"""common.py : shared by the scripts of this folder. Decoding, the reading, the control clips, the letters' places."""
import subprocess, glob, csv, os, numpy as np
from scipy.signal import butter, sosfiltfilt
SR = 48000; W = __import__("os").environ.get("LUV_WORK", "/tmp/lock-under-voice/"); O = "archive-org/first-channel-clips/original/"
LOCK = glob.glob("one-offs/first-channel/*LOCK-P5*.mkv")[0]; READ = glob.glob(O+"*100453-*.mp4")[0]; AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
def dec(f, ch=2, t0=None, T=None, r=SR):
    c = ["nice", "ffmpeg", "-nostdin", "-v", "error"]+(["-ss", str(t0)] if t0 is not None else [])+["-i", f]+(["-t", str(T)] if T else [])+["-map", "0:a:0", "-ac", str(ch), "-ar", str(r), "-f", "f32le", "-"]
    a = np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, "f4").astype(float); return a.reshape(-1, 2) if ch == 2 else a
def bp(x, lo, hi, r=SR): return sosfiltfilt(butter(4, [lo, hi], "bandpass", fs=r, output="sos"), x, axis=0)
rms = lambda v: np.sqrt(np.mean(np.square(v))+1e-20); db = lambda v: 20*np.log10(v+1e-10); cor = lambda a, b: float((a@b)/np.sqrt((a@a)*(b@b)+1e-30))
BANDS = [(20, 100), (100, 300), (300, 700), (700, 1500), (1800, 4500), (5000, 12000)]
def ncc(piece, long):
    "likeness of piece at every place of long"
    n = len(piece); m = 1 << (len(long)+n).bit_length(); c = np.fft.irfft(np.fft.rfft(long, m)*np.conj(np.fft.rfft(piece, m)), m)[:len(long)-n+1]
    s = np.r_[0, np.cumsum(long**2)]; e = s[n:]-s[:-n]; return c/np.sqrt(np.maximum(e, 1e-3*np.median(e)+1e-9*s[-1]+1e-12)*(piece@piece)+1e-30)
def clips():
    out = {}
    for v in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")):
        c = v["char"]; f = O+os.path.basename(v["path"])
        if v["series"] == "unnamed" and c in list(AL) and c not in out and os.path.exists(f): out[c] = f
    return out
def pauses(x, i0, i1, peak=None):
    "runs of 20 ms steps at least 35 dB under the loudest step of x[i0:i1], 200 ms or longer, less 40 ms at each end"
    n = SR//50; e = np.array([db(rms(x[k:k+n])) for k in range(i0, i1-n+1, n)]); q = e < (e.max() if peak is None else peak)-35; R = []; s = None
    for k, b in enumerate(np.r_[q, False]):
        if b and s is None: s = k
        if not b and s is not None:
            if k-s >= 10: R.append((i0+s*n+1920, i0+k*n-1920))
            s = None
    return R
CUT = dict(L=(19.68, 21.58), O=(25.19, 27.24), C=(3.45, 5.43), K=(17.86, 19.76))  # cuts of the original series in the reading, analysis/voice-page/measure.txt
