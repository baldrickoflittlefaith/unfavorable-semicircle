"""The half cube of analysis/stem-ball/ without Blender: a cube subdivided three times, its lower half, thickened four times
along the normals of its points. import only; "python half.py" compares it with STEM's squares 25,727 to 29,054 and looks at nothing else."""
import sys; sys.path[:0] = ["analysis/stem-blender", "analysis/stem-ball"]
import numpy as np
from shapes import subdivide, CUBE
from data import corners, groups, turn, R
from joins import align

def mesh_of(Q):
    """corners of faces (n, 4, 3) -> points, faces as numbers of points"""
    I, P, F = {}, [], []
    for q in Q:
        f = []
        for p in q:
            k = tuple(np.round(p, 7) + 0.0)
            if k not in I: I[k] = len(P); P.append(p)
            f.append(I[k])
        F.append(f)
    return np.array(P), np.array(F)

def normals(P, F):
    """normal of each point: the normals of its faces, weighted by the angle of the face there"""
    q = P[F]; d = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]); d /= np.linalg.norm(d, axis=1)[:, None]; N = np.zeros_like(P)
    for i in range(4):
        a, b = q[:, (i + 1) % 4] - q[:, i], q[:, (i - 1) % 4] - q[:, i]
        c = (a * b).sum(1) / np.linalg.norm(a, axis=1) / np.linalg.norm(b, axis=1); np.add.at(N, F[:, i], d * np.arccos(np.clip(c, -1, 1))[:, None])
    return N / np.linalg.norm(N, axis=1)[:, None]

def open_edges(F):
    """edges with one face, in the order in which the faces first name them"""
    E = {}
    for f in F:
        for a, b in zip(f, np.roll(f, -1)): E.setdefault((min(a, b), max(a, b)), []).append((a, b))
    return np.array([v[0] for v in E.values() if len(v) == 1]).reshape(-1, 2)

def thicken(P, F, t):
    """-> points, faces: the old side, the new side turned over, one face for each open edge"""
    n = len(P); e = open_edges(F); N = normals(P, F); P2 = np.r_[P, P - t * N]; G = np.r_[F, F[:, [0, 3, 2, 1]] + n]
    if len(e): G = np.r_[G, np.c_[e[:, 1], e[:, 0], e[:, 0] + n, e[:, 1] + n]]
    return P2, G

def half():
    C = subdivide(*CUBE, 3); return mesh_of(C[C[:, :, 2].mean(1) < 0])
def model(t=1.41, times=4):
    P, F = half()
    for _ in range(times): P, F = thicken(P, F, t)
    return P, F
A0 = 25727
def rounds3(a, n, c=None):
    c = corners(groups()) if c is None else c
    return [c[k * R + a:k * R + a + n] for k in range(3)]
def pose(c, t=1.41):
    """three rounds of the 3,328 squares laid on each other, and the model laid on their average.
    -> rounds, average of the middles, function model -> levels, parameters, points, faces"""
    X = align(rounds3(A0, 3328, c)); M = X.mean((0, 2)); P, F = model(t); f, d = turn(M, P[F].mean(1)); return X, M, f, d, P, F
if __name__ == "__main__":
    c = corners(groups()); P0, F0 = half(); print("points, faces, open edges of the half:", len(P0), len(F0), len(open_edges(F0)))
    for t in (1.38, 1.39, 1.40, 1.41, 1.42, 1.43):
        X, M, f, d, P, F = pose(c, t); e = np.sqrt(((f(P[F].mean(1)) - M) ** 2).sum(1).mean()); s = np.sqrt(X.mean(2).var(0, ddof=1).sum(1).mean() / 3)
        print(f"thickness {t:.2f}: {len(F)} faces, miss {e:.3f}, noise {s:.3f}, ratio {e / s:.2f}; scale {d['k']:.3f} levels to half a side; mirrored {bool(d['mirror'])}")
    print("recorded with Blender: thickness 1.41, miss 0.807, noise 0.661, scale 2.216, not mirrored")
