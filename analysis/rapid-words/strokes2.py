"""Part A, second list of places, and the controls of A3.  PY -B analysis/rapid-words/strokes2.py WORK > analysis/rapid-words/strokes2.txt   (after strokes.py and model.py)"""
import sys, json, numpy as np; sys.path.insert(0, "analysis/rapid-words"); import model as O; from strokes import *
W = sys.argv[1]; J = json.load(open(W + "/strokes.json")); x = O.R; t = np.array(J["t"]); rng = np.random.default_rng(3); P = json.load(open(W + "/model.json"))
def pat(x, t): m, tt = mean_stroke(x, t); m = resample_poly(band(np.pad(m, SR), 80, 300), 1, Q)[R:-R]; return m / np.sqrt((m * m).sum()), tt
def run(y, m): return np.abs(np.convolve(resample_poly(band(y, 80, 300), 1, Q), m[::-1], "same"))
a, _ = pat(x, t[t < 24]); b, _ = pat(x, t[t >= 24]); h = 24 * R; c = np.r_[run(x, b)[:h], run(x, a)[h:]]
al = []
for i in range(20): y = null(x, np.random.default_rng(100 + i)); al += [p[1] for p in peaks(np.r_[run(y, b)[:h], run(y, a)[h:]], n=140)]
B = np.sort(al)[::-1][48]; q = peaks(c, over=B); t2 = np.sort([p[0] for p in q]); print(f"second list: bound {B:.3f}, {len(t2)} places, {len(t2) / 48:.2f} a second; {np.mean([np.abs(t2 - u).min() < .08 for u in t]):.2f} of the first list are in it"); print("times:", np.round(t2, 2).tolist()); regular(t2, rng, "second list"); json.dump(t2.tolist(), open(W + "/strokes2.json", "w"))
m, tt = mean_stroke(x, t2); f = np.fft.rfftfreq(8 * SR, 1 / SR)
print("average stroke, pitch of the strongest part in steps of 50 ms:", end=" ")
for k in range(0, len(m) - 4410, 2205): z = np.abs(np.fft.rfft(m[k:k + 4410] * np.hanning(4410), 8 * SR)); z[f < 80] = 0; print(f"{k / SR + .05 - .3:+.2f} s {f[z.argmax()]:.0f} Hz ({20 * np.log10(m[k:k + 4410].std() / m.std()):+.0f} dB)", end="; ")
print(); regular(np.sort(tt), rng, "second list, places after lining up the waves")
z = O.noise(np.random.default_rng(9)); r = lambda s, seed: O.cut(O.filt(z, P["eq"]), s, seed, P["g"], P["a"])
def med(y, u): return [float(np.median(pairs(y, u, a, b))) for a, b in ((80, 300), (300, 5000))]
print("RAPID, middle likeness of pairs, 80-300 and 300-5000 Hz:", np.round(med(x, t), 3).tolist())
for v in (0, .05, .15, .3):
    A = np.array([med(r(O.strokes(t, v, np.random.default_rng(50 + i)), 60 + i), t) for i in range(6)]); print(f"control, {'one stroke repeated' if not v else f'pitch and length changed by up to {v * 100:.0f}%'}: middles of six {np.round(A.mean(0), 3).tolist()}, from {np.round(A.min(0), 3).tolist()} to {np.round(A.max(0), 3).tolist()}", flush=True)
u = []                 # how many planted strokes the first finding sees, and how exactly
for i in range(6):
    p = np.array([p[0] for p in peaks(curve(low(r(O.strokes(t), 80 + i)), J["shape"]), over=J["bound"])]); d = np.abs(p[:, None] - t[None]); u.append((np.mean(d.min(0) < .08), np.mean(d.min(1) >= .08)))
print("control, strokes at RAPID's places: share found, share of false places:", np.round(np.mean(u, 0), 2).tolist())
