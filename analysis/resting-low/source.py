"""source.py : GOLDEN's source with the repeats taken out by one steady advance; its tones and edge. Run: PYTHON -B source.py OUTDIR"""
import sys; from unstretch import *; from steady import miss; from lines import tones
from scipy.signal import spectrogram
ADV = 508.
def lay2(x, c, adv=ADV):
    """Pieces laid adv apart; each gives its part behind the cut (0.06 to 0.94), averaged where they overlap."""
    n = int(len(x)/P)-3; N = int(n*adv+P)+2; sm = np.zeros(N); ct = np.zeros(N); a = np.arange(int(.06*P), int(.94*P)); w = np.minimum(1, np.minimum(np.arange(1, len(a)+1), np.arange(len(a), 0, -1))/60.)
    for k in range(n):
        s = k*adv; j = int(s)+1+a; v = (k+c)*P+j-s; h = v.astype(int); g = v-h; sm[j] += w*(x[h]*(1-g)+x[h+1]*g); ct[j] += w
    return (sm/np.maximum(ct, 1e-9))[a[0]+2:int(n*adv)]
def cut(x):
    g = np.arange(0, 1, .01); m = np.array([miss(x, c, 508., .06)[0] for c in g]); d = np.roll(m, 4)-np.roll(m, -4); return g[d.argmax()], d.max()
if __name__ == "__main__":
    for t, d in ((1400, 300), (5000, 300), (9000, 300), (17000, 300), (18000, 300)):
        x = read("GOLDEN", t, d)*128+128; c, z = cut(x); y = lay2(x, c); np.save("%s/s%d.npy" % (sys.argv[1], t), y.astype("f4")); f, _, s = spectrogram(y, FS, "blackmanharris", FS*2, FS, mode="psd"); s = np.median(10*np.log10(s+1e-12), 1)
        e = lambda a, b: s[(f >= a) & (f < b)].mean(); g = np.arange(60, 110, .5); u = np.array([e(q-6, q-1.5)-e(q+1.5, q+6) for q in g]); k = u.argmax(); h = (e(g[k]-6, g[k]-1.5)+e(g[k]+1.5, g[k]+6))/2; j = np.flatnonzero((f > g[k]-3) & (f < g[k]+3) & (s < h))[0]
        print("%d s: cut %.2f (%.2f), source %.1f s, fall %.1f dB at %.1f Hz (r = %.1f)" % (t, c, z, len(y)/FS, u[k], f[j], f[j]/.4773)); print("   tones: "+"  ".join("%.3f(%.0f)" % q for q in tones(y, 5, 400, 14)), flush=True)
