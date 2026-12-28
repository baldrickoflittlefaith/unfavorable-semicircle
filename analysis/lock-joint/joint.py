"""joint.py : the measure of CHECKS.txt. Programs are read as bytes, never run; only scores are printed."""
import os; os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, numpy as np
from scipy.sparse import csr_matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import coverage as C
R = 48000; FS = 2400; LAGS = np.arange(-.6, .61, .2); PAD = 40
CLOCK = {"H": (5.936 / 8000, 1500., .950), "D": (21119.68 / 8000, R / C.P, .803)}       # time of the first value, values a second, low-pass
def passages():
    free = C.runs(~C.used(C.D, ("PLACE", "SCORE")) & (C.g >= C.DOOM[0]) & (C.g < C.DOOM[1])); return [round(a + k, 2) for a, b in free if b - a >= 1 for k in range(int(b - a + 1e-6))]
n = FS; tt = np.arange(n) / FS; W = np.sin(np.pi * (np.arange(n) + .5) / n) ** .5; fr = np.arange(100, 731); F = np.exp(-2j * np.pi * np.outer(fr, tt)) * W
B2 = lambda v: np.concatenate([v.real, v.imag]); F2 = B2(F).T.copy()
def kernels(role, t, clock=CLOCK):
    """matrix that turns bytes k0.. (counted in playing order) into the band of the passage, one for each shift"""
    t0, rate, cut = clock[role]; k0 = int(np.floor((t - t0) * rate)) - PAD; m = int(np.ceil(rate)) + 2 * PAD + 2; out = []
    for lag in LAGS:
        u = (t + tt - t0) * rate - lag - k0; j = np.floor(u).astype(int)[:, None] + np.arange(-PAD + 1, PAD + 1); x = u[:, None] - j; ok = (j >= 0) & (j < m)
        k = cut * np.sinc(cut * x) * np.cos(np.pi * x / 2 / PAD) ** 2; k = csr_matrix((k[ok], (np.broadcast_to(np.arange(n)[:, None], j.shape)[ok], j[ok])), (n, m)); out.append((k.T @ F2).T.astype(np.float32))
    return k0, m, np.stack(out)
def rows(z, starts, m):
    i = starts[:, None] + np.arange(m); return np.where((i >= 0) & (i < len(z)), z[np.clip(i, 0, len(z) - 1)], 128).astype(np.float32) - 128
def waves(K, z, starts, m): return np.stack([rows_ @ k.T for rows_ in [rows(z, starts, m)] for k in K]).astype(float)        # shifts x candidates x band
def gains(y, Y, X):
    """y: band of the sound; Y: shifts x band of the given file; X: shifts x candidates x band. Gain of each candidate, both factors not below 0"""
    yy = y @ y; Yy = Y @ y; YY = (Y * Y).sum(1) + 1e-9; base = np.maximum(Yy, 0) ** 2 / YY / yy; Xy = X @ y; XX = (X * X).sum(2) + 1e-9; best = np.full(X.shape[1], base.max())
    for i in range(len(Y)):
        XY = X @ Y[i]; det = XX * YY[i] - XY ** 2; det = np.maximum(det, 1e-6 * XX * YY[i]); a = (Xy * YY[i] - XY * Yy[i]) / det; b = (Yy[i] * XX - XY * Xy) / det
        r = np.where((a > 0) & (b > 0), (a * Xy + b * Yy[i]) / yy, np.where(a > 0, np.maximum(Xy, 0) ** 2 / XX / yy, base[i])); best = np.maximum(best, r.max(0))
    return best - base.max(), base.max()
def band(sound, t):                                              # sound: samples of one side at 48,000 a second
    a = int(round(t * R)) - 200; v = np.asarray(sound[a:a + R + 400], float); v -= v.mean(); k = R // FS; f = np.fft.rfft(v, 48000 * 2); fq = np.fft.rfftfreq(96000, 1 / R); f[fq > 1100] = 0; v = np.fft.irfft(f, 96000)
    off = t * R - a; return B2(F @ np.interp(off + np.arange(n) * k, np.arange(96000), v))
def wrong(rng, z, k0, m, role):
    out = []
    while len(out) < 200:
        s = k0 + int(rng.integers(-200000, 200001)) if len(out) < 100 and k0 + m < len(z) else int(rng.integers(0, len(z) - m))
        if abs(s - k0) > 5000 and 0 <= s < len(z) - m: out.append(s)
    return np.array(out)
def run(sound, given, cands, role, others, times, level, clock=CLOCK, seed=1, save=None):
    """given: bytes of the file taken as known; cands: (name, bytes, places by which its tested place is moved); others: name -> bytes. Rows: candidate, second, gain at its place, best of 200 wrong places, best of the other
    programs, share explained by the given file alone, share of the calculated power, found"""
    g = "D" if role == "H" else "H"; out = []; rng = np.random.default_rng(seed)
    for t in times:
        y = band(sound, t); k0, m, K = kernels(role, t, clock); q0, q, G = kernels(g, t, clock); Y = waves(G, given, np.array([q0]), q)[:, 0]; py = level[g] ** 2 * (Y[len(LAGS) // 2] ** 2).sum()
        E = {o: gains(y, Y, waves(K, z, rng.integers(0, len(z) - m, 40), m))[0].max() for o, z in others.items()}
        for c, (name, z, at) in enumerate(cands):
            X = waves(K, z, np.r_[k0 + at, wrong(rng, z, k0 + at, m, role)], m); v, base = gains(y, Y, X); px = level[role] ** 2 * (X[len(LAGS) // 2, 0] ** 2).sum(); e = max(x for o, x in E.items() if o != name)
            out.append((c, t, v[0], v[1:].max(), e, base, px / (px + py + 1e-9), int(v[0] > max(v[1:].max(), e, 1e-6))))
        if save: np.savetxt(save, out, "%d %.2f %.5f %.5f %.5f %.4f %.4f %d", header="candidate second gain best_wrong_place best_other_program explained_by_given calculated_share found")
    return np.array(out)
def levels(sound, files, times, clock=CLOCK):
    r = []
    for t in times:
        y = band(sound, t); w = []
        for role in "HD": k0, m, K = kernels(role, t, clock); w.append(waves(K, files[role], np.array([k0]), m)[3, 0])
        c, *_ = np.linalg.lstsq(np.stack(w, 1), y, rcond=None); r.append((*c, 1 - ((y - np.stack(w, 1) @ c) ** 2).sum() / (y @ y)))
    return np.array(r)
def load(f, top=None): d = np.fromfile(f, np.uint8); return d[:top][::-1]
