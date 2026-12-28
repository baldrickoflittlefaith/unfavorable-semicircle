"""CULLET: are the two open boxes (8,192 small faces each) one shape, turned? Fitted on the first half of the faces of the pair, tested on the second. Run: python3 cullet_boxes.py"""
import pathlib, numpy as np
R = pathlib.Path(__file__).resolve().parents[3]; f = np.fromfile(R / "viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(float); m = f[:521280].reshape(-1, 6, 3); m = m[:, [0, 1, 2, 4]].mean(1); n = 8192
def fit(p, q, mirror=False): H = (p - p.mean(0)).T @ (q - q.mean(0)); U, S, V = np.linalg.svd(H); d = np.sign(np.linalg.det(U @ V)); D = np.diag([1, 1, -d if mirror else d]); return (U @ D @ V).T, p.mean(0), q.mean(0), (S * np.diag(D)).sum() / ((p - p.mean(0)) ** 2).sum()
def miss(i, j, mirror=False):
    p, q = m[i:i + n], m[j:j + n]; T, a, b, s = fit(p[:n // 2], q[:n // 2], mirror); return np.median(np.linalg.norm(s * (p[n // 2:] - a) @ T.T + b - q[n // 2:], axis=1)), T, s
best = sorted((miss(i, i + n)[0], i) for i in range(0, len(m) - 2 * n, 64)); print("faces and the same number of faces after them, best places (miss in levels, first face):", [(round(a, 2), b) for a, b in best[:4]]); i = best[0][1]
v, T, s = miss(i, i + n); w = np.degrees(np.arccos((np.trace(T) - 1) / 2)); ax = np.array([T[2, 1] - T[1, 2], T[0, 2] - T[2, 0], T[1, 0] - T[0, 1]]) / (2 * np.sin(np.radians(w)))
print(f"first face {i}: turn {w:.1f} degrees about {ax.round(3)}, size {s:.3f}, miss on the second half {v:.2f} levels; mirrored {miss(i, i + n, True)[0]:.2f}; width of the shape {np.linalg.norm(m[i:i + n].std(0)):.1f}")
print("one face earlier or later:", [round(miss(i, i + n + k)[0], 2) for k in (-64, -1, 1, 64)], " other places, median of the misses %.1f, least away from the pair %.2f" % (np.median([a for a, _ in best]), min(a for a, b in best if abs(b - i) > 4096)))
