"""C1 whole disc, and the order controls (slid by one, shuffled 20 times) for C1 and C2.  from the project folder: PYTHON -B whole.py > whole.txt"""
import glob; from f7 import *
# "plane > sub5" and "cube > sub3 > half z-" are kept under another name (an exact repeat); their faces are the first 1,024 and 192 of the lists used here
def get(name):
    for f in sorted(glob.glob(H + "/w/lists-*.npz")):
        Z = np.load(f); i = np.flatnonzero(Z["names"] == name)
        if len(i): o = np.r_[0, np.cumsum(Z["n"])]; return Z["mid"][o[i[0]]:o[i[0] + 1]].astype(float)
def sim(M, m): D, d = M - M.mean(0), m - m.mean(0); t = np.linalg.svd(D.T @ d)[1].sum(); return np.sqrt(max((D ** 2).sum() - t ** 2 / (d ** 2).sum(), 0) / len(M))
def lin(M, m): D, d = M - M.mean(0), m - m.mean(0); u, s, _ = np.linalg.svd(d, full_matrices=False); u = u[:, s > 1e-4 * s[0]]; return np.sqrt(((D - u @ (u.T @ D)) ** 2).sum() / len(M))
def show(t, a, n, name, w, fit):
    m = get(name)
    if m is None: print(t, "| list not kept (repeat of another):", name); return
    X = r3(a, n); M = X.mean((0, 2)); s = noise(X); e = fit(M, m[w:w + n]); sl = [fit(M, m[w + d:w + d + n]) for d in (-1, 1) if w + d >= 0 and w + d + n <= len(m)]; sh = min(fit(M, rng.permutation(m[w:w + n])) for _ in range(20)); sp = np.sqrt(((M - M.mean(0)) ** 2).sum(1).mean()); print(f"{t} | {name} @ {w}, {len(m)} faces | miss {e:.3f} = {e / s:.2f} x noise, explained {1 - e ** 2 / sp ** 2:.1%} | slid by one {[round(float(v / e), 2) for v in sl]} x the miss | shuffled, best of 20, {sh / e:.2f} x")
show("disc F, 160", 23551, 160, "plane > sub5 > extrude", 0, sim); show("disc F, 1,024", 23551, 1024, "plane > sub5 > extrude", 0, sim); show("disc F, 2,048 (both sides)", 23551, 2048, "plane > sub5 > extrude", 0, lin)
show("half cube, 160", 25727, 160, "cube > sub3 > half z- > solid 1.41", 0, sim); show("half cube, 192", 25727, 192, "cube > sub3 > half z- > solid 1.41", 0, sim); show("half cube, 416", 25727, 416, "cube > sub3 > half z- > solid 1.41", 0, sim)
