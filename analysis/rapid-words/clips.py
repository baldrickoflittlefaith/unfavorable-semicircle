"""Step D: the strokes taken off. Judged on 10 known readings under strokes, then applied to RAPID.  PY -B analysis/rapid-words/clips.py WORK > analysis/rapid-words/clips.txt    (needs WORK/gains.npz of analysis/rapid-voice/gains.py)"""
import sys, json, subprocess, numpy as np; sys.path.insert(0, "analysis/rapid-words"); import model as O; from strokes import *; import undo as U, gains as G; from events import own; from scipy.signal import stft, istft
W = sys.argv[1]; K0 = np.load(W + "/gains.npz")["K"]; P = json.load(open(W + "/model.json")); J = json.load(open(W + "/strokes.json")); OUT = "analysis/rapid-words/"
def wave_off(x, t):
    """each stroke: the average of the others, laid at its best place within 20 ms and at its best strength, below 400 Hz, is taken off"""
    y = U.a_cut(x); lo = sosfiltfilt(butter(4, 400, "low", fs=SR, output="sos"), y); m, tt = mean_stroke(x, t); m = sosfiltfilt(butter(4, 400, "low", fs=SR, output="sos"), np.pad(m, SR))[SR:-SR] * np.hanning(len(m)) ** .5; o = y.copy(); n = len(m)
    for u in tt:
        i = int((u - .3) * SR) if False else int(round(u * SR)); z = lo[i:i + n]
        if len(z) == n: q = m - 0 * z / len(tt); q = (m * len(tt) - z) / (len(tt) - 1); o[i:i + n] -= q * np.clip((z @ q) / (q @ q), 0, 2)
    return o
def bands_off(x, t):
    """the average course of loudness around a stroke, in the 24 bands of gains.py, is taken off"""
    z = G.Z(x); B = G.logb(z); c = B - np.median(B, 1, keepdims=True); n = 35; i = [int(round(u * 100)) for u in t]; i = [u for u in i if n < u < B.shape[1] - n - 1]; A = np.array([c[:, u - n:u + n + 1] for u in i]); s = A.sum(0); D0 = np.zeros_like(c); C = np.zeros(c.shape[1])
    for a, u in zip(A, i): D0[:, u - n:u + n + 1] += (s - a) / (len(A) - 1); C[u - n:u + n + 1] += 1
    g = -D0 / np.maximum(C, 1) / 2; f = np.sqrt(G.ED[1:] * G.ED[:-1]); H = np.array([np.interp(np.log(np.maximum(G.q, 1)), np.log(f), g[:, k]) for k in range(g.shape[1])]).T; o = istft(z * np.exp(H), SR, nperseg=G.N, noverlap=G.N - G.H)[1]; return np.pad(o, (0, max(0, len(x) - len(o))))[:len(x)]
WAY = {"gains only": lambda x, t: G.apply(x, K0), "wave off, then gains": lambda x, t: G.apply(wave_off(x, t), K0), "wave off, gains, bands off": lambda x, t: bands_off(G.apply(wave_off(x, t), K0), t), "gains, bands off": lambda x, t: bands_off(G.apply(x, K0), t)}
def under(name, seed):
    s = np.load(f"{W}/k/{name}.npy").astype(float); s /= s.std(); eq, g = np.array(P["eq"]), P["g"]
    for q in range(5): y = O.cut(O.filt(s, eq), O.strokes(J["t"]), seed, g, P["a"]); u = O.D.stats(y); e = np.clip(O.T["band"] - u["band"], -8, 8); eq = np.clip(eq + .7 * (e - e.mean()), -25, 25) if q < 4 else eq; g = float(np.clip(g * (O.T["rate"] / u["rate"]) ** .7, .01, 1.5)) if q < 4 else g
    return s, y
def out(n, x): x = sosfiltfilt(butter(4, 5500, "low", fs=SR, output="sos"), x); x = x * .09 / x.std(); x = np.tanh(x / .8) * .8; f = np.minimum(1, np.minimum(np.arange(len(x)), np.arange(len(x))[::-1]) / 2205); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "pipe:0", "-map_metadata", "-1", "-c:a", "libmp3lame", "-b:a", "96k", OUT + n], input=(x * f).astype("<f4").tobytes(), check=True); print(n, round(len(x) / SR, 1), "s")
rows = [l.split("\t")[0] for l in open(W + "/list.tsv") if l.split("\t")[1] == "reading" and l.split("\t")[2] == "held"][:10]; R = {k: [] for k in WAY}; h = lambda y: O.height(y, J["shape"]); left = {k: [] for k in WAY}
for i, n in enumerate(rows):
    s, y = under(n, 800 + i); t = own(y)
    for k, w in WAY.items(): v = w(y, t); R[k].append(U.likeness(v, s)); left[k].append(h(v) / h(U.a_cut(y)) * U.a_cut(y).std() / v.std())
    if i == 0: keep = (s, y, t)
print(len(rows), "known readings under strokes. Likeness to the undamaged reading; strokes left (height against the sound's own loudness, 1 = as before)")
for k in WAY: print(f"  {k}: {np.mean(R[k]):.3f} (better than gains only in {sum(a > b for a, b in zip(R[k], R['gains only']))}); strokes left {np.mean(left[k]):.2f}")
b = max(list(WAY)[1:], key=lambda k: np.mean(R[k])); ok = np.mean(R[b]) - np.mean(R["gains only"]) >= .02; print("best:", b, f"{np.mean(R[b]) - np.mean(R['gains only']):+.3f}", "KEPT" if ok else "MARK OF 0.02 MISSED")
x = O.R; t = np.array(J["t"]); v = WAY[b](x, t); print(f"RAPID: strokes left {h(v) / h(U.a_cut(x)) * U.a_cut(x).std() / v.std():.2f}"); out("rapid-without-strokes.mp3", v)
s, y, ty = keep; q = slice(0, 16 * SR); lv = lambda z: z * .1 / z.std(); gap = np.zeros(SR // 2); out("known-reading-1-under-strokes-2-strokes-off-3-original.mp3", np.r_[lv(WAY["gains only"](y, ty))[q], gap, lv(WAY[b](y, ty))[q], gap, lv(s)[q]])
