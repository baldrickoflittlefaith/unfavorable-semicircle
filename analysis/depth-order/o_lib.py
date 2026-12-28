"""Shared by the scripts o_*.py: DEPTH's 100 pieces in the order of the files 0 to 100.  Variables: ORDER = folder with edges.npz and fold.npz (run.sh), SIDES = sides.npz (../depth-order2/sides.py), WORK = a scratch folder."""
import os, sys, pathlib, subprocess, numpy as np, scipy.fft as sf
from scipy.signal import resample_poly
H = pathlib.Path(__file__).resolve().parent; P = H.parents[1]; R = 44100; LEN = 99328; STEP = 101528; EDGE = 1024; W = pathlib.Path(os.environ["WORK"])
rows = [l.split() for l in open(H.parent/"mnat-round3/depth_order.tsv")][1:]; PIECE = {int(a): (int(b) if b.isdigit() else 0) for a, b in rows}     # file -> piece 1..100, 0 = silent
SEQ = [PIECE[i]-1 for i in range(101)]                                                         # -1 = silent
RUNS = [[36, 45, 51, 52, 95, 26, 71, 48, 6, 1], [18, 82, 30, 97, 13, 68], [76, 54, 39, 34], [56, 64, 38, 60, 50], [11, 47]]; KN = {(a-1, b-1) for r in RUNS for a, b in zip(r, r[1:])}
JOINS = [i for i in range(100) if SEQ[i] >= 0 and SEQ[i+1] >= 0]; KNOWN = [i for i in JOINS if (SEQ[i], SEQ[i+1]) in KN]; NEW = [i for i in JOINS if i not in KNOWN]
def starts(): s = np.load(os.environ["ORDER"]+"/fold.npz")["S0"].astype(int).copy(); s[35] -= 798; return s
def pieces(side=None):
    if side: return np.load(os.environ["SIDES"])[side].astype(float)/32768
    z = np.load(os.environ["SIDES"]); return (z["L"].astype(float)+z["R"])/65536
def bp(x, u, v, soft=20):
    n = x.shape[-1]; m = sf.next_fast_len(n+8820); F = sf.rfft(x, m); f = np.arange(F.shape[-1])*R/m; F *= np.clip((f-u)/soft+.5, 0, 1)*np.clip((v-f)/soft/2+.5, 0, 1); return sf.irfft(F, m)[..., :n]
like = lambda a, b: float(a@b/np.sqrt((a@a)*(b@b)+1e-30)); db = lambda p: 10*np.log10(p+1e-20)
def load(f, rate=R, ch=2, t0=None, dur=None):
    c = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1"]+(["-ss", str(t0)] if t0 else [])+["-i", str(f)]+(["-t", str(dur)] if dur else [])+["-map", "0:a:0", "-ar", str(rate), "-f", "f32le"]+(["-ac", "2"] if ch == 2 else [])+["-"]
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, "<f4").reshape(-1, ch).T.astype(float)
def save(name, x, rate=R, peak=.89, br="128k"):
    """mp3 of one channel, loudness set to the peak, no names inside"""
    x = x/np.abs(x).max()*peak; subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(rate), "-ch_layout", "mono", "-i", "-", "-map_metadata", "-1", "-fflags", "+bitexact", "-b:a", br, str(name)], input=x.astype("<f4").tobytes(), check=True)
