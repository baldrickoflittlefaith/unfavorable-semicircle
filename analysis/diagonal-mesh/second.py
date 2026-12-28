"""Second check, written apart: reads the video itself, imports nothing from this project.   nice PYTHON -B analysis/diagonal-mesh/second.py"""
import glob, subprocess, numpy as np; from scipy.spatial import cKDTree; from scipy.stats import spearmanr
q = 50 * 50; b = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", glob.glob("one-offs/second-channel/*DIAGONAL-*.webm")[0], "-an", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, q * 3 // 2)
F = np.stack([np.median(b[:, s:e], 1) for s, e in ((0, q), (q, q * 5 // 4), (q * 5 // 4, q * 3 // 2))], 1) * [1.5, .5, .5]; print(len(F), "frames; middle value of each frame, brightness weighted three times as much as colour")
for k in range(3):
    T = F[k:k + (len(F) - k) // 3 * 3].reshape(-1, 3, 3); s = np.linalg.norm(T - np.roll(T, -1, 1), axis=2); ok = s.min(1) > .8; g, i = np.nonzero(ok[:, None] & (s >= 2)); a, c = T[g, i], T[g, (i + 1) % 3]; t = cKDTree(np.hstack([a, c]))
    d = lambda x, y: np.array([next((u for u, w in zip(D, I) if g[w] != g[n]), np.inf) for n, (D, I) in enumerate(zip(*t.query(np.hstack([x, y]), 6)))])
    o, w = d(c, a), d(a, c); m = o != w; print(f"a. groups from frame {k}: {len(g)} sides, {m.sum()} decided; opposite nearer {np.mean(o[m] < w[m]):.3f}; an opposite one within 0.8: {(o < .8).mean():.3f}, a same-way one: {(w < .8).mean():.3f}")
M = F[:len(F) // 3 * 3].reshape(-1, 3, 3).mean(1)
for x, y, z in ((0, 2600, 2600), (2600, 5200, 5200)): n = cKDTree(M[z:]).query(M[x:y])[1]; print(f"b. groups {x} to {y - 1} and their nearest among {z} on: rank correlation {spearmanr(np.arange(y - x), n)[0]:.3f}")
