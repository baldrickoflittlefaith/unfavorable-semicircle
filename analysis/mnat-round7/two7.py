"""two7.py : two stages: bytes -> pulse 1 -> cut off at the floor -> filter 2. Filter 2 fitted on play 1, judged on plays 2 and 3"""
from short7 import *
x = left(video(2), 284.49426, 321.1); a, b = 95, 670; F2 = 64
def first(v, Q=P, fl=-.8):
    """v with LAG context on both sides -> cut-off wave, PH samples a value"""
    X = np.c_[rows(v), np.ones(len(v) - 2 * LAG)]; return np.maximum(X @ Q.T, fl).reshape(-1)
def fit2(M, Y, L=F2, ridge=1e-3):
    R = np.c_[np.lib.stride_tricks.sliding_window_view(M, 2 * L + 1)[:, ::-1], np.ones(len(M) - 2 * L)]; y = Y.reshape(-1)[L:-L]; b0 = np.zeros(2 * L + 2); b0[L] = 1; h = b0 + np.linalg.solve(R.T @ R + ridge * len(R) * np.diag(np.r_[np.ones(2 * L + 1), 0]), R.T @ (y - R @ b0)); return h, np.sqrt(((R @ h - y)**2).mean())
def use2(M, h, L=F2): return np.convolve(M, h[:-1], "valid") + h[-1]
if __name__ == "__main__":
    M = first(T[a-LAG:b+LAG])
    for s in (.17, .18, .19):
        for ridge in (1., .1, 1e-2, 1e-3):
            Ys = [grid(x, 1 + s / 200, 200, 767, o)[a:b] for o in (1528, 3827, 6132)]; h, e = fit2(M, Ys[0], ridge=ridge)
            print("start %.2f ridge %g: fit %.3f | plays 2, 3: %.3f %.3f" % (s, ridge, e, *[np.sqrt(((use2(M, h) - Y.reshape(-1)[F2:-F2])**2).mean()) for Y in Ys[1:]]), flush=True)
    f = np.fft.rfft(np.roll(np.r_[h[:-1], np.zeros(512 - 129)], -F2)); print("filter 2 by pitch (values a second = 1):", " ".join("%.2f:%.2f" % (k / 64, abs(f[k])) for k in range(0, 257, 12)))
    np.savez(TMP + "h2.npz", h=h)
