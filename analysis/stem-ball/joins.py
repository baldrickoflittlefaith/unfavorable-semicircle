"""True gap squared between corners of faces a list distance apart, from products of different rounds. import only."""
import sys; sys.path.insert(0,"analysis/stem-blender"); import numpy as np
C4=[(i,j) for i in range(4) for j in range(4)]
def gap(X,p,q,i,j):
    """X (view, face, corner, 3) -> product of gap vectors over different views, one number a pair"""
    g=X[:,q,j]-X[:,p,i]; n=len(X); return ((g.sum(0)**2).sum(-1)-(g**2).sum((0,-1)))/(n*(n-1))
def rigid(A, B):
    """turn and shift only (a fitted scale shrinks noisy copies a little at every repeat) taking B onto A"""
    ca, cb = A.mean(0), B.mean(0); u, s, vt = np.linalg.svd((B - cb).T @ (A - ca)); d = np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]); r = u @ d @ vt; return lambda x: (x - cb) @ r + ca
def align(X, n=6):
    m = np.mean(X, 0)
    for _ in range(n): X = [rigid(m.reshape(-1, 3), x.reshape(-1, 3))(x.reshape(-1, 3)).reshape(-1, 4, 3) for x in X]; m = np.mean(X, 0)
    return np.array(X)
def view(rounds,a,n,full=True):
    return align([x[a:a+n] for x in rounds if np.isfinite(x[a:a+n]).all()])
