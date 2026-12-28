"""common.py : shared by the scripts of this folder. Decoding, the pauses, the round. Run from the project's folder with LUS_WORK set to a scratch folder."""
import subprocess, os, glob, json, numpy as np
from scipy.signal import butter, sosfiltfilt
SR = 48000; W = os.environ["LUS_WORK"]+"/"; LOCK = glob.glob("one-offs/first-channel/*LOCK-P5*.mkv")[0]
PAUSES = [(1259403, 1310283), (1350564, 1406244), (1449121, 1497121), (1544221, 1595101)]   # place.json of analysis/lock-under-voice
OWN = 11815.4
def dec(f, ch=2, t0=None, T=None, r=SR):
    c = ["nice", "ffmpeg", "-nostdin", "-v", "error"]+(["-ss", str(t0)] if t0 is not None else [])+["-i", f]+(["-t", str(T)] if T else [])+["-map", "0:a:0", "-ac", str(ch), "-ar", str(r), "-f", "f32le", "-"]
    a = np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, "f4").astype(float); return a.reshape(-1, 2) if ch == 2 else a
def bp(x, lo, hi, r=SR): return sosfiltfilt(butter(4, [lo, hi], "bandpass", fs=r, output="sos"), x, axis=0)
rms = lambda v: np.sqrt(np.mean(np.square(v))+1e-20); db = lambda v: 20*np.log10(np.asarray(v)+1e-10); cor = lambda a, b: float((a@b)/np.sqrt((a@a)*(b@b)+1e-30))
def fold(x, per, Q, nb=None):
    "mean of x over all pauses Q (sample numbers) at the repeat length per, on nb places of the round; share of the power explained"
    nb = nb or int(round(per)); num = np.zeros(nb); cnt = np.zeros(nb)
    for p, q in Q:
        f = (np.arange(p, q) % per)*nb/per; i = f.astype(int); w = f-i
        for k, u in ((i, 1-w), ((i+1) % nb, w)): num += np.bincount(k % nb, u*x[p:q], nb); cnt += np.bincount(k % nb, u, nb)
    return num/np.maximum(cnt, 1e-9), cnt
def at(m, per, i): return np.interp((i % per)*len(m)/per, np.arange(len(m)+1), np.r_[m, m[0]])
