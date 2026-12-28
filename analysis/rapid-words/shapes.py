"""C2: the 36 characters laid along RAPID as shapes (loudness of 24 bands), damaged as RAPID is.  PY -B analysis/rapid-words/shapes.py WORK > analysis/rapid-words/shapes.txt    (after waves.py plant)"""
import sys, json, subprocess, numpy as np; sys.path.insert(0, "analysis/rapid-words"); import model as O, damage as D; from events import loud; from strokes import SR; from scipy.ndimage import uniform_filter1d; from scipy.fft import rfft, irfft, next_fast_len; from scipy.signal import resample
W = sys.argv[1]; P = json.load(open(W + "/model.json")); seg = json.load(open("viewer/review/segments.json")); V = np.load("analysis/voice-hunt/inputs/voice-reading-16k.npy").astype(float).ravel(); CH = [s["letter"] for s in seg]; NF = 6144; FR = 100
ORD = [(3, 6, 1, 4, 7, 2, 0, 5), (5, 2, 7, 0, 3, 6, 4, 1)]; J = json.load(open(W + "/strokes.json"))["t"]
def tempo(x, f):                  # tempo changed, pitch kept
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", "16000", "-ac", "1", "-i", "pipe:0", "-af", f"atempo={f:.5f}", "-f", "f32le", "pipe:1"], input=(x / np.abs(x).max() * .5).astype("<f4").tobytes(), capture_output=True); return np.frombuffer(r.stdout, "<f4").astype(float)
def at(x, s): n = int(len(x) / 16000 / s * SR); X = rfft(x); Y = np.zeros(n // 2 + 1, complex); k = min(len(X), len(Y)); Y[:k] = X[:k]; return irfft(Y, n)
def damaged(z, seed):             # mean loudness curves of 4 damaged copies
    n = next_fast_len(len(z)); z = np.pad(z, (0, n - len(z))); f = np.fft.rfftfreq(n, 1 / SR); z = irfft(rfft(z) * 10 ** (np.interp(np.log(np.maximum(f, 1)), np.log(O.M.FC), P["eq"]) / 20) * (f > 45) / np.sqrt(1 + (f / 9000) ** 8), n); e = np.abs(z); z = z / np.sqrt(np.mean(z[e > np.quantile(e, .6)] ** 2)) ; out = 0
    for i in range(4): rng = np.random.default_rng(seed + i); st = np.resize(np.roll(O.strokes(J), rng.integers(O.L)), n); out = out + loud(np.clip(8 * (D.rumble(n, rng, O.M.SH) + P["a"] * st + P["g"] * z + O.H * rng.normal(size=n)), -1, 1))
    return out / 4
def temps(B, f):                  # B: curves of the whole reading, f: how much faster it runs
    T = []
    for s in seg: a = int(max(0, s["start"] - .05) / f * FR); n = max(8, int((max(s["length"], .3) + .1) / f * FR)); T.append(B[:, a:a + n])
    return T
def host(x): b = loud(x); return b - uniform_filter1d(b, 201, axis=1)
class Host:
    def __init__(s, x): b = host(x)[:, :4800]; s.n = b.shape[1]; s.F = rfft(b, NF, axis=1); s.c = np.r_[0, np.cumsum((b * b).sum(0))]
    def run(s, T):
        n = T[0].shape[1]; o = np.zeros((len(T), s.n), "f4")
        for i, t in enumerate(T): t = t - t.mean(1, keepdims=True); n = t.shape[1]; m = s.n - n; c = irfft((s.F * np.conj(rfft(t, NF, axis=1))).sum(0), NF)[:m]; o[i, :m] = c / np.sqrt((s.c[n:n + m] - s.c[:m]) * (t * t).sum() + 1e-9)
        return o
def turn(T, order=None): return [t[:, ::-1] for t in T] if order is None else [np.concatenate([np.array_split(t, 8, 1)[k] for k in order], 1) for t in T]
G = [("speed", s, s) for s in np.exp(np.arange(np.log(.25), np.log(4) + .01, np.log(1.04)))] + [(k, f, f if k == "tempo" else 1.) for k in ("tempo", "pitch") for f in np.exp(np.arange(-np.log(2), np.log(2) + .01, np.log(1.06))) if abs(np.log(f)) > .02]
fam = lambda k, f: k if k != "speed" else ["1/4-1/2", "1/2-1", "1-2", "2-4"][int(np.clip(np.floor(np.log2(f) + 1e-9) + 2, 0, 3))]
import others; H = Host(O.R); V2 = [others.make(W, k) for k in range(2)]
rows = json.load(open(W + "/plant.json")); R = {}; best = {}; TT = {}
for i, (k, f, run) in enumerate(G):
    z = at(V, f) if k == "speed" else at(tempo(V, f), 1) if k == "tempo" else at(tempo(V, 1 / f), f); T = temps(damaged(z, 100 * i), run); TT[k, f] = T
    for d in (0, 1):
        Q = turn(T) if d else T
        for nm, U in (("true", Q), ("false", turn(Q, ORD[0])), ("false", turn(Q, ORD[1]))):
            o = H.run(U); v = o.max(1); b = o.max(0).reshape(48, 100).max(1).mean(); R.setdefault((fam(k, f), nm), []).append((float(v.max()), CH[int(v.argmax())], float(o[int(v.argmax())].argmax() / FR + 1), k, float(f), d, float(b)))
    for w, X in enumerate(V2):
        T2 = temps(damaged(at(X, f) if k == "speed" else at(tempo(X, f), 1) if k == "tempo" else at(tempo(X, 1 / f), f), 100 * i + 10 + 10 * w), run)
        for d in (0, 1): o = H.run(turn(T2) if d else T2); R.setdefault((fam(k, f), "other"), []).append((float(o.max()), "", 0, k, float(f), d, float(o.max(0).reshape(48, 100).max(1).mean())))
    print(i, k, f"{f:.3f}", file=sys.stderr, flush=True)
B = {}; print("family: bound, highest true value (character, place, factor, direction), over the bound | blocks: bound, highest true")
for q in dict.fromkeys(a for a, _ in R): t, u = R[q, "true"], R[q, "false"] + R[q, "other"]; b1, b2 = 1.05 * max(r[0] for r in u), 1.05 * max(r[6] for r in u); B[q] = b1; m = max(t); w = max(t, key=lambda r: r[6]); print(f"{q}: {b1:.3f}; {m[0]:.3f} ({m[1]} at {m[2]:.2f} s, {m[4]:.3f}, {'backwards' if m[5] else 'forwards'}): {'PASSES' if m[0] > b1 else 'no'} | {b2:.3f}; {w[6]:.3f} at {w[4]:.3f}: {'PASSES' if w[6] > b2 else 'no'} | highest of reordered characters {max(R[q, 'false'])[0]:.3f}, of other voices {max(R[q, 'other'])[0]:.3f}")
SP = np.array([f for k, f, _ in G if k == "speed"]); print("controls: found of 100 (the right character best at its place) | by speed")
for lev in (12, 0, -6, -12):
    r = []; key = None
    for l, ff, c, s, d, u, n in rows:
        if l != lev: continue
        if key != ff: h = Host(np.fromfile(f"{W}/plant/{l}_{ff}.f32", "<f4").astype(float)); key = ff
        f = SP[np.argmin(np.abs(np.log(SP / s)))]; T = TT["speed", f]; o = h.run(turn(T) if d else T)[:, max(0, int(u * FR) - 15):int(u * FR) + 11].max(1); r.append((s, o.argmax() == c and o[c] > B[fam("speed", f)], o.argmax() == c))
    r = np.array(r, float); print(f"{lev:+d} dB: {int(r[:, 1].sum())} of {len(r)} ({int(r[:, 2].sum())}) |", ", ".join(f"{int(z[:, 1].sum())}/{len(z)}" for a in (.25, .5, 1, 2) for z in [r[(r[:, 0] >= a) & (r[:, 0] < 2 * a)]]), flush=True)
