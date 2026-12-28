"""DIFF against the real Gettysburg Address (public/gettysburg.txt, Project Gutenberg #4): letters read wrong, and whether the error in red and
blue depends on the green (a wrong colour rule would show) or carries a message of its own."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
a = undo_rate(raw601(ARCH + "♐DIFF.webm", "diff"))[0][1:]; t = open(HERE + "/public/gettysburg.txt", "rb").read(); t = t.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"); i = t.index(b"Four score"); b = np.frombuffer(t[i:i + 1024], np.uint8)
hi, lo = b >> 4, b & 15; q = np.rint(a[:, [0, 2]] / 16).astype(int); c = q[:, 0] * 16 + q[:, 1]; print("letters read right:", int((c == b).sum()), "of 1024; first half right", int((q[:, 0] == hi).sum()), "second half right", int((q[:, 1] == lo).sum()))
g = a[:, 1]
for nm, x, h in (("red", a[:, 0], hi), ("blue", a[:, 2], lo)):
    e = x - 16. * h; X = np.stack([np.ones(1024), h, g], 1); w = np.linalg.lstsq(X, x, rcond=None)[0]; r = x - X @ w; print(nm, "error: mean %.2f, spread %.2f; best fit = %.2f + %.2f x half + %.3f x green, spread left %.2f" % (e.mean(), e.std(), *w, r.std()), "| error against green %.3f" % np.corrcoef(e, g)[0, 1], "| against error of the letter before %.3f" % np.corrcoef(e[1:], e[:-1])[0, 1])
print("ends in the middle of the sentence, at:", repr(bytes(b[-40:]))); print("next letters would be:", repr(t[i + 1024:i + 1060]))
# known letters: does green = something of the letter? each letter value's greens should be even if not
u = [np.unique(b, return_counts=True)]; v = [(chr(k), int(n), g[b == k].mean(), g[b == k].std() / np.sqrt(n)) for k, n in zip(*u[0]) if n >= 15]; z = [(m - 127.5) / s for _, _, m, s in v]; print("mean green per letter, distance from the middle in spreads:", [(k, round(x, 1)) for (k, *_), x in zip(v, z)], "sum of squares %.1f for %d letters" % (sum(x * x for x in z), len(z)))
gi = np.rint(g).astype(int).clip(0, 255); P8 = np.unpackbits(gi.astype(np.uint8)[:, None], axis=1); T8 = np.unpackbits(b[:, None], axis=1); C = np.corrcoef(P8.T, T8.T)[:8, 8:]; print("bits of green against bits of the letter: strongest link %.3f of 64 (chance for the best of 64 about 0.085)" % np.nanmax(np.abs(C)))
