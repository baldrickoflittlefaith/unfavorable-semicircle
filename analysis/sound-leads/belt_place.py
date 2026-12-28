"""Question 1: is the end of BELT 19 the part of BELT 15 before 2 begins?   PY -B belt_place.py > belt_place.txt"""
import subprocess, numpy as np
from pathlib import Path
from scipy.signal import correlate
P = Path(__file__).resolve().parents[2]; S = 6000; LO, HI = 60, 2300
def dec(f, d=372): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(f), "-t", str(d), "-map", "0:a:0", "-ac", "2", "-ar", str(S), "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout, "<f4").reshape(-1, 2).T.astype("f8")
def even(x, w=40):   # spectrum evened in blocks of 8 s, then loudness, as in analysis/rate-parts/lib.py
    n = 8 * S; h = n // 2; win = np.sin(np.pi * (np.arange(n) + .5) / n); y = np.zeros(len(x) + 2 * n); z = np.pad(x, n); f = np.fft.rfftfreq(n, 1 / S); k = w * n // S; m = (f > LO) & (f < HI)
    for a in range(0, len(z) - n, h):
        s = z[a:a + n] * win
        if abs(s).max() < 1e-5: continue
        X = np.fft.rfft(s); c = np.r_[0, np.cumsum(abs(X) ** 2)]; i = np.arange(len(X)); lo = np.maximum(i - k // 2, 0); hi = np.minimum(i + k // 2 + 1, len(X)); q = (c[hi] - c[lo]) / (hi - lo); y[a:a + n] += np.fft.irfft(X / np.sqrt(q + 1e-4 * q.max() + 1e-20) * m, n) * win
    y = y[n:-n]; k = S // 4; c = np.r_[0, np.cumsum(y ** 2)]; i = np.arange(len(y)); l = np.sqrt((c[np.minimum(i + k, len(y))] - c[np.maximum(i - k, 0)]) / (2 * k)); return y / np.maximum(l, .05 * np.median(l[l > 0]))
rdy = lambda f: np.stack([even(a) for a in dec(f)])
def curve(p, Y):
    n = p.shape[1]; c = sum(correlate(Y[k], p[k], "valid", "fft") for k in (0, 1)); e = np.r_[0, np.cumsum((Y ** 2).sum(0))]; e = e[n:] - e[:-n]; return c / np.sqrt(np.maximum(e, .2 * 2 * n) * (p ** 2).sum())
B = {n: rdy(P / f"stabilitory-newing-BELT/⊕BELT {n}.mp4") for n in (2, 9, 15, 19, 5)}; O = {"RATE": rdy(P / "one-offs/stabilitory-newing/RATE.webm")}
for v in (0, 16, 45): O["BROTHER %d" % v] = rdy(next((P / "stabilitory-newing-BROTHER").glob("⊕ BROTHER %d-*.webm" % v)))
def test(name, X, Y, off, a, b, show=False):   # X at t belongs at t + off of Y (samples)
    H = 2 * S; g = int(.02 * S); R = np.random.default_rng(1); ok = []; pl = []; fr = []
    for t in range(a, b - H + 1, S):
        p = X[:, t:t + H]; c = curve(p, Y); q = t + off
        if q - g < 0 or q + g >= len(c): continue
        w = c[q - g:q + g + 1]; v = w.max(); d = int(w.argmax()) - g; z = R.integers(g, len(c) - g, 260); z = z[abs(z - q) > 2 * S][:200]; r = max(c[s - g:s + g + 1].max() for s in z); f = int(c.argmax()); ok.append(v > r); pl.append(d); fr.append((c[f], f / S, abs(f - q) <= g))
        if show: print("   %s at %6.2f s: likeness %.3f (%+.1f ms), best of 200 wrong places %.3f; best anywhere %.3f at %.2f s%s" % (name.split()[0], t / S, v, d / S * 1e3, r, c[f], f / S, " = required place" if fr[-1][2] else ""))
    ok = np.array(ok); pl = np.array(pl); m = np.median(pl[ok]) if ok.any() else np.nan
    print("%s: %d of %d pieces beat 200 wrong places (%.0f%%); %d of these within 1 ms of one place (%+.1f ms); best anywhere is the required place in %d" % (name, ok.sum(), len(ok), 100 * ok.mean(), (abs(pl[ok] - m) <= 6).sum(), m / S * 1e3, sum(x[2] for x in fr)), flush=True)
n19 = B[19].shape[1]; o = round((332.810 + .0552) * S) - n19; print("length of 19: %.3f s; 19 at t belongs at t %+.3f s of 15" % (n19 / S, o / S))
test("known: 2 on 15", B[2], B[15], round(332.810 * S), 0, 37 * S); test("known: 9 on 2", B[9], B[2], round(1658485 / 44100 * S), 0, 60 * S)
test("19 on 15, last 60 s", B[19], B[15], o, n19 - 60 * S, n19, True); test("19 on 15, all", B[19], B[15], o, 38 * S, n19)
for k, Y in O.items(): test("unrelated: 19 on " + k, B[19], Y, min(o, Y.shape[1] - n19), n19 - 60 * S, n19)
test("unrelated: 5 on 15", B[5], B[15], o, n19 - 60 * S, n19)
