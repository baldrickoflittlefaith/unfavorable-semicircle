"""FEND: is chart 2 chart 1, turned? One point for each square; the turn is fitted on the odd squares and tested on the even ones. Run: python3 fend_turn.py"""
import pathlib, numpy as np
R = pathlib.Path(__file__).resolve().parents[3]; f = np.concatenate([np.fromfile(R / f"viewer/composites/series/fend-{n}.rgb", np.uint8).reshape(-1, 3)[:50000] for n in (0, 1)]).astype(float)
c1, c2, c3 = (f[2 + 29403 * k:2 + 29403 * (k + 1)].reshape(-1, 3, 3).mean(1) for k in range(3))
def fit(p, q): H = (p - p.mean(0)).T @ (q - q.mean(0)); U, S, V = np.linalg.svd(H); D = np.diag([1, 1, np.sign(np.linalg.det(U @ V))]); return (U @ D @ V).T, p.mean(0), q.mean(0)
def show(n, p, q):
    T, a, b = fit(p[1::2], q[1::2]); r = (p[::2] - a) @ T.T + b - q[::2]; w = np.degrees(np.arccos((np.trace(T) - 1) / 2)); ax = np.array([T[2, 1] - T[1, 2], T[0, 2] - T[2, 0], T[1, 0] - T[0, 1]]) / (2 * np.sin(np.radians(w))) if w > .1 else np.zeros(3)
    print(f"{n}: turn {w:.2f} degrees about {ax.round(4)}, middles {a.round(1)} {b.round(1)}; miss on the squares not used, median {np.median(np.linalg.norm(r, axis=1)):.2f} levels"); return (p - a) @ T.T + b - q
def plane(c): x = np.stack([np.arange(9801) % 99, np.arange(9801) // 99, np.ones(9801)], 1); m, *_ = np.linalg.lstsq(x[:9790], c[:9790], rcond=None); r = c - x @ m; return m, r
for n, c in (("chart 1", c1), ("chart 2", c2)):
    m, r = plane(c); print(n, "one step to the right", m[0].round(3), "one step down", m[1].round(3), "lengths", np.linalg.norm(m[:2], axis=1).round(4), "off the flat sheet, spread", r[:9790].std(0).round(2))
show("chart 1 to chart 2, square by square in the order sent", c1[:9790], c2[:9790])
show("control, rows and columns exchanged", c1.reshape(99, 99, 3).transpose(1, 0, 2).reshape(-1, 3), c2)
(m1, r1), (m2, r2) = plane(c1), plane(c2); n1 = np.cross(*m1[:2]); n2 = np.cross(*m2[:2]); h1, h2 = r1 @ n1 / np.linalg.norm(n1), r2 @ n2 / np.linalg.norm(n2); print("small bumps of the two sheets: likeness %.3f; size %.2f and %.2f levels" % (np.corrcoef(h1[:9790], h2[:9790])[0, 1], h1[:9790].std(), h2[:9790].std()))
