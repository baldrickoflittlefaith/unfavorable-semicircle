"""BRILL 49999: the grid of clicks.   PY grid.py PCM [FILE] > grid.txt"""
from common import *; from scipy.optimize import minimize_scalar
f = sys.argv[2] if len(sys.argv) > 2 else "brill"; X = [sound(f, 2, c) for c in (0, 1)]; T = len(X[0]) / R; E = [events(x, "click", .001) for x in X]; a = np.sort(np.concatenate(E))
def fit(t, B):
    ph = np.arange(0, B, .0005); c = [(np.abs((t - p + B / 2) % B - B / 2) < .001).sum() for p in ph]; p = ph[int(np.argmax(c))]
    for w in (.002, .001, .0007, .0005):
        k = np.round((t - p) / B); on = np.abs(t - p - k * B) < w; B, p = np.polyfit(k[on], t[on], 1)
    r = t[on] - p - B * k[on]; return B, p, on.sum(), r.std(ddof=2) / np.sqrt(((k[on] - k[on].mean()) ** 2).sum()), r.std()
h = a < T / 2; B, p, n, e, s = fit(a[h], .783316); q = a[~h]; near = lambda d: int((np.abs((q - p - d + B / 2) % B - B / 2) < .001).sum()); o = [near(d) for d in np.linspace(.003, B - .003, 200)]
print(f"first half: {n} clicks, B {B:.7f} +- {e:.7f} s. second half at the foretold places: {near(0)} of {len(q)}; 200 other phases: mean {np.mean(o):.1f}, highest {max(o)}")
B, p, n, e, s = fit(a, B); p -= B * np.floor(p / B); print(f"whole: {n} of {len(a)} clicks; B {B:.8f} +- {e:.8f} s = {B * R:.3f} samples +- {e * R:.3f}; first place {p:.5f} s; scatter {s * 1000:.2f} ms; places {int((T - p) / B) + 1}")
for c, x in enumerate(X):
    y = x.astype(float); d = np.abs(np.convolve(y, [1, -3, 3, -1], "same")); k = np.arange(int((T - p - .3) / B)); at = np.round((p + k * B) * R).astype(int); w = 22; ok = (at > 9000) & (at < len(y) - 9000); k, at = k[ok], at[ok]
    v = np.array([[d[i + o - w:i + o + w + 1].max() for o in np.r_[0, np.arange(-20, 0) * 211, np.arange(1, 21) * 211]] for i in at]); rk = (v[:, 1:] >= v[:, :1]).mean(1); hit = rk == 0
    print(f"{'LR'[c]}: higher than all 40 places beside it at {hit.sum()} of {len(at)} places ({hit.mean():.1%}; chance 2.4%). By tenths of the sound: " + " ".join(f"{hit[j].mean():.0%}" for j in np.array_split(np.arange(len(at)), 10)))
    g = np.array([(np.array([d[i + s] for i in at]) if 0 else np.median(np.array([d[i + s] for i in at]))) for s in range(-60, 61)]); print("   middle of the third difference round the place, by samples -60 to 60 in steps of 5, x1e6:", np.round(np.array([g[i:i + 5].mean() for i in range(0, 120, 5)]) * 1e6, 1).tolist())
    if c == 0: np.savetxt(W + "../at.txt", at, fmt="%d")
