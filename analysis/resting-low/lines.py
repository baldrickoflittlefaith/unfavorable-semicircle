"""lines.py NAME LO HI START LENGTH [START LENGTH ...] : steady tones between LO and HI Hz in the wave and in its square; height above the median around. Run: PYTHON -B lines.py GOLDEN 5 200 1000 1000"""
import sys; from lib import *
from scipy.ndimage import median_filter
def tones(x, lo, hi, n=12, pad=4):
    x = (x-x.mean())*np.hanning(len(x)); N = len(x)*pad; N += N % 2; r = np.abs(np.fft.rfft(x, 2**int(np.ceil(np.log2(N))))); df = FS/2**int(np.ceil(np.log2(N))); a, b = int(lo/df), int(hi/df); r = r[a:b]
    w = max(3, int(min(2, (hi-lo)/60)/df)); st = max(1, w//400); m = np.repeat(median_filter(r[::st], 401), st)[:len(r)]; q = 20*np.log10(r/m); o = []
    for _ in range(n):
        i = int(q.argmax()); y = r[max(i-1, 0):i+2]; d = 0 if len(y) < 3 else .5*(y[0]-y[2])/(y[0]-2*y[1]+y[2]); o.append((lo-(lo/df-a)*df+(i+d)*df, q[i])); q[max(0, i-int(max(8*pad, .02*(hi-lo)/2/df/50))):i+int(max(8*pad, .02*(hi-lo)/2/df/50))] = -99
    return o
if __name__ == "__main__":
    n, lo, hi = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); t = [float(q) for q in sys.argv[4:]]
    for a, d in zip(t[::2], t[1::2]):
        x = read(n, a, d)
        for nm, y in (("wave", x), ("square", (x-np.median(x))**2)): print("%s %.0f s +%.0f %-6s" % (n, a, d, nm), "  ".join("%.4f(%.0f)" % (f, q) for f, q in tones(y, lo, hi)), flush=True)
