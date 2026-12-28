"""Added after rounds.py, see CHECKS.txt.   nice PYTHON -B analysis/slim-page/clouds.py > analysis/slim-page/clouds.txt   (from the project folder)"""
import colorsys, numpy as np
raw = lambda k: np.fromfile(f"viewer/composites/{k}.rgb", np.uint8).reshape(-1, 3).astype(float)
R = [raw(f"series/slim-{i}") for i in range(4)]; V = [r[:21600] for r in R]; S = np.concatenate(V); P = 14130; rng = np.random.default_rng(7)
def eq(x, gaps): return np.stack([np.r_[np.linalg.norm(x[g:] - x[:-g], axis=1) < 2, np.zeros(g, bool)] for g in gaps])
def both(E, d): a, b = E[:, :-d], E[:, d:]; return int((a & b).sum()), float((a.sum(1) * b.mean(1)).sum())
print("1. CONTROLS counted against chance, pairs 1 to 40 frames apart: seen / chance at 1 to 5 rounds")
sh = np.concatenate([v[2:21599].reshape(-1, 3, 3)[rng.permutation(7199)].reshape(-1, 3) for v in V])
for nm, x in (("SLIM", S), ("SLIM, threes shuffled inside each video", sh), ("SLIM, distances 1,000 frames longer", None)): E = eq(S if x is None else x, range(1, 41)); print(f"   {nm}:", "  ".join("%d / %.1f" % both(E, k * P + (1000 if x is None else 0)) for k in range(1, 6)))
print("2. TURN OR CHANGE OF HUE: SLIM 3 made from SLIM 0. Fitted on the first half (one angle, one scale, one shift), tested on the second")
a, b = R[0][:15752], R[3][5850:]; h = len(a) // 2; Y = b
def score(X): x, y = X - X[:h].mean(0), Y - Y[:h].mean(0); s = (x[:h] * y[:h]).sum() / (x[:h] ** 2).sum(); return s, float(np.corrcoef(x[h:].ravel(), y[h:].ravel())[0, 1]), float(np.sqrt(((y[h:] - s * x[h:]) ** 2).sum(1).mean())), float(((y[:h] - s * x[:h]) ** 2).sum(1).mean())
def out(nm, s, extra=""): print(f"   {nm:52s} correlation {s[1]:.3f}, miss {s[2]:.2f} levels {extra}")
A0, B0 = a[:h] - a[:h].mean(0), b[:h] - b[:h].mean(0); u, _, vt = np.linalg.svd(A0.T @ B0); out("free turn", score(a @ u @ vt)); M = np.linalg.lstsq(A0, B0, rcond=None)[0]; out("any mixture of the three colours", score((a - a[:h].mean(0)) @ M))
def rot(g, t): K = np.array([[0, -g[2], g[1]], [g[2], 0, -g[0]], [-g[1], g[0], 0]]); return (np.cos(t) * np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * np.outer(g, g)).T
Yv = np.array([[.299, .587, .114], [-.168736, -.331264, .5], [.5, -.418688, -.081312]]); Yi = np.linalg.inv(Yv); g = np.ones(3) / 3 ** .5
def yuv(t): c, s = np.cos(t), np.sin(t); return (Yi @ np.array([[1, 0, 0], [0, c, -s], [0, s, c]]) @ Yv).T
hs = np.array([colorsys.rgb_to_hsv(*(p / 255)) for p in a]); hl = np.array([colorsys.rgb_to_hls(*(p / 255)) for p in a])
kinds = {"turn about the grey axis": lambda t: a @ rot(g, t), "hue turned in brightness and two colour differences": lambda t: a @ yuv(t), "hue turned in HSV": lambda t: 255 * np.array([colorsys.hsv_to_rgb((q[0] + t / 2 / np.pi) % 1, q[1], q[2]) for q in hs]), "hue turned in HLS": lambda t: 255 * np.array([colorsys.hls_to_rgb((q[0] + t / 2 / np.pi) % 1, q[1], q[2]) for q in hl])}
for nm, f in kinds.items(): L = [(score(f(np.radians(d))), d) for d in range(0, 360, 3)]; s, d = min(L, key=lambda q: q[0][3]); out(nm, s, f"at {d} degrees")
out("SLIM 0 unchanged", score(a))
q = np.arange(len(a)); bl = []
for _ in range(300): k = (rng.integers(0, 157, 157)[:, None] * 100 + np.arange(100)).ravel(); x, y = a[k] - a[k].mean(0), b[k] - b[k].mean(0); u, _, vt = np.linalg.svd(x.T @ y); r = u @ vt; v = np.array([r[1, 2] - r[2, 1], r[2, 0] - r[0, 2], r[0, 1] - r[1, 0]]); bl.append(np.degrees(np.arccos(abs(v.sum()) / np.linalg.norm(v) / 3 ** .5)))
print("   the free turn's axis is %.0f to %.0f degrees from the grey axis (middle 95%% of 300 redrawings)" % tuple(np.percentile(bl, [2.5, 97.5])))
print("3. THE CLOUDS OF THE ROUNDS, whatever point stands where: correlation of the numbers of points in cubes of 12 levels"); edges = [np.arange(0, 257, 12)] * 3; hist = lambda x: np.histogramdd(x, edges)[0].ravel(); Q = [S[k * P:(k + 1) * P] for k in range(6)]
u, _, vt = np.linalg.svd((b - b.mean(0)).T @ (a - a.mean(0))); back = lambda x: (x - b.mean(0)) @ (u @ vt) + a.mean(0)
o = rng.permutation(P); print("   two halves of round 1: %.3f" % np.corrcoef(hist(Q[0][o[:P // 2]]), hist(Q[0][o[P // 2:]]))[0, 1])
for k in range(1, 6): print(f"   round {k + 1} with round 1: as posted {np.corrcoef(hist(Q[k]), hist(Q[0]))[0, 1]:.3f}, after the turn of SLIM 3 is undone {np.corrcoef(hist(back(Q[k])), hist(Q[0]))[0, 1]:.3f}")
r = Q[1] - Q[1].mean(0); print("   round 1 with a plain cloud of the same spread: %.3f" % np.corrcoef(hist(rng.multivariate_normal(Q[0].mean(0), np.cov(Q[0].T), P)), hist(Q[0]))[0, 1])
print("   mean colour of rounds 1 to 6:", [x.mean(0).round(1).tolist() for x in Q])
print("4. WHERE THE TURN SETS IN: every point of SLIM 3 is judged by two clouds, the unturned (rounds 2 to 4, smoothed) and the same turned; the change that fits best")
from scipy.ndimage import gaussian_filter
base = np.concatenate(Q[1:4]); fwd = (base - a.mean(0)) @ (u @ vt).T + b.mean(0); e4 = [np.arange(0, 257, 4)] * 3; den = lambda x: gaussian_filter(np.histogramdd(x, e4)[0], 1.5) / len(x) + 1e-7
D0, D1 = den(base), den(fwd); ix = tuple((R[3][:21600] // 4).astype(int).T); L = np.log(D0[ix]) - np.log(D1[ix]); cum = np.cumsum(L); k = int(cum.argmax()); near = np.flatnonzero(cum > cum[k] - 3)
print(f"   the change that fits best is after frame {k} of SLIM 3 ({(k + 1) / 30:.1f} s); within 3 of its log likelihood: frames {near.min()} to {near.max()}; support per frame, before {L[:k].mean():.2f}, after {-L[k + 1:].mean():.2f}")
for i in range(3): ix = tuple((V[i] // 4).astype(int).T); l = np.log(D0[ix]) - np.log(D1[ix]); print(f"   SLIM {i}, by quarter, mean support for the unturned cloud:", [round(float(q.mean()), 2) for q in np.array_split(l, 4)])
print("5. IS THE SLOW WAVE TURNED TOO? Its size in red, green, blue in the turned part of SLIM 3, against that of SLIM 0 to 2 turned like the points, and not turned")
wv = lambda x: np.exp(-2j * np.pi * np.arange(len(x)) / 342.5) @ (x - x.mean(0)) * 2 / len(x); one = lambda z: (z * np.exp(-1j * np.angle(z.sum()))).real
w0 = np.mean([one(wv(v)) for v in V[:3]], 0); w3 = one(wv(R[3][5850:21600])); tw = (u @ vt) @ w0
print("   measured", w3.round(1), "| expected if turned", tw.round(1), "| if not turned", w0.round(1)); ang = lambda p, q: np.degrees(np.arccos(p @ q / np.linalg.norm(p) / np.linalg.norm(q))); print("   angle to the measured direction: turned %.0f, not turned %.0f degrees" % (ang(tw, w3), ang(w0, w3)), "| SLIM 0, 1, 2 and the first part of SLIM 3 against their mean", [round(float(ang(one(wv(x)), w0))) for x in V[:3] + [R[3][:5850]]])
wf = one(wv(R[3][:5850])); print("   inside SLIM 3: before the turn", wf.round(1), "after it", w3.round(1), "angle between them %.0f; expected if turned" % ang(wf, w3), ((u @ vt) @ wf).round(1), "angle %.0f" % ang((u @ vt) @ wf, w3))
