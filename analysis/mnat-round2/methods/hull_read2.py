"""hull_read2.py HULL.mp4 OUT.npy : as hull_read.py for the one good copy, but the shape of a single value in the sound is learnt from the sound itself (three turns: read, fit the shape on the samples inside the limits, read again).
Marks: CHECKS.txt, test 2. Method after mnat (src/verify/hull_ue4.rs, MIT licence, Copyright (c) 2026 MaheshNat); the learnt shape is new."""
import sys, numpy as np
sys.argv = [sys.argv[0], sys.argv[2], sys.argv[1]]; exec(open("analysis/mnat-round2/methods/hull_read.py").read().rsplit("main()", 1)[0])
x, r = load(sys.argv[2]); T = 5480.85 / 44100; NBL = 22079; TP = 24
def grid(d): return at(x, (T + d + np.arange(NBL * OS) / (RATE * OS)) * r) * 128 + 128
z = grid(0.); shape = None
def setH(sh):                                                                              # sh[j]: height at (j - TP*OS)/OS values from the middle
    s = np.zeros(n); j = np.arange(len(sh)) - TP * OS; s[j % n] = sh; return np.fft.rfft(s)
def solve2(z, Hc, off, it=500, pull=.02):
    L = float(np.max(sum(abs(np.interp((np.arange(n // 2 + 1) + k * n / OS) % n, np.arange(n), np.abs(np.fft.fft(np.fft.irfft(Hc, n))))) ** 2 for k in range(OS)) / OS)) * 1.05; m = NBL; b = np.clip(z[::OS], 0, 255); y = b.copy(); t = 1.
    def mod(b): s = np.zeros(n); s[:m * OS:OS] = b - 128; return np.fft.irfft(np.fft.rfft(s) * Hc, n)[:m * OS] + off
    for _ in range(it):
        e = err(mod(y) - z, z); g = np.fft.irfft(np.fft.rfft(np.r_[e, np.zeros(n - len(e))]) * np.conj(Hc), n)[:m * OS:OS]; nw = np.clip(y - (g + pull) / L, 0, 255); t2 = .5 * (1 + np.sqrt(1 + 4 * t * t)); y = nw + (t - 1) / t2 * (nw - b); b = nw; t = t2
    q = mod(b); return b, float(np.sqrt((err(q - z, z) ** 2).mean()))
def learn(b, z):
    br = np.where(abs(b - np.round(b)) < .35, np.round(b), b); s = np.zeros(NBL * OS); s[::OS] = br - 128; inside = (z > 6) & (z < 248); inside[:TP * OS] = inside[-TP * OS:] = False; J = np.arange(-TP * OS, TP * OS + 1); G = np.zeros((len(J) + 1,) * 2); h = np.zeros(len(J) + 1); idx = np.flatnonzero(inside)
    for c in np.array_split(idx, 40): A = np.c_[s[c[:, None] - J[None]], np.ones(len(c))]; G += A.T @ A; h += A.T @ z[c]
    G[:-1, :-1] += np.eye(len(J)) * len(idx) * .5; w = np.linalg.solve(G, h); return w[:-1], w[-1]
def score(b, say):
    tot = []
    for w in ("Target", "K2Node", "struct", "object", "float", "exec", "bool", "0, 0, 0", "false", "ReturnValue", "execute"):
        p = np.array([len(w) + 1, 0, 0, 0, *w.encode(), 0], float); L_ = len(p); S = np.lib.stride_tricks.sliding_window_view(b, L_); e = np.sqrt(((S - p) ** 2).mean(1)); hit = [i for i in np.flatnonzero(e < 4) if e[i] == e[max(0, i - 3):i + 4].min()]; tot += [S[i] - p for i in hit]
    tot = np.concatenate(tot); print(say, "known texts: exact %.1f%%, within 1 %.1f%% of %d bytes" % (100 * (abs(tot) < .5).mean(), 100 * (abs(tot) < 1.5).mean(), len(tot)), flush=True)
Hc, off = H.astype(complex), 128.
for turn in range(5):
    b, e = solve2(z, Hc, off); score(b, "turn %d misfit %.3f" % (turn, e))
    if turn < 4: sh, off = learn(b, z); Hc = setH(sh); fq = fr[:n // 2 + 1] / 2; print("   shape: strength at 0, .4, .45, .47, .48, .49, .5 of the rate", np.round([abs(Hc[np.argmin(abs(fq - q))]) / OS for q in (0, .4, .45, .47, .48, .49, .5)], 3), "middle", round(off, 2))
np.save(sys.argv[1], b)
