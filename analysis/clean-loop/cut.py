"""cut.py : a steady tone cut hard at both ends, then sampled at 300 a second, against loops of 3 to 6 characters (CHECKS.txt, added after 2a). Usage as grid.py > cut.txt"""
from texts import *
def tonecut(cp, step=.05, fine=30):
    st = cp.stats(cp.z)[2]; k = np.arange(K_)[:, None] / R; T = .012; dt = 1 / (R * fine); u = np.arange(-3 * fine, (K_ + 3) * fine) * dt; P = cp.p((k - u[None]) * R) / fine; w = 2 * np.pi * u / T; C = [np.cumsum(P * f[None], 1) for f in (np.ones(len(u)), np.cos(w), np.sin(w))]; best = []
    a = np.flatnonzero((u > -2 / R) & (u < 2.5 / R)); e = np.flatnonzero((u > (K_ - 2.5) / R) & (u < (K_ + 2.) / R)); G = cp.GB[2]
    for i in a[::2]:
        for j in e[::2]:
            W = np.stack([c[:, j] - c[:, i] for c in C], 1); h = W.T @ G @ W; r = W.T @ st[0]; v = np.linalg.solve(h, r); best.append((st[1] - v @ r, u[i] + dt / 2, u[j] + dt / 2, v))
    best.sort(key=lambda q: q[0]); m, a, e, v = best[0]; return np.sqrt(m / len(cp.t)), a, e, v
if __name__ == "__main__":
    for c in ((0, "rar"), (1, "rar"), (0, "webm"), (1, "webm")):
        cp = Copy(c); m, a, e, v = tonecut(cp); print("CLEAN %d %s: tone cut hard: misfit %.3f; begins %+.2f ms after the first value at 300 a second, ends at %.2f ms (%.3f rounds); constant %.2f, height %.3f, phase at the start %.0f deg" % (*c, m, a * 1e3, e * 1e3, (e - a) / .012, v[0] + 128, np.hypot(v[1], v[2]), np.degrees(2 * np.pi * a / .012 - np.arctan2(v[2], v[1])) % 360), flush=True)
