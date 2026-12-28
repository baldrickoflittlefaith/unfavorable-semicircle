"""losses.py: what playing a file does to its bytes. on values: loss(); as sound: play() and hear(), with the coder of the videos (ffmpeg)."""
import subprocess, os, numpy as np
from fractions import Fraction
from scipy.signal import resample_poly
def interference(kind, n, other, rng):
    if kind == "hiss": z = rng.normal(size=n)
    elif kind == "layer":                                             # as in BROAD: nothing above 480 Hz at 4,419 values a second
        f = np.fft.rfft(rng.normal(size=n)); f[int(len(f)*480/2210):] = 0; z = np.fft.irfft(f, n)
    else:                                                             # a second file at another rate, as in BRILL 49999
        r = float(rng.choice([.48, .6, 1.7, 2.083])); a = int(rng.integers(0, len(other)-int(n*r)-3)); t = np.arange(n)*r; k = t.astype(int); o = other[a:a+int(n*r)+3].astype("f8"); z = o[k]+(o[k+1]-o[k])*(t-k)
    z = z-np.convolve(z, np.ones(301)/301, "same"); return z/(z.std()+1e-9)
def loss(v, like, kind, other, rng):
    """v with something else over it, so that the result has the stated likeness with v (measured on the whole)"""
    v = v.astype("f8"); v = v-v.mean()
    if like >= 1: return v.astype("f4")
    return (v+interference(kind, len(v), other, rng)*v.std()*np.sqrt(1/like**2-1)).astype("f4")
def play(b, rate, fs=44100):
    """bytes as a wave: one value every 1/rate seconds, made fine by an ordinary change of rate"""
    f = Fraction(fs/rate).limit_denominator(400); return resample_poly((np.asarray(b, "f8")-128)/128, f.numerator, f.denominator).astype("f4"), fs*f.denominator/f.numerator
def code(x, work, codec="libvorbis", rate="112k", fs=44100):
    a = os.path.join(work, "c.f32"); o = os.path.join(work, "c."+{"libvorbis": "ogg", "aac": "m4a", "libopus": "opus"}[codec]); np.asarray(x, "<f4").tofile(a)
    ch = 2 if x.ndim == 2 else 1
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(fs), "-ac", str(ch), "-i", a, "-c:a", codec, "-b:a", rate, o], stdin=subprocess.DEVNULL, check=True); return decode(o, fs)[:len(x)]
def decode(f, fs=44100, args=()):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", *args, "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(fs), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, check=True).stdout; return np.frombuffer(b, "<f4").reshape(-1, 2)
def hear(x, rate, fs=44100, phase=None):
    """one value a step: the mean of the wave over the middle half of the step; the start is the one with the largest spread"""
    c = np.r_[0, np.cumsum(x, dtype="f8")]; k = np.arange(len(c)); g = lambda t: np.interp(t*fs/rate, k, c); n = int(len(x)/fs*rate)-2
    if phase is None: phase = max(np.arange(0, 1, .125), key=lambda q: (g(np.arange(min(n, 40000))+q+.75)-g(np.arange(min(n, 40000))+q+.25)).std())
    t = np.arange(n)+phase; return ((g(t+.75)-g(t+.25))/(fs/rate/2)).astype("f4")
def above(v, rate, limit=520.):
    """the values without everything below the limit in Hz (for BROAD, whose second layer lies below 480 Hz)"""
    from scipy.signal import firwin, fftconvolve
    return fftconvolve(v, firwin(401, limit/rate, pass_zero=False, fs=1.), "same").astype("f4")
