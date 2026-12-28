"""STEM: the four corners of every square, all rounds turned back onto the first and averaged. Saves stem-squares.npy: for each square of a round, middle and the two half
diagonals (9 numbers, int16, hundredths of a level).   nice PYTHON -B analysis/turned-shapes/stem_squares.py > analysis/turned-shapes/stem_squares.txt"""
import sys; sys.path.insert(0, "analysis/turned-shapes"); from common import *
P = raw("one-offs/stem").astype(float); n = len(P) // 6; g = P[:n * 6].reshape(n, 6, 3); c = np.stack([(g[:, 0] + g[:, 5]) / 2, g[:, 1], (g[:, 2] + g[:, 3]) / 2, g[:, 4]], 1); R = 49032; m = R - 7   # fifth point = first
A = c[7:R]; ma = A.mean(1); parts = [A]
for k in (1, 2, 3):
    B = c[7 + k * R:(k + 1) * R]; j = len(B); f = fit(ma[:j], B.mean(1)); r = f["r"]; ca, cb = ma[:j].mean(0), B.mean((0, 1)); q = np.full(A.shape, np.nan); q[:j] = (B - cb) @ r / f["scale"] + ca; parts.append(q); print(f"round {k+1}: turn {f['angle']:.1f} degrees, mirrored {f['mirror']}, held-out share {f['held']:.4f}, scale {f['scale']:.3f}")
S = np.array(parts); half = lambda x: np.stack([x[..., 0, :] - x[..., 2, :], x[..., 1, :] - x[..., 3, :]], -2) / 2; h = half(S); G = np.nanmean(S, 0); mid = G.mean(1); u, v = half(G)[:, 0], half(G)[:, 1]
print("half diagonals, round against round (first three): agreement", [round(float(np.corrcoef(h[a].ravel(), h[b].ravel())[0, 1]), 3) for a, b in ((0, 1), (0, 2), (1, 2))])
L = lambda x: np.linalg.norm(x, axis=-1); cs = np.abs((u * v).sum(1)) / np.maximum(L(u) * L(v), 1e-9); big = (L(u) + L(v)) / 2
print("size, middle to corner, levels: 1st, 25th, 50th, 75th, 99th in 100:", np.percentile(big, [1, 25, 50, 75, 99]).round(2)); k = big > 1.5; print(f"squares over 1.5 levels: {k.sum()}; angle between diagonals, middle {np.degrees(np.arccos(np.median(cs[k]))):.0f}, ratio of diagonals, middle {np.median(np.minimum(L(u), L(v))[k] / np.maximum(L(u), L(v))[k]):.2f}")
face = np.cross(u, v); face /= np.maximum(L(face), 1e-9)[:, None]
np.save("analysis/turned-shapes/stem-squares.npy", (np.c_[mid, u, v] * 100).round().astype(np.int16)); print("saved", len(mid), "squares")
near = lambda q, L_: np.linalg.norm(q[L_:] - q[:-L_], axis=1)
print("middle distance after so many squares:", {L_: round(float(np.median(near(mid, L_))), 2) for L_ in (1, 2, 4, 8, 14, 15, 16, 17, 18, 32, 128, 256, 512)})
print("facing alike after so many squares (1 = same line):", {L_: round(float(np.mean(np.abs((face[L_:] * face[:-L_]).sum(1))[k[L_:] & k[:-L_]])), 2) for L_ in (1, 2, 4, 8, 15, 16, 17, 32, 128)})
# do corners touch the next square's?
for L_ in (1, 15, 16, 17): print(f"corner i against corner j of the square {L_} later, distance:", np.array([[round(float(np.median(L(G[L_:, j] - G[:-L_, i]))), 2) for j in range(4)] for i in range(4)]).tolist())
step = near(mid, 1); print("long steps between middles (over 5 levels), place in 16 by thousands of squares:"); 
for a in range(0, m, 4000): b = np.flatnonzero(step[a:a + 4000] > (5 if a < 28000 else 2.5)) + a; print(a, np.bincount((b + 8) % 16, minlength=16).tolist())
