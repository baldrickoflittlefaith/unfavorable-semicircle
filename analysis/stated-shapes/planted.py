"""How faint a spiral could the search still find in BROAD? Drawn spirals and circles over exchanged blocks of BROAD, with BROAD's own empty rows and columns.
Run after spiral.py controls:  python3 -B analysis/stated-shapes/planted.py SCRATCH spiral|circle CONTRAST"""
import sys, re, glob; from spiral import *
S, what, C = sys.argv[1], sys.argv[2], int(sys.argv[3]); top = max(float(re.match(r"spiral (\S+)", l)[1]) for f in glob.glob(S + "/c*.txt") for l in open(f))
a = broad(); er, ec = empties(a); b = fill(a, er, ec); rng = np.random.default_rng(5000 + C + (what == "circle")); y, x = np.mgrid[:SIZE, :SIZE]; P, T = [], []
for k in range(40):
    cx, cy, s, m, g = rng.uniform(150, 850), rng.uniform(150, 850), np.exp(rng.uniform(-.35, .35)), int(rng.integers(1, 7)), rng.choice((-1, 1)); X, Y = x - cx, (y - cy) * s; r = np.hypot(X, Y) + 1; p = np.arctan2(Y, X); d = rng.uniform(40, 213)
    if what == "circle": kind, v, f, n = "circle", 0, 2 * np.pi * r / d, 2 * np.pi / d
    elif k % 2: kind, v = "even", g * m * d; f, n = m * p - g * 2 * np.pi * r / d, np.hypot(m / r, 2 * np.pi / d)
    else: kind = "log"; v = g * rng.uniform(5, 60); q = np.tan(np.radians(v)); f, n = m * (p - np.log(r) / q), m / r * np.hypot(1, 1 / q)
    line = abs((f + np.pi) % (2 * np.pi) - np.pi) / n < 3; P.append(sparse(np.maximum(exchanged(b, er, ec, rng), C * line), er, ec).astype(np.float32)); T.append((kind, m, v, cx, cy, s))
R = search(P); ok, mar = [], []
for t, r in zip(T, R):
    q = r["spiral"]; o = q[0] > top and np.hypot(q[3] - t[3], q[4] - t[4]) <= 20; ok.append(o); mar.append(q[0] - r["circle"][0]); print("%s %d arms %.0f at %.0f,%.0f stretch %.2f" % t, "|", show(r), "|", "found" if o else "-")
ok = np.array(ok); print(what, "contrast", C, "above the controls (%.3f) and center within 20: %d of 40" % (top, ok.sum()), "" if what == "circle" else "(log %d, even %d of 20)" % (ok[0::2].sum(), ok[1::2].sum()), "| spiral above circle: middle %.3f, highest 5%% %.3f" % (np.median(mar), np.quantile(mar, .95)))
