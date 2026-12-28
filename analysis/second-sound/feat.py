"""Shared: decoding, and the picture of a sound (loudness by pitch, 12 pitches an octave from 40 Hz, 84 pitches, 5 rows a second)."""
import subprocess, resource, os, numpy as np
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); Y = P+"/sources/web-finds/youtube-reuploads/"
SEV = {"SECOND 737": "FC3TFXtwRKo", "SECOND 2054": "vOra5i8zTsE", "SECOND 2055": "ti-dVW442Q4", "SECOND 2057": "9tj_mZ8aAaE", "SECOND 2106": "r9Fsa2TjMXA", "STRAND 0": "Zi-uLgHqHm0", "STRAND 1": "_rWvYAIGyHo"}
SR = 16000; RS = 5; NB = 84; ED = 40*2**((np.arange(NB+1)-.5)/12)
def load(f, sr=SR, raw=None, ss=None, t=None):
    """(samples, 2 sides)"""
    o = ["-f", "s16le", "-ar", raw[0], "-ac", raw[1]] if raw else []; s = (["-ss", str(ss)] if ss else [])+(["-t", str(t)] if t else [])
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", *o, *s, "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout
    return np.frombuffer(b[:len(b)//8*8], "<f4").reshape(-1, 2)
def seven(k, sr=SR): return load(Y+SEV[k]+".mp4", sr)
def picture(x, tempo=1., sr=SR, n=4096):
    """rows of the sound as it would lie at 5 rows a second after being played `tempo` times faster (pitch unchanged)"""
    hop = sr/RS*tempo/4; m = int((len(x)-n)/hop)+1; m = m//4*4
    if m < 8: return np.zeros((0, NB), "f4")
    f = np.fft.rfftfreq(n, 1/sr); lo = np.searchsorted(f, ED[:-1]); hi = np.maximum(np.searchsorted(f, ED[1:]), lo+1); w = np.hanning(n).astype("f4"); out = []
    st = (np.arange(m)*hop).astype(int)
    for a in range(0, m, 2048):
        q = np.abs(np.fft.rfft(x[st[a:a+2048, None]+np.arange(n)]*w, axis=1))**2; c = np.concatenate([np.zeros((len(q), 1)), np.cumsum(q, 1)], 1); out.append(((c[:, hi]-c[:, lo])/(hi-lo)).astype("f4"))
    E = np.concatenate(out).reshape(-1, 4, NB).mean(1); return E
def even(E):
    """log loudness, less the mean of the row (a louder copy is the same), quiet floor"""
    L = np.log(E+1e-6*max(E.mean(), 1e-9)+1e-9); return (L-L.mean(1, keepdims=True)).astype("f4")
def ev(E):
    """events: log loudness less the row's mean, less the running mean of each pitch over 2 s"""
    e = even(E); c = np.cumsum(np.pad(e, ((6, 5), (0, 0)), "edge"), 0); m = (c[11:]-np.r_[np.zeros((1, NB), "f4"), c[:-12]])/11 if len(e) > 1 else e; return np.clip(e-m[:len(e)], -2.5, 2.5).astype("f4")
