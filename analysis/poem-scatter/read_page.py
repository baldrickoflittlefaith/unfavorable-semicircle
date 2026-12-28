"""read_page.py SCRATCH   Section 1: the whole page of characters from three copies, each measured by itself.   From the project folder:
   OMP_NUM_THREADS=1 nice python3 -B analysis/poem-scatter/read_page.py SCRATCH > analysis/poem-scatter/read_page.txt
Uses the functions of analysis/poem-page/read_one.py. Saves the levels in SCRATCH/levels.npz (used by symbols.py)."""
import sys, glob, os, numpy as np
sys.path.insert(0, "analysis/poem-page"); from read_one import *
A = "archive-org/unfavorablesemicircle_201912/youtube2/"; N = 121784; S = sys.argv[1] + "/levels.npz"
COPY = {"FEND 12": (A + "FEND 12-aHdHjDQxbOo.webm", 0), "FOND": (A + "FOND 0-3a9LSIXuKNc.webm", 87.31), "MAX TEND": (glob.glob("one-offs/second-channel/*MAX_TEND*")[0], 87.35)}
L = {}
for n, (f, t) in COPY.items():
    w, count = sound(f, t); s, level, left, blank, _ = measure(w, N); L[n] = level
    print("%s: %d bytes, %d marks, left over %.3f" % (n, count, (level != 32).sum(), left))
poem = [l.rstrip("\n").split("\t") for l in open("analysis/poem-page/characters.tsv", encoding="utf-8")][1:]
pos = np.array([int(r[4]) for r in poem if len(r[3]) == 1 and 32 < ord(r[3]) < 127]); true = np.array([ord(r[3]) for r in poem if len(r[3]) == 1 and 32 < ord(r[3]) < 127])
V = {}
for n in L:
    ok = np.abs(L[n][pos] * .966 + 1.2 - true) < 2.5; a, b = np.polyfit(L[n][pos][ok], true[ok], 1); V[n] = np.where(L[n] != 32, a * L[n] + b, 32)
    e = V[n][pos][ok] - true[ok]; print("  %s: byte = %.4f x level %+.3f on %d letters, error sd %.3f" % (n, a, b, ok.sum(), e.std())); V[n + " sd"] = e.std()
np.savez(S, **V)
P = {n: characters(L[n]) for n in L}
for n in P: print("%s alone: %d filled places, %d one byte, %d two bytes, %d three bytes; path of %d" % (n, len(P[n]), *[sum((L[n][i] >= lo) & (L[n][i] < hi) for i in P[n].values()) for lo, hi in ((0, 150), (150, 212), (212, 300))], len(track(P[n]))))
u = set().union(*P.values()); a = set.intersection(*map(set, P.values())); print("filled in any copy %d, in all three %d (%.1f%%)" % (len(u), len(a), 100 * len(a) / len(u))); print("filled in some copies only (place: bytes):", [(c, [round(float(V[n][P[n][c]]), 1) if c in P[n] else None for n in P]) for c in sorted(u - a)])
kind = lambda n, c: 1 + (L[n][P[n][c]] >= 150) + (L[n][P[n][c]] >= 212); print("same number of bytes in all three: %d of %d" % (sum(len({kind(n, c) for n in P}) == 1 for c in a), len(a)))
path = {int(r[4]) for r in poem}; one = [c for c in a if all(kind(n, c) == 1 for n in P)]
for name, sel in (("poem's path", [c for c in one if P["FEND 12"][c] in path]), ("scattered", [c for c in one if P["FEND 12"][c] not in path])):
    r = np.array([[round(float(V[n][P[n][c]])) for n in P] for c in sel]); d = np.ptp(r, 1); print("%s, one byte: %d; all three round alike %.1f%%, at least two %.1f%%, all within one step %.1f%%" % (name, len(r), 100 * (d == 0).mean(), 100 * np.mean([len(set(x)) < 3 for x in r]), 100 * (d <= 1).mean()))
# the alphabet page
print("\nalphabet page"); rows = {}
for name, f, t in [("FEND 2", A + "FEND 2-YUMaPwNLWSg.webm", 0)] + [("%s %d" % (n, k + 1), COPY[n][0], t) for n in ("FOND", "MAX TEND") for k, t in enumerate((0, 1312.4, 1471.2))]:
    w, _ = sound(f, t); s = instant(w); lev, left, blank, _ = solve(w, s, 8729 if name[-1] in "1" or name == "FEND 2" else 8740); i = np.flatnonzero(np.abs(lev - 32) > 6)
    best = max(range(len(i)), key=lambda k: sum(((i[k] + 236 * m) in set(i.tolist())) for m in range(35)), default=0); q = [i[best] + 236 * m for m in range(35)]; x = lev[q]; T = np.array([ord(c) for c in "bcdefghijklmnopqrstuvwxyz1234567890"]); aa, bb = np.polyfit(x, T, 1); z = aa * x + bb
    rows[name] = z; print("  %s: marks found at %d of 35 places; other marks %d; error sd %.2f; read as %s" % (name, np.sum(x != 32), len(set(i.tolist()) - set(q)), (z - T).std(), "".join(chr(int(round(v))) if 32 < v < 127 else "?" for v in z)))
m = np.mean(list(rows.values()), 0); print("  mean of all: " + "".join(chr(int(round(v))) for v in m), "largest error %.2f" % np.abs(m - T).max())
