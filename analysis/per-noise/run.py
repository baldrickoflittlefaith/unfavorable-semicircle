"""Fits all models to the made pictures and to PER and reads the marks of CHECKS.txt.   python -B run.py MADE.npz SET > result-SET.txt   (about 40 minutes)"""
import sys, numpy as np
from models import *
Z = np.load(sys.argv[1]); K = Z["kind"]; per = Z["per"][None]; Y = np.r_[Z["after"], per]; F = list(FAMILY); G = np.isin(K, ["one octave", "octaves", "slice"]); fine = K == "fine"; main = ~fine
def look(Y, title, **k):
    E, S = fit(Y, **k); f = families(E); e = f[-1]; print("  %-42s" % title, "  ".join("%s %.2f" % (n, v) for n, v in zip(F, e)), "| best single:", NAMES[E[-1].argmin()], "spacing %.2f" % S[-1, E[-1].argmin(), 0]); return E, S, f
print("PER, left-out error in levels:"); E, S, f = look(Y, "budget A, 110 numbers"); np.savez(sys.argv[1].replace(".npz", "-fits.npz"), E=E, S=S)
def margin(f, i): return np.log(np.delete(f, i, 1).min(1) / f[:, i])
best = f.argmin(1)
print("\nBEST FAMILY OF THE MADE PICTURES, budget A (%), and the middle left-out error of each family"); print("%-11s" % "kind", *["%9s" % n for n in F], "|", *["%9s" % n for n in F])
for k in dict.fromkeys(K): q = np.flatnonzero(K == k); print("%-11s" % k, *["%9.0f" % (100 * np.mean(best[q] == i)) for i in range(5)], "|", *["%9.2f" % v for v in np.median(f[q], 0)])
for i, n, true in ((0, "GRADIENT", G), (1, "VALUE", K == "value")):
    m = margin(f, i); o = main & ~true; t = np.flatnonzero(true); hit = [np.mean(best[:-1][K == k] == i) for k in dict.fromkeys(K[true])]; false = np.mean(best[:-1][o] == i); ok = min(hit) >= .8 and false <= .05
    print("\n%s  mark 1: rightly classed %s; others classed so %.1f%% of %d -> %s" % (n, ", ".join("%.0f%%" % (100 * h) for h in hit), 100 * false, o.sum(), "PASSED" if ok else "FAILED"))
    print("  PER: error %.2f; made pictures of this family: middle %.2f, 95%% below %.2f, 99%% below %.2f, highest %.2f; share of them above PER %.3f" % (f[-1, i], np.median(f[t, i]), *np.quantile(f[t, i], [.95, .99]), f[t, i].max(), np.mean(f[t, i] >= f[-1, i])))
    print("  PER: margin %.3f; others: 95%% below %.3f; this family: middle %.3f, lowest %.3f" % (m[-1], np.quantile(m[:-1][o], .95), np.median(m[t]), m[t].min()))
    print("  mark 2 (is):", best[-1] == i and m[-1] > np.quantile(m[:-1][o], .95) and f[-1, i] <= np.quantile(f[t, i], .95), "  mark 3 (is not):", f[-1, i] > np.quantile(f[t, i], .99))
s = Z["setting"][:, 0]; print("\nGRADIENT kinds by spacing of the first grid: share classed GRADIENT")
for a, b in ((2.5, 3), (3, 3.5), (3.5, 4), (4, 5), (5, 6), (6, 8.01), (8.01, 12), (12, 16.01)): q = (G | fine) & (s >= a) & (s < b); print("  %.1f to %.1f pixels: %3.0f%% of %d" % (a, b, 100 * np.mean(best[:-1][q] == 0), q.sum())) if q.any() else None
print("\nPLANNED SECOND LOOKS, PER only"); y = per; look(y, "budget B, 50 numbers", budget=50); look(y, "without pixels of 230 and more", keep=np.flatnonzero(per[0] < 230))
for g in (2.2, 1 / 2.2): t = 235 * (y / 235) ** g; look((t - t.min()) / np.ptp(t) * np.ptp(y), "brightness to the power %.2f" % g)
look(y, "parts of 2 x 2 pixels left out", P=parts(block=2))
