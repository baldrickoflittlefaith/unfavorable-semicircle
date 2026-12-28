"""Second check of LOCUS's three mirrors. python3 analysis/locus-page/lead_check.py
Each copy takes two videos, so copy k starts in video 2k; only the first videos are used here. (A first try compared videos 0 to 7 one by one, which was wrong, and only the even ones fitted.)
Each video gives one point for every 6 frames (their middle value). The best rigid motion from copy 0's points to each other copy's is fitted on every other point and tested on the rest. The motion's determinant is -1 when a mirror is needed. A single mirror also has its two unchanged directions."""
import numpy as np
L = lambda i: np.median(np.fromfile(f"viewer/composites/series/locus-{i}.rgb", np.uint8).reshape(-1, 3).astype(float)[:786150].reshape(-1, 6, 3)[:, 1:5], 1)
A = L(0); M = []
for i in range(8):
    B = L(2 * i); a, b = A[::2], B[::2]; ma, mb = a.mean(0), b.mean(0); U, S, V = np.linalg.svd((b - mb).T @ (a - ma)); R = U @ V
    miss = np.abs((A[1::2] - ma) @ R.T + mb - B[1::2]).mean(); sh = np.abs((A[1::2] - ma) @ R.T + mb - B[1::2][::-1]).mean(); w, v = np.linalg.eigh((R + R.T) / 2); M.append((R, v[:, np.argmin(w)] if i in (1, 2, 4) else None))
    print(f"copy {i} (video {2 * i}): miss {miss:.2f} levels (reversed order {sh:.1f}), determinant {np.linalg.det(R):+.3f}, turning values {np.round(w, 3)}")
n = [M[i][1] for i in (1, 2, 4)]; print("angles between the mirrors of copies 1, 2 and 4:", [round(float(np.degrees(np.arccos(abs(n[a] @ n[b])))), 2) for a, b in ((0, 1), (0, 2), (1, 2))])
print("products give the other four, largest difference:", max(np.abs(M[x][0] - M[p][0] @ M[q][0]).max() for x, p, q in ((3, 1, 2), (5, 1, 4), (6, 2, 4), (7, 3, 4))).round(4))
