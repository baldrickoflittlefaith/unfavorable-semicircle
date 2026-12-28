"""coordinator_check.py : written apart from score.py. How many letters of the poem come out right from ONE copy (FEND 5) with FEND 10's clicks as ruler, without and with removal of the smear?
Heights: low-pass at 50 Hz, one value every 441 samples, at the instant where FEND 10's clicks stand highest. Ruler: line through the 25 clicks b to z against 98 to 122, height above the page's own blank.
Smear: shape of a lone click, averaged over FEND 10's clicks; removed from FEND 5 by a damped division of the spectra (one linear step; the project's program works differently).
The letters are found on the page by the known text: a letter lies r rows of 235 and about as many places on as the text says. This uses the words, so it flatters every method alike;
the same search with the letters of the poem in shuffled order (rng 1 to 5) shows by how much."""
import numpy as np, subprocess, glob, re
R = 44100; W = 441
def load(n):
    f = glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/" + n + "-*.webm")[0]
    x = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-map","0:a:0","-ac","1","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout, np.float32).astype(np.float64)
    n = len(x); X = np.fft.rfft(x); X[np.fft.rfftfreq(n, 1/R) > 50] = 0; return np.fft.irfft(X, n)
a, p = load("FEND 10")[:int(87.2*R)], load("FEND 5")[:int(1217.7*R)]      # the pages end here (measure.txt); silence follows, which stands higher than any click
def clicks(h):
    b = np.median(h); g = h - b; top = .12*g[10:-10].max(); k = [i for i in np.flatnonzero(g > top) if 10 <= i < len(g)-10 and g[i] == g[i-5:i+6].max()]; return b, g, k
best = max(range(0, W, 7), key=lambda d: (lambda t: np.mean(t[1][t[2]][:25]) if len(t[2]) >= 25 else 0)(clicks(a[d::W])))
b, g, k = clicks(a[best::W]); k = k[:25]; print("instant", best, "| clicks", len(k), "| spacing", sorted(set(np.diff(k))))
s, o = np.polyfit(g[k], np.arange(98, 123), 1); print("ruler: a blank comes out as %.1f (32 expected)" % o)
shape = np.mean([g[i-8:i+30]/g[i] for i in k if i+30 < len(g)], 0); shape[np.abs(shape) < .01] = 0; print("shape of a click from 3 before to 6 after:", np.round(shape[5:15], 2))
h = p[best::W]; h = h - np.median(h); n = len(h); H = np.zeros(n); H[(np.arange(38)-8) % n] = shape; F = np.fft.rfft(H)
clean = np.fft.irfft(np.fft.rfft(h)*F.conj()/(np.abs(F)**2+.003), n)
text = open("analysis/poem-page/uncorrected.txt").read()
poem = """By the swing of the square man
the tide of the seawater
seeps beneath the hidden rock
In the murkiness a generation will soon arrive
Violet orange often
gives rise to the the blue moon of yesteryear
A day in a drop, is an ocean in a monsoon
To generate clouds a storm becomes frightened.
A synchronized system is well distilled.
While, truth is carefully allocated
Such is a message of a simple thing.
A source of lost ancient wishes.
The time of tommorow is the bed of tracks
Hidden best of all is the distortion in flesh
The aggregate is abrasive, the
A time for new ages, comes wind of silence
For the lost past, is a answer to hope
The future has penmanship,
Ink of its work has already been split."""
L = [(i, ord(c)) for i, c in enumerate(poem) if c not in " \n"]; print("letters and punctuation marks:", len(L))
def score(v, letters):
    c = np.array([x[1] for x in letters]); pos = np.arange(n); cost = np.minimum(np.abs(v-c[0]), 8); back = []
    for j in range(1, len(letters)):
        d = letters[j][0]-letters[j-1][0]; bst = np.full(n, 1e9); who = np.zeros(n, int)
        for r in range(0, 5):
            for e in range(0, 4) if d < 2 else range(-1, 8):
                m = 235*r+d+e
                if m < 1: continue
                t = np.full(n, 1e9); t[m:] = cost[:-m]+.4*abs(e)+.4*abs(r-d); u = t < bst; bst[u] = t[u]; who[u] = m
        back.append(who); cost = bst+np.minimum(np.abs(v-c[j]), 8)
    q = int(cost.argmin()); P = [q]
    for w in back[::-1]: q -= w[q]; P.append(q)
    P = np.array(P[::-1]); r = np.round(v[P]); return int((r == c).sum()), P[0], v[P]-c
rng = lambda s: np.random.default_rng(s)
for name, v in (("recipe, no smear removal", h*s+o), ("smear removed", clean*s+o)):
    r, start, dev = score(v, L); sh = []
    for q in range(1, 6):
        c = rng(q).permutation([x[1] for x in L]); sh.append(score(v, [(x[0], int(y)) for x, y in zip(L, c)])[0])
    print("%s: %d of %d right | first letter at place %d | middle error %.2f, usual size %.2f | shuffled letters: %s" % (name, r, len(L), start, np.median(dev), np.median(np.abs(dev)), sh))
# Added after the first run. The division above fails: it amplifies what was lost near 50 Hz (kept for the record). Instead the marks are found (greedy, no text used) and fitted together by least squares
# with the shape of a lone click from 100 before to 100 after, measured on FEND 10.
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsqr
K = [i for i in k if 100 <= i < len(g)-101]; sh = np.mean([g[i-100:i+101]/g[i] for i in K], 0); print("full shape from", len(K), "clicks")
found = np.zeros(n, bool); amp = np.zeros(n); rest = h.copy()
for level in (60, 40, 25, 15, 10, 7):
    lim = level/s
    for _ in range(12):
        peak = np.flatnonzero((np.abs(rest) > lim) & ~found)
        if len(peak) == 0: break
        peak = [i for i in peak if np.abs(rest[i]) == np.abs(rest[max(0, i-2):i+3]).max()]
        found[peak] = True; q = np.flatnonzero(found); r = (q[None]+np.arange(-100, 101)[:, None]); c = np.repeat(np.arange(len(q))[None], 201, 0); z = np.repeat(sh[:, None], len(q), 1); ok = (r >= 0) & (r < n)
        M = coo_matrix((z[ok], (r[ok], c[ok])), (n, len(q))).tocsr(); y = lsqr(M, h, iter_lim=60)[0]; rest = h-M@y
fit = np.zeros(n); fit[q] = y; print("marks found:", len(q))
G2 = np.array([g[i] for i in k]); r, start, dev = score(fit*s+o, L)
print("smear removed by fitting the marks: %d of %d right | first letter at place %d | middle error %.2f, usual size %.2f" % (r, len(L), start, np.median(dev), np.median(np.abs(dev))), "| shuffled letters:", [score(fit*s+o, [(x[0], int(y)) for x, y in zip(L, rng(q_).permutation([x[1] for x in L]))])[0] for q_ in (1, 2, 3)])
# Added after the 266: all values lie about half a step too high there, on the border of rounding. So the scatter is measured apart from the constant offset, for both versions alike:
# the middle error over all letters is subtracted from each (this uses the words, for a single number), and the count is repeated. Also the level of the blanks left over by the fit.
print("level of the blanks after the fit: %.3f steps" % (np.median(rest)*s))
for name, v in (("no smear removal", h*s+o), ("smear removed by fitting", fit*s+o)):
    r, start, dev = score(v, L); e = dev-np.median(dev); print("%s, constant offset taken out: %d of 570 within half a step; middle half of the errors spans %.2f steps" % (name, (np.abs(e) < .5).sum(), np.subtract(*np.percentile(e, (75, 25)))))
