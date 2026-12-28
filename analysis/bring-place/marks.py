"""python marks.py FITS.npy ... : marks M1 and M2 of CHECKS.txt for one search (several files = scale ranges of the same search)."""
from search import *
def marks(files, name, X=AX, Y=AY, half=AH, cell=25e3 * K, show=3):
    r = np.concatenate([np.load(f) for f in files]); n = int(round(2 * half / cell)); c = np.clip(((r[:, 4] - X + half) // cell), 0, n - 1) * n + np.clip(((Y + half - r[:, 5]) // cell), 0, n - 1); S = np.zeros(len(r)); top = {}
    for q in (0, 1):                                                          # the two halves share one yardstick
        k = r[:, 0] == 0 if q == 0 else r[:, 0] > 0
        for s in np.unique(r[:, 1]):
            i = np.flatnonzero(k & (r[:, 1] == s)); m = np.full(n * n, -np.inf); np.maximum.at(m, c[i].astype(int), r[i, 6]); m = m[np.isfinite(m)]; md = np.median(m); sp = 1.4826 * np.median(np.abs(m - md)); S[i] = (r[i, 6] - md) / max(sp, .004)
    say = lambda i: "%.1f m, turn %d, mirrored %d, %.3f N %.3f W, likeness %.3f, other half %.3f, %.1f spreads" % (r[i, 1], r[i, 2], r[i, 3], *(lambda p: (p[0], -p[1]))(unmerc(r[i, 4], r[i, 5])), r[i, 6], r[i, 7], S[i])
    A = np.full(n * n, -np.inf); H = np.full(n * n, -np.inf); at = {}
    for a in np.unique(c).astype(int):
        i = np.flatnonzero((c == a) & (r[:, 0] == 0)); A[a] = S[i].max() if len(i) else -np.inf; at[a] = i[S[i].argmax()] if len(i) else None
        for q in (1, 2):
            j = np.flatnonzero((c == a) & (r[:, 0] == q)); j = j[S[j].argsort()[::-1][:20]]
            if len(j) and r[j, 7].max() > H[a]: H[a] = r[j, 7].max(); at["h%d" % a] = j[r[j, 7].argmax()]
    o = np.argsort(A)[::-1]; f = np.isfinite(A); print("%s: %d areas, scales %.1f to %.1f m. Whole picture: best area %.1f spreads, second %.1f, middle %.1f" % (name, f.sum(), r[:, 1].min(), r[:, 1].max(), A[o[0]], A[o[1]], np.median(A[f])))
    for a in o[:show]: print("    " + say(at[a]))
    o = np.argsort(H)[::-1]; h = H[np.isfinite(H)]; sp = h.std(); rest = np.sort(h)[:-1]; print("  Held out: best area %.3f, second %.3f, middle %.3f, spread %.3f: the best is %.1f spreads above the middle" % (H[o[0]], H[o[1]], np.median(h), rest.std(), (H[o[0]] - np.median(h)) / rest.std()))
    for a in o[:show]: print("    " + say(at["h%d" % a]))
    return A, H
if __name__ == "__main__": marks([WORK + "/fits/" + f for f in sys.argv[2:]], sys.argv[1])
