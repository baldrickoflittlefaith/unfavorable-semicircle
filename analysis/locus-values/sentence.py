"""sentence.py VDIR NAME...: looks for "This program cannot be run in DOS mode." as high bytes of 16-bit samples in A-law heights, by likeness on the high places only, drift removed on both sides."""
import sys, numpy as np, scipy.fft as sf; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from decode import law, load
def find(y, text, k=8):
    """normalised likeness of every place with the text at every 2nd value; the text's own mean is removed over the whole of it"""
    L = law("alaw"); t = L[np.frombuffer(text, "u1")]; t = t-t.mean(); m = len(t); h = np.zeros(2*m-1); h[::2] = t; o = np.zeros(2*m-1); o[::2] = 1; n = len(y); N = sf.next_fast_len(n+2*m); Y = sf.rfft(y, N); Y2 = sf.rfft(y*y, N); c = lambda A, b: sf.irfft(A*np.conj(sf.rfft(b, N)), N)[:n-2*m]
    s = c(Y, o); return c(Y, h)/np.sqrt((c(Y2, o)-s*s/m).clip(1e-3)*(t*t).sum())
if __name__ == "__main__":
    T = b"\x0e\x1f\xba\x0e\x00\xb4\x09\xcd\x21\xb8\x01\x4c\xcd\x21This program cannot be run in DOS mode.\r\r\n$\0\0\0\0\0\0\0"
    for nm in sys.argv[2:]:
        y = load(sys.argv[1], nm); r = find(y, T); b = find(y[::-1], T); p = np.flatnonzero(r > .85); p = [int(i) for i in p if r[i] == r[max(0, i-9):i+9].max()]; print(nm, "highest", round(float(r.max()), 3), "backwards", round(float(b.max()), 3), "other sign", round(float(find(-y, T).max()), 3), "hits over 0.85:", len(p), [(i, round(float(r[i]), 3)) for i in p][:60], flush=True)
