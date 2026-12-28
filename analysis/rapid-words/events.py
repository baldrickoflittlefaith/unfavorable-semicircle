"""Part B.  PY -B analysis/rapid-words/events.py WORK > analysis/rapid-words/events.txt    (after strokes2.py)"""
import sys, json; sys.path.insert(0, "analysis/rapid-words"); import model as O; from strokes import *
from scipy.signal import stft; from scipy.ndimage import uniform_filter1d
W = sys.argv[1]; J = json.load(open(W + "/strokes.json")); P = json.load(open(W + "/model.json")); ED = np.geomspace(100, 5500, 25); MID = np.sqrt(ED[1:] * ED[:-1]); UP = (MID > 300) & (MID < 3000); FR = 100
def loud(x):
    f, _, Z = stft(sosfiltfilt(butter(4, 85, "high", fs=SR, output="sos"), x), SR, nperseg=1764, noverlap=1764 - 441); p = np.abs(Z) ** 2; b = np.array([p[(f >= a) & (f < max(c, a + 26))].mean(0) for a, c in zip(ED, ED[1:])]); return 10 * np.log10(b + 1e-9)
def course(b, t, w=.35):
    n = int(w * FR); i = [int(round(u * FR)) for u in t]; i = [u for u in i if u > n and u + n + 1 < b.shape[1]]; c = b - np.median(b, 1, keepdims=True); return np.array([c[:, u - n:u + n + 1] for u in i]), i, n
def clear(b, t):
    A, i, n = course(b, t); o = b - np.median(b, 1, keepdims=True); s = A.sum(0); W0 = np.zeros(b.shape[1]); D0 = np.zeros_like(o)
    for a, u in zip(A, i): D0[:, u - n:u + n + 1] += (s - a) / (len(A) - 1); W0[u - n:u + n + 1] += 1
    return o - D0 / np.maximum(W0, 1)
def level(x, t): return (lambda v: v - np.median(v))(uniform_filter1d(clear(loud(x), t)[UP].mean(0), 5))
def runs(v, T):
    k = np.r_[0, (v > T).astype(int), 0]; a = np.flatnonzero(np.diff(k) == 1); e = np.flatnonzero(np.diff(k) == -1); return [(u / FR, (w - u) / FR) for u, w in zip(a, e) if .2 <= (w - u) / FR <= 1]
def kuiper(p):
    p = np.sort(p); n = len(p); V = (np.arange(1, n + 1) / n - p).max() + (p - np.arange(n) / n).max(); l = (np.sqrt(n) + .155 + .24 / np.sqrt(n)) * V; j = np.arange(1, 50); return V, float(min(1, 2 * np.sum((4 * j * j * l * l - 1) * np.exp(-2 * j * j * l * l))))
def tied(E, t):
    t = np.sort(t); q = []
    for a, _ in E:
        k = np.searchsorted(t, a)
        if 0 < k < len(t) and t[k] - t[k - 1] < 1.2: q.append((a - t[k - 1]) / (t[k] - t[k - 1]))
    return (len(q), *kuiper(np.array(q))) if len(q) >= 5 else (len(q), np.nan, np.nan)
def own(x): return np.sort([p[0] for p in peaks(curve(low(x), J["shape"]), over=J["bound"])])
if __name__ == "__main__":
    x = O.R; t = np.array(J["t"]); rng = np.random.default_rng(4)
    A, _, n = course(loud(x), t); m = A.mean(0); ran = np.array([course(loud(x), np.sort(rng.uniform(.5, 47.5, len(t))))[0].mean(0) for _ in range(200)])
    print("loudness around a stroke, dB against the band's middle, mean of", len(A), "strokes; * outside 99% of random places")
    for g in (slice(0, 4), slice(4, 8), slice(8, 12), slice(12, 16), slice(16, 20), slice(20, 24)): v = m[g].mean(0); r = ran[:, g].mean(1); lo, hi = np.quantile(r, .005, 0), np.quantile(r, .995, 0); print(f"  {ED[g.start]:.0f} to {ED[g.stop]:.0f} Hz:", " ".join(f"{(k - n) / FR:+.2f}s {v[k]:+.1f}{'*' if v[k] > hi[k] or v[k] < lo[k] else ''}" for k in range(5, 2 * n, 10)))
    z = lambda i: O.cut(O.filt(O.noise(np.random.default_rng(200 + i)), P["eq"]), O.strokes(t), 300 + i, P["g"], P["a"])
    C = [level(y, own(y)) for y in map(z, range(12))]; T = next(h for h in np.arange(.2, 15, .05) if sum(len(runs(v, h)) for v in C) / 12 / 48 <= .1); print(f"height T: {T:.2f} dB, where strokes with steady noise have {sum(len(runs(v, T)) for v in C) / 12 / 48:.3f} events a second (at half of T: {sum(len(runs(v, T / 2)) for v in C) / 12 / 48:.3f})")
    def say(name, y, t, full=False):
        v = level(y, t); E = runs(v, T); s = np.array([e[0] for e in E]); d = [e[1] for e in E]; n, V, p = tied(E, t); sd = v.std()
        if full: print("starts:", s.round(2).tolist()); print("lengths:", np.round(d, 2).tolist())
        r = regular(s, np.random.default_rng(6), name) if len(s) > 5 else "too few"; print(f"{name}: strokes {len(t)}; events {len(E)}, {len(E) / 48:.2f} a second; length middle {np.median(d) if d else 0:.2f} s; spread of the level {sd:.2f} dB; starts between strokes {n}, Kuiper p {p:.3f}", flush=True); return len(E), sd, p, r, np.median(d) if d else np.nan
    say("RAPID", x, t, True); say("RAPID, second list", x, np.array(json.load(open(W + "/strokes2.json"))))
    rows = [l.split("\t")[:2] for l in open(W + "/list.tsv")]; Z = {}
    for kind in ("reading", "list", "record", "drums"):
        Z[kind] = []
        for i, (nm, _) in enumerate([r for r in rows if r[1] == kind][::3][:10]):
            s = np.load(f"{W}/k/{nm}.npy").astype(float); s /= s.std(); eq, g = np.array(P["eq"]), P["g"]
            for q in range(5): y = O.cut(O.filt(s, eq), O.strokes(t), 400 + i, g, P["a"]); u = D.stats(y); e = np.clip(O.T["band"] - u["band"], -8, 8); eq = np.clip(eq + .7 * (e - e.mean()), -25, 25) if q < 4 else eq; g = float(np.clip(g * (O.T["rate"] / u["rate"]) ** .7, .01, 1.5)) if q < 4 else g
            Z[kind].append(say(f"{kind} {nm}", y, own(y)))
    print("\nkind: events in 48 s 10, 50, 90%; spread of level; length; tied (p < 0.01); verdicts")
    for k, v in Z.items(): print(f"{k}: {np.quantile([q[0] for q in v], (.1, .5, .9)).round().astype(int).tolist()}; {np.median([q[1] for q in v]):.2f} dB; {np.nanmedian([q[4] for q in v]):.2f} s; {sum(q[2] < .01 for q in v)} of {len(v)}; {[q[3] for q in v]}")
