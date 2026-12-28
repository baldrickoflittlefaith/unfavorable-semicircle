"""Test 1 of CHECKS.txt: a second voice in MAX TEND?   PY -B maxtend.py SILERO.onnx fdr.npy > maxtend.txt"""
import sys, glob; from common17 import *
from scipy.linalg import solve_toeplitz
from scipy.signal import fftconvolve, correlate
R = 16000; rng = np.random.default_rng(171); T = bank(seasons()); N = 641; H = N // 2
m = dec(glob.glob(P + "one-offs/second-channel/*MAX_TEND*.webm")[0], R, 0); f = dec(glob.glob(P + "archive-org/unfavorablesemicircle_201912/youtube2/FOND 0-*.webm")[0], R, 1); d = int(round(-.03525 * R)); f = np.roll(f, -d); n = min(len(m), len(f)); m, f = m[:n], f[:n]; print("seconds %.1f" % (n / R)); hp = lambda x: x - np.convolve(x, np.ones(4001) / 4001, "same")
def fitout(y, x):
    """y less the best filter (40 ms) of x"""
    r = correlate(x, x, "full", method="fft")[len(x) - 1:len(x) - 1 + N]; c = correlate(y, np.pad(x, H), "valid", method="fft") if False else correlate(y, x, "full", method="fft")[len(x) - 1 - H:len(x) - 1 + H + 1]; r[0] *= 1 + 1e-6; h = solve_toeplitz(r, c); return y - fftconvolve(x, h)[H:H + len(y)]
L = 20 * R; mh, fh = hp(m), hp(f); swing = np.sqrt((mh[30 * R:1300 * R] ** 2).mean()); print("swing of the quiet sound %.4f of full scale (%.1f dB)" % (swing, 20 * np.log10(swing)))
def rest(y): return np.concatenate([fitout(y[a:a + L], fh[a:a + L]) if fh[a:a + L].std() > 1e-6 else y[a:a + L] for a in range(0, len(y) - L // 2, L)])
E0 = rest(mh); db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) / swing + 1e-9); print("left over, dB against the quiet sound, by 100 s:", [round(db(E0[a:a + 100 * R]), 1) for a in range(22 * R, len(E0) - 100 * R, 100 * R)], "| 0 to 22 s (with the voice) %.1f" % db(E0[:22 * R]))
np.save(sys.argv[3] + "/rest.npy", E0.astype("f4")); vad = Vad(sys.argv[1]); Q = 10 * R; V = voices(sys.argv[2], sec=10)
V = [v for v in V if len(v) == Q]; print("pieces of other voices", len(V)); real = [(round(vad(E0[a:a + Q])[0], 2), a // R) for a in range(0, len(E0) - Q, Q)]; over = [r for r in real if r[0] > .1]; print("DETECTOR on what is left, pieces of 10 s over 0.1:", over, "of", len(real), "; on the sound as posted from 20 s:", [r for r in ((round(vad(m[a:a + Q])[0], 2), a // R) for a in range(20 * R, len(m) - Q, Q)) if r[0] > .1])
Bk = backwards(T, rng); band = (200, 1600); seg = 20 * R; lims = []; top = []
for a in range(20 * R, len(E0) - seg, seg):
    e = E0[a:a + seg]
    if e.std() < 1e-7: continue
    M = Matched(e, R, *band); lims.append(max(M.score(b)[0] for b in Bk[::4])); top.append(max((M.score(t)[0], c, a // R) for c, t in T.items()))
lim = max(lims); print("KNOWN VOICE in %d stretches of 20 s: limit (backwards) %.3f; five highest %s" % (len(lims), lim, sorted(top, reverse=True)[:5]), flush=True)
rms = lambda x: np.sqrt((x ** 2).mean()); names = list(T); S0 = [a for a in range(20 * R, 1300 * R, L)]
for lev in (-20, -30, -40, -50, -60):
    h = 0
    for v in V: a = S0[rng.integers(len(S0))]; y = mh[a:a + L].copy(); y[5 * R:15 * R] += v / rms(v) * swing * 10 ** (lev / 20); h += vad(fitout(y, fh[a:a + L])[5 * R:15 * R])[0] > .1
    k = 0
    for _ in range(40):
        a = S0[rng.integers(len(S0))]; c = names[rng.integers(36)]; t = T[c]; p = rng.integers(R, L - len(t) - R); y = mh[a:a + L].copy(); y[p:p + len(t)] += t / rms(t) * swing * 10 ** (lev / 20); M = Matched(fitout(y, fh[a:a + L]), R, *band); q, w = M.score(t); k += q > lim and abs(w - p) < .02 * R
    print(f"   planted before the subtraction at {lev} dB: other voices {h} of {len(V)}, known characters {k} of 40", flush=True)
# the first 22 seconds: the known voice taken away too
t0 = {1.0: "F", 3.8: "R", 6.4: "E", 8.6: "E", 10.7: "B", 13.0: "I", 15.1: "R", 16.8: "D", 19.6: "3"}; z = E0[:24 * R].copy()
for s, c in t0.items():
    t = T[c]; a = int((s - .3) * R); w = z[a:a + len(t) + R]; cc = correlate(w, t, "valid", method="fft"); k = int(np.abs(cc).argmax()); g = np.pad(t, 400); i = max(0, a + k - 400); u = z[i:i + len(g)]; g = g[:len(u)]; before = rms(u); r_ = fitout(u, g); z[i:i + len(g)] = r_; print("   %s at %.2f s: left after taking the voice away %.3f of it" % (c, (a + k) / R, rms(r_) / before))
print("0 to 22 s without voice and text: %.1f dB; detector on 0-10, 10-20, 12-22 s:" % db(z[:22 * R]), [vad(z[a * R:a * R + Q]) for a in (0, 10, 12)])
