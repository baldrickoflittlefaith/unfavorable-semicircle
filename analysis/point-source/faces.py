"""D1: the community's picture of POINT read as faces: 6 places of the list = corners 1 2 3 3 4 1.   nice PYTHON -B analysis/point-source/faces.py WORK > analysis/point-source/faces.txt"""
import numpy as np, sys
from PIL import Image
def load():
    A = np.asarray(Image.open("sources/community-wiki/docs/POINT_composite.full.png").convert("RGBA")).reshape(-1, 4)[:5819 * 44]; X = A[:, :3].astype(float); X[A[:, 3] == 0] = np.nan; return X
if __name__ == "__main__":
    X = load(); print(len(X), "places,", np.isfinite(X[:, 0]).sum(), "known"); near = lambda a, b: np.abs(a - b).max(1) < 1.5
    for s in range(6):
        G = X[s:s + (len(X) - s) // 6 * 6].reshape(-1, 6, 3); G = G[np.isfinite(G).all((1, 2))]; print(f"groups begin at place {s}: {len(G)} whole groups; place 3 = 4 in {near(G[:, 2], G[:, 3]).mean():.4f}, 1 = 6 in {near(G[:, 0], G[:, 5]).mean():.4f}, both {(near(G[:, 2], G[:, 3]) & near(G[:, 0], G[:, 5])).mean():.4f}")
    print("last places:", X[-16:].astype(int).tolist()); G = X[:len(X) // 6 * 6].reshape(-1, 6, 3); import warnings; warnings.simplefilter("ignore")
    Q = np.stack([np.nanmean(G[:, [0, 5]], 1), G[:, 1], np.nanmean(G[:, [2, 3]], 1), G[:, 4]], 1); e = np.roll(Q, -1, 1) - Q; L = np.linalg.norm(e, axis=2); L = L[np.isfinite(L)]; print("faces", len(Q), "; all four corners known", np.isfinite(Q).all((1, 2)).sum(), "; length of a side, tenths of the list", np.quantile(L, np.arange(.1, 1, .1)).round(2)); g = np.isfinite(Q).all((1, 2)); print("corner 1 + 3 - 2 - 4, spread", (Q[g, 0] + Q[g, 2] - Q[g, 1] - Q[g, 3]).std(0).round(2), "; range of the corners", np.nanmin(Q, (0, 1)), np.nanmax(Q, (0, 1)))
    np.save(sys.argv[1] + "/Q.npy", Q)
