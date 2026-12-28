"""Is there a row length in FOLD? From the project folder: nice python3 -B analysis/fold-page/rows.py > analysis/fold-page/rows.txt   (numpy, ffmpeg, about a minute)
The first frame, a repeat, is left out: 1,109 frames. Frames LAG apart are compared for LAG 5 to 554, half the video (correlation: 1 identical, 0 unrelated), as brightness and in the three colour channels together.
'without drifts': the average of the 9 frames around each frame is taken off first, as in analysis/second-pages/widths.py.
Chance: the same after the runs of like frames have been put in random order, 1,000 times; the best score of each order is kept. This leaves the held frames and the shades as they are and destroys any rows.
Colours: how alike red and green are in the coloured frames, and how many colours and middle greys each tenth of the video has."""
import sys, numpy as np
sys.path.insert(0, "analysis/fold-page"); from measure import dec
s = np.median(dec("rgb24", 3), 1)[1:]; n = len(s); L = np.arange(5, n // 2 + 1); rng = np.random.default_rng(1); y = s @ [.299, .587, .114]
def scores(z):   # correlation at every lag, each overlap with its own mean and spread; z: frames x channels, channels averaged
    r = 0
    for c in z.T:
        m = 1 << 12; f = np.fft.rfft(c, m); q = np.fft.irfft(np.conj(f) * f, m)[L]; S = np.r_[0, np.cumsum(c)]; Q = np.r_[0, np.cumsum(c * c)]; k = n - L; a, b = S[k] / k, (S[n] - S[L]) / k
        r = r + (q / k - a * b) / np.sqrt((Q[k] / k - a * a) * ((Q[n] - Q[L]) / k - b * b))
    return r / z.shape[1]
hp = lambda z: z - np.stack([np.convolve(c, np.ones(9) / 9, "same") for c in z.T], 1)
e = np.flatnonzero(np.abs(np.diff(s, axis=0)).max(1) > 6) + 1; runs = np.split(np.arange(n), e); print("frames", n, "; runs of like frames", len(runs))
for nm, f in (("brightness", lambda z: z @ np.array([[.299], [.587], [.114]])), ("brightness without drifts", lambda z: hp(z @ np.array([[.299], [.587], [.114]]))), ("three channels", lambda z: z)):
    v = scores(f(s)); o = np.argsort(-v)[:6]; u = np.array([scores(f(s[np.concatenate([runs[i] for i in rng.permutation(len(runs))])])).max() for _ in range(1000)])
    print("%s: median %.3f; best %s; at 37 %.3f; chance: best score median %.3f, 5%% to 95%% %.3f to %.3f; orders at least as high %.1f%%" % (nm, np.median(v), " ".join("%d:%.3f" % (L[i], v[i]) for i in o), v[37 - 5], np.median(u), *np.percentile(u, (5, 95)), 100 * np.mean(u >= v.max())))
z = s.max(1) - s.min(1); c = np.flatnonzero(z > 10); mid = (y > 10) & (y < 245) & (z <= 10)
print("\nframes below are counted from 0 in the saved video"); print("coloured (channels differ by more than 10): %d; black %d; white %d; middle greys %d" % (len(c), ((y <= 10) & (z <= 10)).sum(), ((y >= 245) & (z <= 10)).sum(), mid.sum()))
by = np.abs(s[c, 0] - s[c, 1]) <= 10; print("coloured with red and green within 10 of each other (blue or yellow): %d; others: %d, the first at frames %s" % (by.sum(), (~by).sum(), (c[~by][:8] + 1).tolist()))
print("first frame, last frame, coloured, of which blue or yellow, middle greys, black, white")
for k in range(10):
    a, b = round(k * n / 10), round((k + 1) * n / 10); q = c[(c >= a) & (c < b)]; print("%5d %5d %4d %4d %4d %4d %4d" % (a + 1, b, len(q), (np.abs(s[q, 0] - s[q, 1]) <= 10).sum(), mid[a:b].sum(), ((y <= 10) & (z <= 10))[a:b].sum(), ((y >= 245) & (z <= 10))[a:b].sum()))
