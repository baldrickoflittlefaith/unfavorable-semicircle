"""J2: an object of ours against its near kin and wrong seeds.   nice PYTHON -B analysis/point-source/near.py WORK > analysis/point-source/near.txt"""
import sys, numpy as np; from scipy.ndimage import gaussian_filter as gf
Z = np.load(sys.argv[1] + "/near.npz"); G = np.unpackbits(Z["bits"], axis=1)[:, :33 ** 3].reshape(-1, 33, 33, 33).astype(np.float32); box = np.linalg.norm(np.indices((33,) * 3) - 16., axis=0) < 17; i = int(np.argmin(np.abs(Z["row"][:, 3] - .7) + 9 * (Z["row"][:, 2] != 13)))
for g, r in zip(G, Z["row"]): print(f"seed {int(r[2]) - 10}, thickness {r[3]:.2f}, faces {int(r[-1])}: exact {np.corrcoef(g[box], G[i][box])[0, 1]:.3f}, blurred 1.5 {np.corrcoef(gf(g, 1.5)[box], gf(G[i], 1.5)[box])[0, 1]:.3f}")
