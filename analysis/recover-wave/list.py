"""Second look R7 of CHECKS.txt: the wave as a list of 110 values with few jumps; and the voice control of R2.   python -B list.py WEBM MP4 > list.txt"""
import sys, io, contextlib, subprocess, numpy as np
with contextlib.redirect_stdout(io.StringIO()): import restore as V
rng = np.random.default_rng(9); n = np.arange(110); k = np.arange(1, 38); ri = lambda z: np.concatenate([z.real, z.imag]); w = np.exp(-2j * np.pi * np.outer(k, n) / 110) / 55
A = np.array([ri(w @ (n >= j).astype(float)) for j in range(110)]).T; A[:, 0] = ri(w @ n.astype(float)); A0 = A - 0     # column 0 = the slope; column j = a jump before value j
def miss(c, idx): B = A[:, idx]; h = np.linalg.lstsq(B, c, rcond=None)[0]; r = c - B @ h; return r @ r, h, r
def fit(c, Jmax, only=None):
    idx = [0]; o = {}
    def bestadd(idx, r_c):                                     # which column lowers the misfit most, with all heights adjusted
        Q = np.linalg.qr(A[:, idx])[0]; r = r_c - Q @ (Q.T @ r_c); P = A - Q @ (Q.T @ A); s = (P ** 2).sum(0); g = np.where(s > 1e-9, (P.T @ r) ** 2 / np.maximum(s, 1e-9), 0); g[idx] = 0; j = int(g.argmax()); return j, r @ r - g[j]
    for J in range(1, Jmax + 1):
        idx.append(bestadd(idx, c)[0]); e = miss(c, idx)[0]
        for _ in range(6):
            ch = False
            for q in range(1, len(idx)):
                t = idx[:q] + idx[q + 1:]; j, e2 = bestadd(t, c)
                if e2 < e * (1 - 1e-6): idx = t[:0] + idx[:q] + [j] + idx[q + 1:]; e = e2; ch = True
            if not ch: break
        o[J] = (e, sorted(idx[1:]))
    return o
db = lambda e, c: 10 * np.log10(e / (c @ c)); Js = (8, 10, 12, 14, 16, 18, 20, 24); T = {}
b, s, r = V.lay(V.F["webm", 1], V.F["mp4", 1], 37); base = (V.F["webm", 1] + b) / 2; base = base[1:38]
def grid(c, J=16):                                              # the grid of whole values has a free start: 40 steps within one value
    e = [];
    for q in np.arange(40) / 40: z = ri(c * np.exp(-2j * np.pi * k * q / 110)); e.append(db(fit(z, J)[J][0], z))
    return np.array(e)
g = grid(base); q0 = g.argmin() / 40; print("start of the grid (parts of a value) against the misfit in dB with 16 jumps:", g.round(1).tolist())
c = ri(base * np.exp(-2j * np.pi * k * q0 / 110)); f = fit(c, 24)
def ranwave(): return ri(abs(base) * np.exp(2j * np.pi * rng.random(37)))
def free(J): t = rng.random(J); h = rng.choice([-1, 1], J) * rng.uniform(.2, 1.2, J); return ri((np.exp(-2j * np.pi * np.outer(k, t)) / (2j * np.pi * k[:, None]) * 2) @ h)
R = [fit(ranwave(), 24) for _ in range(100)]
print("jumps: misfit dB | random phases middle, lowest | waves of as many jumps at free places, middle, lowest")
for J in Js:
    fr = []
    for _ in range(100): z = free(J); fr.append(db(fit(z, J)[J][0], z))
    a = [db(x[J][0], c) for x in R]; print("  %2d: %6.1f | %6.1f %6.1f | %6.1f %6.1f" % (J, db(f[J][0], c), np.median(a), min(a), np.median(fr), min(fr)))
for J in (12, 14, 16, 18, 20):
    e, idx = f[J]; h = miss(c, [0] + idx)[1]; print("J %d: slope a value %.5f = %.3f a turn; jumps before value (height):" % (J, h[0], h[0] * 110), [(i, round(x, 3)) for i, x in zip(idx, h[1:])])
    y = h[0] * n + sum(x * (n >= i) for i, x in zip(idx, h[1:])); y -= y.mean(); print("   values:", y.round(3).tolist())
import shapefit; from pathlib import Path
P = Path(__file__).resolve().parents[2]; o = []; kk = np.arange(1, 38)
for a in sorted((P / "archive-org/first-channel-clips/original").iterdir())[:40]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(a), "-map", "0:a:0", "-ar", "44100", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout, "<f4")
    if len(x) < 44100: continue
    i = np.argmax([x[j:j + 4096].std() for j in range(0, len(x) - 4096, 1024)]) * 1024; q = x[i:i + 4096] - x[i:i + 4096].mean(); r = np.correlate(q, q, "full")[4095:]; L = 100 + int(r[100:700].argmax())
    if r[L] < .7 * r[0]: continue
    F = np.fft.rfft(q[:L]); m = min(37, len(F) - 1); o.append(shapefit.jumps(F[1:m + 1], kk[:m], 12)[12][0])
    if len(o) == 30: break
print("R2, voice: %d turns, share explained with 12 jumps: middle %.3f, highest %.3f" % (len(o), np.median(o), max(o)))
