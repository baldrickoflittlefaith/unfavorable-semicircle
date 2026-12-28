"""join.py DIR LIST.tsv: which videos hold the same values, and does the table of 629096 run on into BRINE 0?"""
import sys, pathlib, numpy as np
D = pathlib.Path(sys.argv[1]); nm = {l.split("\t")[0]: l.rstrip("\n").split("\t")[4].split("/")[-1][:24] for l in open(sys.argv[2])}
Y = {f.name[:8]: np.load(f).astype(float) for f in sorted(D.glob("*_0.npy"))}; Y = {k: v for k, v in Y.items() if 890000 < len(v) < 910000 and "DELOCK" not in nm[k]}; K = list(Y)
N = 1 << 21; F = {k: np.fft.rfft((v-v.mean())/v.std(), N) for k, v in Y.items()}
print("same values (likeness at best shift), pairs over 0.2:")
for a in range(len(K)):
    for b in range(a):
        c = np.fft.irfft(F[K[a]]*np.conj(F[K[b]]))/min(len(Y[K[a]]), len(Y[K[b]])); p = int(np.argmax(abs(c)))
        if abs(c[p]) > .2: print("  ", nm[K[a]], "=", nm[K[b]], round(float(c[p]), 2), "shift", p if p < N//2 else p-N)
def rows(i, place, a, b):
    y = Y[i]; y = (y-np.median(y))/y.std(); r = y[:len(y)//12*12].reshape(-1, 12)[a:b]; return np.roll(r, -(place-4) % 12 if 0 else -((place-4) % 12), 1)   # begin low at 0
def show(i, place, a, b):
    r = rows(i, place, a, b); m = np.median(r[:len(r)//300*300].reshape(-1, 300, 12), 1); print(nm[i], "rows", a, "to", b)
    for t, c in (("begin mid", 1), ("begin high", 2), ("begin top", 3), ("end high", 6), ("unwind mid", 9), ("unwind high", 10), ("unwind top", 11)): print(f"   {t:11s}", m[:, c].round(2).tolist())
    return m
idx = {v: k for k, v in nm.items()}; e = next(k for k in K if nm[k].startswith("629096")); b0 = "53826dfc"; n = len(Y[e])//12; show(e, 5, 32000, n-15); show(b0, 7, 0, 9000)
for k in K: y = Y[k]; print(nm[k], "values", len(y), "loud from", int(np.flatnonzero(abs(y) > .2*y.std())[0]), "to", int(np.flatnonzero(abs(y) > .2*y.std())[-1]))
print("\nTHE JOIN"); a = show(e, 5, 60000, 75000); b = show("a528366e", 5, 0, 8700)
for t, c in (("begin high", 2), ("end high", 6), ("unwind mid", 9)):
    st = np.abs(np.diff(a[:, c])); j = abs(b[0, c]-a[-1, c]); print(f"  {t}: step across the join {j:.2f}, ordinary steps median {np.median(st):.2f}, 90% under {np.quantile(st, .9):.2f}; share of all pairs of moments (one from each video) at least as near: {(np.abs(b[:, c][:, None]-a[:, c][None]) <= j).mean():.2f}")
