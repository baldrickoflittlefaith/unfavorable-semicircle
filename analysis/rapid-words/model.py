"""Sounds damaged as RAPID is, with strokes. Used by the controls. The parts: rumble + a * strokes + g * sound + h * even noise, cut to two heights (analysis/rapid-voice/make.py, damage.py), MP3, Vorbis."""
import sys, json, numpy as np
W = sys.argv[1]; _a = sys.argv; sys.argv = [_a[0], W, "lib"]; sys.path[:0] = ["analysis/rapid-voice", "analysis/rapid-words"]
import make as M, damage as D, strokes as K
sys.argv = _a; SR = 44100; L = 48 * SR; R = K.rapid(W); T = M.T; H = json.load(open(W + "/h.json")); F = np.fft.rfftfreq(L, 1 / SR)
def filt(z, eq): G = 10 ** (np.interp(np.log(np.maximum(F, 1)), np.log(M.FC), eq) / 20) * (F > 45) / np.sqrt(1 + (F / 9000) ** 8); z = np.fft.irfft(np.fft.rfft(z) * G, L); return z / z.std()
def stroke(vary=0., rng=None):
    k = 1 + (vary * rng.uniform(-1, 1) if vary else 0); q = 1 + (vary * rng.uniform(-1, 1) if vary else 0); d = .25 * q; v = np.arange(int(.45 * SR)) / SR
    return np.sin(2 * np.pi * np.cumsum(np.where(v < d, 110 * k - 40 * k * v / d, 70 * k)) / SR) * np.exp(-v / d * 1.5) * np.minimum(1, v / .004) * np.minimum(1, (.45 - v) / .02)
def strokes(t, vary=0., rng=None):
    s = np.zeros(L + SR)
    for u in t: w = stroke(vary, rng); a = int(max(0, u - .125) * SR); s[a:a + len(w)] += w
    return s[:L]
def cut(z, s, seed, g, a): rng = np.random.default_rng(seed); return D.coder(D.mp3(.945 * np.clip(M.GAIN * (D.rumble(L, rng, M.SH) + a * s + g * z + H * rng.normal(size=L)), -1, 1)))
def height(y, shape): return float(np.mean([p[1] for p in K.peaks(K.curve(K.low(y), shape), n=40)]))
def noise(rng): return rng.normal(size=L)
def fit(kind=noise, seed=5, rounds=9):
    """strength g, strength of the strokes a and balance eq with which this sound agrees with RAPID's bands, jumps and strokes"""
    J = json.load(open(W + "/strokes.json")); aim = height(R, J["shape"]); z0 = kind(np.random.default_rng(seed)); s = strokes(J["t"]); g, a, eq = .5, .3, np.zeros(12)
    for q in range(rounds):
        y = cut(filt(z0, eq), s, seed, g, a); t = D.stats(y); e = np.clip(T["band"] - t["band"], -8, 8); eq = np.clip(eq + .7 * (e - e.mean()), -25, 25); g = float(np.clip(g * (T["rate"] / t["rate"]) ** .7, .01, 3)); h = height(y, J["shape"]); a = float(np.clip(a * (aim / h) ** 1.2, .02, 3))
    y = cut(filt(z0, eq), s, seed + 1, g, a); return dict(g=g, a=a, eq=eq.tolist()), y
if __name__ == "__main__":
    P, y = fit(); json.dump(P, open(W + "/model.json", "w")); J = json.load(open(W + "/strokes.json")); c, t = M.check(y); print("RAPID  ", D.text(T), f"| strokes {height(R, J['shape']):.2f}"); print("model  ", D.text(t), f"| strokes {height(y, J['shape']):.2f}"); print("marks of analysis/rapid-voice:", {k: bool(v) for k, v in c.items()}, "| settings", {k: np.round(v, 3).tolist() for k, v in P.items()})
