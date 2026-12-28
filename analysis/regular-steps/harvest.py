"""HARVEST: what returns every 1.0531 and 1.9404 s.   PY harvest.py PCM > harvest.txt"""
from common import *; from beats import power, best; g = np.random.default_rng(1)
def harm(t, P, n=12): return sum(power(t, np.arange(1, n + 1) / p).sum() for p in [P])
for name, f, cut, T in (("13,500 s", "h1", 30, 1500), ("21,000 s", "h2", 30, 1500), ("28,000 s", "h4", 0, 1500), ("24,280 s, slowest layer absent", "h3", 0, 210), ("3,000 s", "h5", 0, 1500)):
    x = sound(f, 1, 0)[cut * R:][:T * R]; c = events(x, "click", .03); l = events(x, "level", .03)
    p = 5160 / R; w = .25 * p * p / T; q = p + np.arange(-12, 12.01, .25) * w / 6 * 1; s = np.array([harm(c, a) for a in q]); j = int(s.argmax()); ctrl = [harm(c, a) for a in g.uniform(.05, .5, 1000)]
    pw = lambda t, P: power(t, np.array([1 / P]))[0]
    half = [q[int(np.argmax([harm(c[(c >= a) & (c < a + T / 4)], u) for u in q]))] * R for a in np.arange(4) * T / 4]
    print(f"HARVEST {name}: clicks {len(c)}, best period near 5,160 samples {q[j] * R:.3f} (12 harmonics together {s[j]:.0f}; at 5,160.000 {harm(c, p):.0f}; at 5,159.700 {harm(c, .117):.0f}; highest of 1,000 other periods {max(ctrl):.0f}, middle {np.median(ctrl):.0f}); quarters {np.round(half, 2).tolist()}\n   steps of level {len(l)}: 0.1764 s {pw(l, .1764):.0f}, 0.3528 s {pw(l, .3528):.0f}; strongest " + "; ".join(f"{1 / a:.5f} s ({b:.0f})" for a, b in best(l, T, 4)), flush=True)
