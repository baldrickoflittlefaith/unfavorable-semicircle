"""What is left of UPRIGHT when DELOCK's opening still (frames 0 to 90) is taken away, with plants; then frame by frame. python -B left.py RAR WORK ; after opening.py ... 0-90. marks: CHECKS.txt, tests 1c and 1d."""
import sys; from lib import *; import upright as U; from scipy.ndimage import correlate
W = U.W; u = np.load(W + "/upright2.npz"); e = u["e"]; U.d = e; p = u["WebM_p"]; A = u["WebM_A"]; Xs = taps(e, p); h, c = ridge(Xs, A.ravel()); k = rising(Xs @ h + c, A.ravel())
full = np.zeros((362, 2)); full[U.ix] = u["WebM_s"]; full[U.ix[:-1] + 1] = u["WebM_s"][:-1]
V = []
for q in full: t = lay(e, (p[0], p[1], p[2], p[3] - q[0] / p[0], p[4] - q[1] / p[1]), n=56); V.append(k(correlate(t, h.reshape(7, 7))[3:53, 3:53] + c))
V = np.array(V); V[132:165] = 130; n0 = U.study(U.packed(V, 36535, "p2")[U.ix], "plant, DELOCK's opening alone", tuple(p)); un = [1 - share(u[q + "_A"], u[q + "_Q"][2]) for q in ("WebM", "MP4")]; print(f"unexplained {un[0]:.3f} (WebM) {un[1]:.3f} (MP4), plant {n0['un']:.3f}: {un[0] / n0['un']:.1f} times")
print("filter x100:"); print(np.round(h.reshape(7, 7) * 100).astype(int))
