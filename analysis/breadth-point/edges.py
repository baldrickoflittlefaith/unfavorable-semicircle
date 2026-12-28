"""S3, a look: the edges before the turn, both videos.   nice PYTHON -B analysis/breadth-point/edges.py WORK > analysis/breadth-point/edges.txt"""
import numpy as np, sys; W = sys.argv[1]; L = lambda x: np.linalg.norm(x, axis=-1)
E = np.concatenate([np.load(W + "/edges-0.npy")[:-1], np.load(W + "/edges-1.npy")]); r = L(E); print("clean edges", len(E)); lim = [7, 14, 30, 68]; s = np.digitize(r, lim); nm = ["3.5", "10.5", "18", "49.5", "86.8"]
for k in range(5): x = r[s == k]; print(f"  sphere {nm[k]}: {len(x)} ends, distance from the middle 5%, 50%, 95%:", np.percentile(x, (5, 50, 95)).round(1).tolist())
h = np.histogram(r, np.arange(0, 100, 2))[0]; print("ends by distance, steps of 2 levels:", h.tolist()); a = np.sort(s, 1); print("edges by the spheres of their two ends:", {f"{nm[i]} to {nm[j]}": int(((a[:, 0] == i) & (a[:, 1] == j)).sum()) for i in range(5) for j in range(i, 5) if ((a[:, 0] == i) & (a[:, 1] == j)).any()})
d = np.concatenate([L(E[:-1, i] - E[1:, j]) for i in (0, 1) for j in (0, 1)]); print("edges next to each other in the list that share an end (within 1 level), any of the four ways:", round(float((d.reshape(4, -1) < 1).any(0).mean()), 3))
m = 3053 + len(E); print("bands in both videos, the first part included:", m)
