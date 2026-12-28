"""edge2.py SOURCEDIR FILE : is there a sudden end of the pitches? Median spectrum over time, tones left out. FILE: any file of ours. Run: PYTHON -B edge2.py SOURCEDIR FILE"""
import sys; from read_hull import *
from scipy.signal import spectrogram
from scipy.ndimage import median_filter
def edges(x, lo=40, hi=7500):
    r = []
    for a, b, res in ((lo, 400, 1), (400, hi, 8)):
        f, _, s = spectrogram(x, FS, "blackmanharris", int(FS/res), int(FS/res)//2, mode="psd"); s = 10*np.log10(np.median(s, 1)+1e-9); s = median_filter(s, 9); df = f[1]; c = np.r_[0, np.cumsum(s)]; g = np.arange(a*1.0, b*1.0, df)
        m = lambda u, v: (c[(v/df).astype(int)+1]-c[(u/df).astype(int)])/((v/df).astype(int)+1-(u/df).astype(int)); q = m(g*.93, g*.98)-m(g*1.02, g*1.07); i = q.argmax(); r.append((q[i], g[i]))
    return r
def line(nm, x):
    r = edges(x); y = np.clip(x, 0, 255); mid = (y > 12) & (y < 243); print("%-28s "% nm+"  ".join("%4.1f dB at %6.0f Hz (%.0f a second)" % (d, g, g/.4773) for d, g in r)+"   between the levels %4.1f%%, at 0 %4.1f%%, at 255 %4.1f%%" % (100*mid.mean(), 100*(y <= 12).mean(), 100*(y >= 243).mean()), flush=True)
for n, t, d in (("CLEAN", 43, 40), ("CLEAN", 670, 200), ("HULL", .2, 11), ("HULL", 12, 3.8), ("HULL", 16, 4), ("BROAD", 95, 60), ("BROAD", 1298, 60), ("BROAD", 1900, 60), ("BROAD", 2501, 60), ("BROAD", 3103, 60), ("GOLDEN", 1400, 300), ("CRIMP-R", 1, 13), ("FOLD", 1, 3), ("FOLD", 4, 16), ("FOLD", 21, 5), ("FOLD", 27, 9), ("CRIMP", 1, 13), ("CRIMP", 24, 9), ("CRIMP", 50, 6), ("CRIMP", 60, 7), ("LOYAL", 64, 60), ("LOYAL", 877, 60), ("LOYAL", 1689, 60), ("DIAGONAL", 20, 60), ("DIAGONAL", 85, 60), ("DIAGONAL", 140, 60)): line("%s %.0f s" % (n, t), read(n, t, d)*128+128)
for s in (1400, 5000, 18000): line("GOLDEN's source %d s" % s, np.load("%s/s%d.npy" % (sys.argv[1], s)).astype(float))
b = np.frombuffer(open(sys.argv[2], "rb").read()[4000:84000], "u1").astype(float); line("OURS file, 5,000 a second", ours(b, 5000., sys.argv[1]))
M = int(len(b)*FS/5000); u = np.arange(M)*5000/FS; k = np.round(u).astype(int); w = np.r_[np.zeros(80), b-b.mean(), np.zeros(80)]; o = np.zeros(M)
for d in range(-60, 61): q = u-(k+d); o += np.sinc(.9545*q)*.9545*np.cos(np.pi*q/124)**2*w[np.clip(k+d+80, 0, len(w)-1)]
line("OURS, 20 times too loud", np.clip(o*20, -128, 127)+128+np.random.default_rng(1).standard_normal(M)*.7)
