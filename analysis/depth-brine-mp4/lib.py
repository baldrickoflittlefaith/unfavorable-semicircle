"""Shared by the scripts of this folder. The archive is only read. Clock of every sound here: seconds of the WebM file. PYTHON -B needs numpy, scipy, ffmpeg."""
import sys, pathlib, subprocess, numpy as np, scipy.fft as sf
H = pathlib.Path(__file__).resolve().parent; P = H.parents[1]; R = 44100; N = 1024; STEP = 101529; LEN = 97*1024; LAG = 1600; G3 = 2**-.75
M4 = P/"archive-org/unfavorable-semicircle-archive/extracted-brine-mp4"; T5 = P/"archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/♐574016.mp4"; WAVF = P/"sources/web-finds/tomasf.se/20250820222836_BRINE0.wav"
PL = {"B3": (3, 130.75, 133.95), "B0a": (0, 33.88, 35.38), "B0b": (0, 105.24, 106.74), "B0c": (0, 134.68, 137.20), "B2": (2, 104.69, 110.07), "B7": (7, 83.97, 89.37), "B8": (8, 98.75, 105.48), "B9": (9, 174.62, 177.65)}
SL = {"B3": [(56, -1), (64, 0), (38, 1)], "B0a": [(38, 0)], "B0b": [(38, -1), (60, 0)], "B0c": [(60, 0), (50, 1)], "B2": [(18, -1), (82, 0), (30, 1), (97, 2)], "B7": [(97, -1), (13, 0), (68, 1)], "B8": [(76, -2), (54, -1), (39, 0), (34, 1)], "B9": [(11, -1), (47, 0)]}   # piece, slot counted from the one that fixes the grid
def load(f, ch=2):
    c = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(R), "-f", "f32le", "-"]; return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, "<f4").reshape(-1, ch).T.astype("f4")
def webm(n): return load(next((P/"brine").glob(f"BRINE {n}-*.webm")))
def mp4(n): x = load(M4/f"♐BRINE {n}.mp4"); return x[:, LAG:]                    # on the WebM's clock
def wav(): x = load(WAVF); return np.pad(x, ((0, 0), (512, 0)))                      # on the WebM's clock
def pieces():
    """the 100 exact pieces, 99,328 samples each; edges.npz and fold.npz come from analysis/depth-order/run.sh, their folder is the variable ORDER"""
    import os; O = pathlib.Path(os.environ["ORDER"]); m = np.load(O/"edges.npz")["med"]; s = np.load(O/"fold.npz")["S0"].copy(); s[35] -= 798; return np.stack([a[i:i+LEN] for a, i in zip(m, s)]).astype("f4")/32768
def move(x, d):
    """x later by d samples, fractions allowed"""
    n = len(x); m = sf.next_fast_len(n+4096); F = sf.rfft(np.pad(x, (2048, m-n-2048))); return sf.irfft(F*np.exp(-2j*np.pi*np.arange(len(F))*d/m), m)[2048:2048+n]
def slide(y, s, u=40, v=1200):
    """where s lies in y (fractions of a sample), likeness"""
    a, b = bp(y, u, v), bp(s, u, v); n = len(b); m = sf.next_fast_len(len(a)+n); c = sf.irfft(sf.rfft(a, m)*np.conj(sf.rfft(b, m)), m)[:len(a)-n+1]; e = np.r_[0, np.cumsum(a.astype("f8")**2)]; c = c/np.sqrt((e[n:]-e[:-n])*(b@b)+1e-20)
    i = int(np.argmax(c)); q = 0 if i in (0, len(c)-1) else .5*(c[i-1]-c[i+1])/(c[i-1]-2*c[i]+c[i+1]); return i+q, float(c[i])
like = lambda a, b: float(a@b/np.sqrt((a@a)*(b@b)+1e-30))
def bp(x, u, v):
    """straight band-pass, along the last axis"""
    n = x.shape[-1]; m = sf.next_fast_len(n+8820); F = sf.rfft(x, m); f = np.arange(F.shape[-1])*R/m; F *= np.clip((f-u)/8+.5, 0, 1)*np.clip((v-f)/30+.5, 0, 1); return sf.irfft(F, m)[..., :n]
db = lambda p: 10*np.log10(p+1e-20)
# the AAC coder's long blocks: 2,048 samples, sine window, 1,024 numbers; sums of blocks give the sound back exactly
W = np.sin(np.pi/2/N*(np.arange(2*N)+.5)).astype("f4")
def kbd(a=4):
    w = np.i0(np.pi*a*np.sqrt(1-(2*np.arange(N+1)/N-1)**2)); c = np.cumsum(w); h = np.sqrt(c[:N]/c[-1]); return np.r_[h, h[::-1]].astype("f4")
def mdct(x, w=W):
    """(n,) -> (blocks, 1024); block i covers samples 1024 i to 1024 i + 2047"""
    n = len(x)//N-1; y = np.lib.stride_tricks.sliding_window_view(x, 2*N)[::N][:n]*w; a, b, c, d = np.split(y, 4, 1); return sf.dct(np.hstack([-c[:, ::-1]-d, a-b[:, ::-1]]), 4, norm="ortho", axis=1)
def imdct(X, w=W):
    y = sf.dct(X, 4, norm="ortho", axis=1); u, v = np.split(y, 2, 1); f = np.hstack([v, -v[:, ::-1], -u[:, ::-1], -u])*w; o = np.zeros((len(X)+1)*N); 
    for i in (0, 1): z = f[:, i*N:(i+1)*N].reshape(-1); o[i*N:i*N+len(z)] += z
    return o
SFB = np.array([0,4,8,12,16,20,24,28,32,36,40,48,56,64,72,80,88,96,108,120,132,144,160,176,196,216,240,264,292,320,352,384,416,448,480,512,544,576,608,640,672,704,736,768,800,832,864,896,928,1024])
