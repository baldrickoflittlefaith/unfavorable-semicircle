"""Part 1, tests R2 to R6 of CHECKS.txt.   python -B shape.py WEBM MP4 > shape.txt"""
import sys, io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()): import restore as V
from shapefit import *
rng = np.random.default_rng(5); F = V.F; top = 2 * np.pi
KW = np.arange(1, 46); KM = np.arange(1, 38); W, M = F["webm", 1], F["mp4", 1]; Js = (4, 6, 8, 10, 12, 14, 16); fits = {}
for n, c, k in (("webm", W, KW), ("mp4", M, KM)):
    fits[n] = jumps(c[k], k, 16); ran = np.array([[jumps(abs(c[k]) * np.exp(1j * top * rng.random(len(k))), k, 16)[J][0] for J in Js] for _ in range(200 if n == "webm" else 60)])
    print("R2", n, "| J: share of the power explained (random phases: middle, highest)"); [print("   %2d: %.4f (%.4f, %.4f)" % (J, fits[n][J][0], np.median(ran[:, i]), ran[:, i].max())) for i, J in enumerate(Js)]
    for J in (8, 12, 16): e, t, h = fits[n][J]; print("   J %d places (samples of 110) and heights (1 = full scale): " % J, [(round(a * 110, 2), round(b, 3)) for a, b in zip(t, h)], "| slope per turn %.3f" % -h.sum())
# R4
for n in fits:
    for J in (8, 12, 16):
        t = fits[n][J][1] * 110; z = lambda t: abs(np.exp(1j * top * t).mean(-1)); print("R4", n, "J", J, "places on whole samples, strength %.3f, random as high %.2f%%" % (z(t), 100 * (z(rng.random((10000, J))) >= z(t)).mean()))
# R3
G = 440; x = np.arange(G) / G; K3 = 45
def fam():
    s = np.sin(top * x); yield "sine", s; yield "triangle", 1 - 4 * abs(x - .5); yield "saw", 2 * x - 1
    for d in np.arange(.01, .51, .01): yield "pulse %.2f" % d, (x < d) * 1.
    yield "half sine", np.maximum(s, 0); yield "whole sine", abs(s); yield "OPL quarter", abs(s) * ((x * 4 % 2) < 1); yield "OPL double", np.sin(2 * top * x) * (x < .5); yield "OPL abs double", abs(np.sin(2 * top * x)) * (x < .5); yield "OPL square", np.sign(s); yield "OPL log saw", np.where(x < .5, 2. ** (-16 * x), -2. ** (-16 * (1 - x)))
    for r in np.arange(1.02, 12, .02): yield "sync saw %.2f" % r, (x * r) % 1
    for r in range(1, 9):
        for i in np.arange(.2, 12.1, .2):
            for p in np.arange(8) / 8: yield "FM 1:%d index %.1f start %.2f" % (r, i, p), np.sin(top * x + i * np.sin(top * (r * x + p))); 
            if r > 1:
                for p in np.arange(8) / 8: yield "FM %d:1 index %.1f start %.2f" % (r, i, p), np.sin(top * r * x + i * np.sin(top * (x + p)))
    for a in range(1, 9):
        for b in range(a + 1, 9):
            for p in np.arange(48) / 48: yield "saws %d+%d start %.3f" % (a, b, p), (a * x) % 1 + (b * x + p) % 1
    for a, b, c in ((1, 2, 3), (1, 2, 4), (1, 3, 5), (1, 3, 4), (2, 3, 4), (1, 3, 6), (1, 2, 5), (2, 3, 5)):
        for p in np.arange(24) / 24:
            for q in np.arange(24) / 24: yield "saws %d+%d+%d starts %.3f %.3f" % (a, b, c, p, q), (a * x) % 1 + (b * x + p) % 1 + (c * x + q) % 1
names, A = zip(*fam()); A = np.fft.rfft(np.array(A), axis=1)[:, 1:K3 + 1]; A = A / np.sqrt((abs(A) ** 2).sum(1, keepdims=True)); E = np.exp(1j * top * np.outer(np.arange(1, K3 + 1), np.arange(256) / 256)).astype("c8")
def best(c):
    c = c / np.sqrt((abs(c) ** 2).sum()); v = np.zeros(len(A))
    for z in (c, np.conj(c)): v = np.maximum(v, np.concatenate([abs(np.real((np.conj(a) * z).astype("c8") @ E)).max(1) for a in np.array_split(A, 20)]))
    return v
v = best(W[1:K3 + 1]); r = np.array([best(abs(W[1:K3 + 1]) * np.exp(1j * top * rng.random(K3))).max() for _ in range(200)]); print("R3 %d standard waves; best:" % len(A), [(names[i], round(v[i], 3)) for i in np.argsort(-v)[:8]], "| random phases, best of all: middle %.3f, highest %.3f" % (np.median(r), r.max()))
for q in ("sine", "triangle", "saw", "pulse", "half sine", "whole", "OPL", "sync", "FM"): i = max((v[j], names[j]) for j in range(len(v)) if names[j].startswith(q)); print("   ", q, "%.3f" % i[0], i[1])
# R6: predicted from the jumps of tone 1 alone
c2 = F["webm", 2]; kk = np.arange(1, 19)
def lk(a, b): j = np.arange(4000) / 4000; r = np.real(np.exp(-1j * top * np.outer(j, kk)) @ (np.conj(a) * b)); return r.max() / np.sqrt((abs(a) ** 2).sum() * (abs(b) ** 2).sum())
def sampled(t, h, P, s):
    q = (np.arange(P) + s) / P; y = -h.sum() * q + ((q[:, None] % 1) >= t).astype(float) @ h; return np.fft.rfft(y)[1:19]
for n in fits:
    for J in (12, 16):
        _, t, h = fits[n][J]; sm = lk(W[kk], c2[kk]); gr = [lk(sampled(t, h, 54, s), c2[kk]) for s in np.arange(100) / 100]; bad = [max(lk(sampled(t, h, P, s), c2[kk]) for s in np.arange(100) / 100) for P in (50, 51, 52, 53, 55, 56, 57, 58)]
        print("R6", n, "J", J, "smooth %.4f (model smooth %.4f) | sampled at 54 points: best %.4f, middle %.4f, lowest %.4f | at 50 to 58 points: %s" % (sm, lk(basis(t, kk) @ h, c2[kk]), max(gr), np.median(gr), min(gr), np.round(bad, 4).tolist()))
