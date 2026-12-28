"""filter.py ROOT LOCUS12: is what is left over one fixed filter? Fitted on the first half, tried on the second. -> filter.txt"""
import subprocess, sys, os, numpy as np
from scipy.fft import rfft
SR = 1000; N = 8192; H = os.path.dirname(os.path.abspath(__file__))
g = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "<f4")
x, y = g(sys.argv[1]), g(sys.argv[2]); d = 1706.05/44100*SR; n = min(len(x), len(y)); f = np.fft.rfftfreq(N, 1/SR); w = np.hanning(N)
def spectra(a, b):
    X = Y = 0.; C = 0j
    for s in range(a, b-N, N//2): u, v = rfft(x[s:s+N]*w), rfft(y[s:s+N]*w)*np.exp(-2j*np.pi*f*d/SR); X = X+abs(u)**2; Y = Y+abs(v)**2; C = C+u*np.conj(v)
    return X, Y, C
A, B = spectra(0, n//2), spectra(n//2, n); h = A[2]/A[1]; g1 = A[2].real.sum()/A[1].sum(); left = lambda k: (B[0]-2*(np.conj(k)*B[2]).real+abs(k)**2*B[1])
o = open(H+"/filter.txt", "w"); p = lambda *s: print(*s, file=o)
p("second half, share of ROOT left over: one loudness %.4f | with the first half's filter %.4f" % (left(g1).sum()/B[0].sum(), left(h).sum()/B[0].sum()))
p("share of the one-loudness left-over that lies below 20 Hz: %.3f, below 40 Hz: %.3f" % (left(g1)[f < 20].sum()/left(g1).sum(), left(g1)[f < 40].sum()/left(g1).sum()))
p("Hz\tloudness change dB\tphase, degrees\tleft over after the filter\tshare of ROOT's energy\tshare of LOCUS's energy")
for a, b in zip([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 160, 175, 250], [2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 160, 175, 250, 400]):
    m = (f >= a) & (f < b); c = B[2][m].sum()/B[1][m].sum(); p("%d-%d\t%.2f\t%.1f\t%.4f\t%.5f\t%.5f" % (a, b, 20*np.log10(abs(c)), np.degrees(np.angle(c)), left(h)[m].sum()/B[0][m].sum(), B[0][m].sum()/B[0].sum(), B[1][m].sum()/B[1].sum()))
