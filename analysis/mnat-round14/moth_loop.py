"""Tests 3j and 3k: MOTH's lines as resonances of a phaser with feedback. Run with scipy: python -B moth_loop.py"""
import sys, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); from moth_turn import *
from scipy.signal import welch
from scipy.ndimage import uniform_filter1d
NF = 16384; F = np.fft.rfftfreq(NF, 1 / SR); U = np.pi * F[1:-1] / SR; TU = np.tan(U); CS = np.exp(np.linspace(np.log(.002), np.log(.6), 1200)); band = (F[1:-1] > 100) & (F[1:-1] < 15000)
def spectrum(y):
    p = 10 * np.log10(welch(y, SR, nperseg=NF)[1][1:-1] + 1e-16); lf = np.log(F[1:-1]); g = np.linspace(lf[0], lf[-1], 3000); q = np.interp(g, lf, p); return p - np.interp(lf, g, uniform_filter1d(q, 500))
def basis(N, d):                                                   # cosine of the loop's phase, one row for each c; averaged evenly in phase
    ph = 2 * N * np.arctan(TU[None, band] / CS[:, None]) + 2 * d * U[band]; w = np.gradient(ph, axis=1); w = np.where(w < 1.0, w, 0); return np.cos(ph), w
def table(S, N, d):                                                # S: moments x pitch. Height on whole turns minus height on half turns
    C, w = basis(N, d); on = w * (C > .8); off = w * (C < -.8); return (on @ S[:, band].T) / np.maximum(on.sum(1), 1e-9)[:, None] - (off @ S[:, band].T) / np.maximum(off.sum(1), 1e-9)[:, None], np.minimum(on.sum(1), off.sum(1)) > 1.2
def read(A, B, name, show=8):
    R = []; n = len(A); per = {}
    for d in (0, 1, 2, 3):
        for N in range(2, 41):
            a, ok = table(A, N, d); b, _ = table(B, N, d)
            for s in (1, -1):
                v = np.where(ok[:, None], s * a, -99); j = v.argmax(0); r = s * b[j, np.arange(n)]; per[N, d, s] = r; R.append((r.mean(), N, d, "+" if s > 0 else "-", j))
    R.sort(key=lambda r: -r[0]); M = np.array(list(per.values())); K = list(per); w = [K[i] for i in M.argmax(0)]
    print(f"{name}: right channel, dB: " + "; ".join(f"{r[1]} stages, {r[2]} late, {r[3]} {r[0]:.2f}" for r in R[:show])); print("   best moment by moment:", {k: w.count(k) for k in sorted(set(w), key=lambda k: -w.count(k))}, flush=True); return R
def loop_plant(N, d, cs, seed, fb=.6, D=4):
    rng = np.random.default_rng(seed); O = [[], []]
    for c in cs:
        z = np.exp(2j * U); g = (1 - c) / (1 + c); H = np.exp(-1j * (2 * N * np.arctan(TU / c) + 2 * d * U)); G = np.abs((1 + H) / 2 / (1 - fb * H))
        for k in (0, 1): X = np.fft.rfft(rng.standard_normal(D * SR)); y = np.fft.irfft(X * np.interp(np.fft.rfftfreq(D * SR, 1 / SR), F[1:-1], G), D * SR); O[k].append(spectrum(np.clip(y, -1, 1)))
    return [np.array(o) for o in O]
if __name__ == "__main__":
    x = load(V["MOTH 0 WebM"], 6900.0, 679); T = np.arange(5, 671, 18.); S = [np.array([spectrum(x[int((t + .4928 - 2) * SR):int((t + .4928 + 2) * SR), k]) for t in T]) for k in (0, 1)]
    cs = np.exp(np.linspace(np.log(.005), np.log(.25), 12)); read(*loop_plant(10, 0, cs, 1), "planted 10 stages, 0 late", 3); read(*loop_plant(12, 1, cs, 2), "planted 12 stages, 1 late", 3); read(*loop_plant(24, 1, cs, 3), "planted 24 stages, 1 late", 3)
    print(len(T), "moments"); R = read(*S, "MOTH 0"); r = next(r for r in R if r[1:4] == (24, 1, "+")); print("24 stages, 1 late, +:", round(r[0], 2), "place", R.index(r) + 1)
    c = []                                                         # finer c for the course, both channels together
    T2 = np.arange(3, 675, 4.); S2 = np.array([spectrum(x[int((t + .4928 - 1.5) * SR):int((t + .4928 + 1.5) * SR), k]) for k in (0, 1) for t in T2]); a, ok = table(S2, 24, 1); a = a[:, :len(T2)] + a[:, len(T2):]; j = np.where(ok[:, None], a, -99).argmax(0); c = CS[j]
    def model(q, t, T0): L = (1 + np.cos(2 * np.pi * q[0] / 1000 * (T0 - np.abs(t - T0)) + np.radians(q[1]))) / 2; h = q[2] / 255 * np.expm1(4 * L) / np.expm1(4); return np.clip(h / (2 - h), 1e-6, None)
    def one(m, name, turn):
        def e(q): return np.minimum(np.abs(np.log(model(q, T2[m], q[3] if turn else 1e4) / c[m])), .3).mean()
        if not turn: f = lambda q: np.minimum(np.abs(np.log(model(q, T2[m], 1e4) / c[m])), .3).mean()
        best = min((minimize(e, [f0, p0, d0, 361.8], method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-5, fatol=1e-7)) for f0 in (.9, 1., 1.1) for p0 in (0, 10) for d0 in (90, 100, 110)), key=lambda r: r.fun).x; er = np.abs(model(best, T2[m], best[3] if turn else 1e4) / c[m] - 1); print(f"{name}: rounds in 1,000 s {best[0]:.4f}, phase {best[1]:.2f}, depth {best[2]:.2f}" + (f", turn {best[3]:.2f} s" if turn else "") + f"; middle error of c {np.median(er):.2%}, moments within 5%: {(er < .05).mean():.0%}"); return best
    one(T2 < 358, "first half", False); q = one(T2 < 999, "whole, mirrored", True); print("second half under the whole course, middle error:", f"{np.median(np.abs(model(q, T2[T2 > 366], q[3]) / c[T2 > 366] - 1)):.2%}")
    print("c every 40 s, read and calculated:", [(int(t), round(float(a), 4), round(float(b), 4)) for t, a, b in zip(T2[::10], c[::10], model(q, T2[::10], q[3]))])
