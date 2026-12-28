"""Second check, separate code: was ZUFCHO's handshake mixed with a 1,294 Hz tone and then overloaded, to give the ends of LONE?
Run: python3 coordinator_check.py LONE.webm ZUFCHO.webm. The settings are found on the FIRST half of the start of LONE only; the second half and the end of LONE are then predicted."""
import subprocess, sys, numpy as np
from scipy.optimize import minimize
from scipy.signal import butter, sosfiltfilt, correlate
R = 44100
def snd(f, ch=None):
    a = ["-af", "pan=mono|c0=c1"] if ch else ["-ac", "1"]
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, *a, "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, "f4").astype(float)
F = butter(4, [60, 3500], "band", fs=R, output="sos"); bp = lambda x: sosfiltfilt(F, x); c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
L, Z = snd(sys.argv[1]), snd(sys.argv[2], 1); h = Z[int(2.815 * R):int(3.785 * R)]; n = len(h); t = np.arange(n) / R
bh, bL = bp(h), bp(L); s = {}
for name, a, b in (("start", 0, 3), ("end", len(L) / R - 20, len(L) / R)):
    x = bL[int(a * R):int(b * R)]; k = np.argmax(correlate(x, bh, "valid") / np.sqrt(np.convolve(x**2, np.ones(n), "valid") + 1e-9)); s[name] = bL[int(a * R) + k:int(a * R) + k + n]; print(name, "at %.3f s" % (a + k / R))
H = n // 2; h = h / h.std()
def model(p, f, cut=True): y = h + p[0] * np.sin(2 * np.pi * f * t) + p[1] * np.cos(2 * np.pi * f * t); return bp(np.clip(y, -abs(p[2]), abs(p[2])) if cut else y)
def fit(f, cut, tone, y, part):
    best = (0, None)
    for A in ((0.7, 0), (0, .7), (-.7, 0), (0, -.7)) if tone else ((0, 0),):
        for q in (.4, .9, 1.6) if cut else (1,):
            g = lambda v: -c(model((v[0], v[1], v[2]) if tone else (0, 0, v[2]), f, cut)[part], y[part]); r = minimize(g, (*A, q), method="Nelder-Mead", options=dict(maxiter=250, xatol=1e-3, fatol=1e-5))
            if -r.fun > best[0]: v = r.x; best = (-r.fun, tuple(v) if tone else (0, 0, v[2]))
    return best
one, two = slice(2000, H), slice(H, n - 2000)
print("as it is: half 1 %.3f, half 2 %.3f, end %.3f" % (c(bp(h)[one], s["start"][one]), c(bp(h)[two], s["start"][two]), c(bp(h), s["end"])))
for name, f, cut, tone in (("tone 1294 and overload", 1294, 1, 1), ("overload alone", 1294, 1, 0), ("tone alone", 1294, 0, 1), ("tone 1194 and overload", 1194, 1, 1), ("tone 1394 and overload", 1394, 1, 1)):
    v, p = fit(f, cut, tone, s["start"], one); _, e = v, max((c(model((np.hypot(*p[:2]) * np.cos(a), np.hypot(*p[:2]) * np.sin(a), p[2]), f, cut), s["end"]) for a in np.arange(0, 6.3, .1)))
    print("%-24s found on half 1 %.3f -> half 2 %.3f; end, only the tone's phase free: %.3f" % (name, v, c(model(p, f, cut)[two], s["start"][two]), e))
