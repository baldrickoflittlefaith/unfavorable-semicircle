"""fold_heights.py ITEMS: the heights at which FOLD's sound stands from 0:00.4 to 0:24, as characters (128 = 0, gain 1), every half second, and the 16 tall pulses."""
import sys, pathlib, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).parent)); import loops as L
it = [l.rstrip("\n").split("\t") for l in open(sys.argv[1], encoding="utf-8") if "FOLD-" in l][0]; x = 128+128*L.load_all(it, [(0, 26)])[0][:, 0]
for a in np.arange(.5, 25, .5):
    s = x[int(a*44100):int((a+.5)*44100)]; h, e = np.histogram(s, np.arange(-4, 262, 2)); lo = np.median(s[s < np.percentile(s, 40)]); m = (s > lo+15); d = np.flatnonzero(np.diff(np.r_[0, m.astype(int), 0])).reshape(-1, 2); w = d[(d[:, 1]-d[:, 0] > 60)]
    print("%5.1f s: rest %6.2f | %3d pulses, heights %s | width of a pulse %.2f ms, share of time high %.3f | highest %.0f" % (a, lo, len(w), np.round(np.percentile([np.median(s[u+20:v-20]) for u, v in w], [10, 50, 90]), 1) if len(w) else "-", np.median(w[:, 1]-w[:, 0])/44.1 if len(w) else 0, m.mean(), s.max()))
q = np.convolve(x, np.ones(88)/88, "same")[::44]; i = 0; print("tall pulses, height every 5 ms from the start:")
for t in (5.31, 6.42, 7.53, 9.8, 12.8, 21.06): k = int(t*44100/44); print("  %.2f s" % t, q[k-20:k+120:5].round(0).astype(int).tolist())
