"""The list made by Blender 2.79b itself (real.npz) against BREADTH's clean edges, and the length of the videos.   PYTHON -B analysis/breadth-steps/compare.py BP BS > analysis/breadth-steps/compare.txt"""
import sys; sys.path[:0] = ["analysis/breadth-steps"]; from chain import *
C = np.load(BS + "/real.npz")["C"]; m = common(F, C, len(C) - len(F), 300); d = np.linalg.norm(F[m[:, 0]] - C[m[:, 1]], axis=2).max(1); d2 = np.linalg.norm(F[m[:, 0]][:, ::-1] - C[m[:, 1]], axis=2).max(1); d = np.minimum(d, d2)
print(f"Blender's own list {len(C)} edges; sent, clean {len(F)}; on one common sequence {len(m)} = {len(m) / len(F):.4f}; middle miss of the worse end {np.median(d):.2f} levels; last sent edge {m[-1, 0] + 1} of {len(F)} is calculated edge {m[-1, 1] + 1} of {len(C)}")
rng = np.random.default_rng(0)
for nm, D in (("same corners, edges shuffled", C[rng.permutation(len(C))]), ("read backwards", C[::-1])): print("  CONTROL", nm, "%.3f" % (len(common(F, D, len(D) - len(F), 300)) / len(F)))
R = np.linalg.norm(C, axis=2).ravel(); O = np.linalg.norm(F, axis=2).ravel()
for a, b in ((0, 7), (7, 14), (14, 30), (30, 68), (68, 120)): x, y = R[(R >= a) & (R < b)], O[(O >= a) & (O < b)]; print(f"  distance {a}-{b}: calculated middle {np.median(x):.2f} (ends {len(x)}), sent {np.median(y):.2f} (ends {len(y)}, clean part)")
f = 788571; print("length of a video:", f, "frames =", f / 30, "s at 30 a second; both together", 2 * f, "frames =", round(2 * f * 102 / 90, 1), "corners =", round(2 * f * 102 / 90 / 96, 2), "edges of 96 corners")
