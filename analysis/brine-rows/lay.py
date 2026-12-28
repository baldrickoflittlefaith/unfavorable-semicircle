"""lay.py: laying bytes of a file on the sound, and undoing the making of the sound."""
import numpy as np, scipy.fft as sf
def flat(x, w=50): x = np.asarray(x, "f8"); c = np.cumsum(np.r_[0, np.pad(x, w, mode="reflect")]); return (x-(c[2*w+1:]-c[:-2*w-1])/(2*w+1)).astype("f4")   # slow changes off
class File:
    def __init__(s, x, W): s.x = flat(x); s.W = W; s.N = sf.next_fast_len(len(x)+W, real=True); s.X = sf.rfft(s.x, s.N); c = np.cumsum(np.r_[0, s.x.astype("f8")**2]); s.sd = np.sqrt(np.maximum(c[W:]-c[:-W], W*25)).astype("f4")
    def find(s, q):
        """q: W values, slow changes off. likeness, place, likeness of the second place"""
        c = sf.irfft(s.X*np.conj(sf.rfft(q, s.N)), s.N)[:len(s.sd)]/s.sd/np.sqrt((q*q).sum()+1e-9); k = int(np.argmax(c)); v = float(c[k]); c[max(0, k-5):k+6] = 0; return v, k, float(c.max())
def learn(v, b, t=48):
    """filter of 2t+1 places that turns the sound v into the bytes b (least squares, same length)"""
    A = np.lib.stride_tricks.sliding_window_view(np.pad(v, t), 2*t+1).astype("f8"); A = np.c_[A, np.ones(len(A))]; return np.linalg.solve(A.T@A+1e-3*len(A)*np.eye(2*t+2)*0+1e-6*np.eye(2*t+2), A.T@b)
def undo(v, w): t = (len(w)-2)//2; return np.convolve(np.pad(v, t), w[:-1][::-1], "valid")+w[-1]
