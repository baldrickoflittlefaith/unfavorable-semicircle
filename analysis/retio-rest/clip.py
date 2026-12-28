"""clip.py SOUND ... : clipping. Spread of values by parts of the sound; places of the two humps (the clipping level); how flat the tops are (runs of 8 or more samples within 10% of the level: middle spread, share of time); level in thirds of an octave above 700 Hz against the band below, and the edge of the coder."""
import sys, numpy as np; from snd import *
for f in sys.argv[1:]:
    x = np.load(f).astype(float) if f.endswith("npy") else read(f); print(f.split("/")[-1][:24])
    for a, b in ((2, 95), (100, 202)):
        y = x[int(a*SR):int(b*SR)]; e = np.linspace(-.5, .5, 201); h = np.histogram(y, e)[0]/len(y)*100; c = (e[1:]+e[:-1])/2; hp = np.convolve(h, np.ones(5)/5, "same"); up = np.flatnonzero((c > .2) & (c < .4)); dn = np.flatnonzero((c < -.2) & (c > -.4)); iu, il = up[hp[up].argmax()], dn[hp[dn].argmax()]; val = hp[(c > .1) & (c < c[iu])].min() if c[iu] > .12 else 0
        L = (c[iu]-c[il])/2; top = np.abs(y) > .85*L; d = np.diff(np.r_[0, top.astype(int), 0]); s, z = np.flatnonzero(d == 1), np.flatnonzero(d == -1); k = z-s >= 12; sp = np.median([np.abs(y[i+2:j-2]).std() for i, j in zip(s[k][:20000], z[k][:20000])])/L if k.any() else 0
        P = 0; N = 4096; w = np.hanning(N)
        for i in range(0, len(y)-N, N*4): P = P+np.abs(np.fft.rfft(y[i:i+N]*w))**2
        fr = np.arange(len(P))*SR/N; g = lambda lo, hi: 10*np.log10(P[(fr >= lo) & (fr < hi)].mean()); ref = g(200, 650)
        print("  %3d-%3d s: humps at %+.3f and %+.3f, hump over valley %.2f | over 0.85 of the level %.1f%% of the time; runs of 12 and more: %.1f a second, spread inside %.3f of the level | extremes %+.3f %+.3f | kurtosis %.2f | dB against 200-650 Hz: " % (a, b, c[il], c[iu], hp[iu]/max(val, 1e-9), 100*top.mean(), k.sum()/(b-a), sp, y.min(), y.max(), (y**4).mean()/(y**2).mean()**2)+" ".join("%d:%.0f" % (q, g(q/1.1, q*1.1)-ref) for q in (50, 950, 1600, 2700, 4500, 8000, 12000, 14500, 15500, 16500, 17500, 19000)), flush=True)
