"""D3 and D1 of CHECKS.txt: P3 and N1 as received, with LOCUS's larger drag added by calculation. Run: python3 dragged.py WORK"""
from again import *
L = np.load(W / "drag-locus-P-all.npy")
for new, old in (("D3", "P3"), ("D1", "N1")):
    z = dict(np.load(W / f"{old}.npz")); A = L - np.load(W / f"drag-{old}-P-all.npy"); e = (z["clean"] / fit.H).mean(1).astype(float); F = steps(neighbors(e, np.zeros(len(e), int), e, np.zeros(len(e), bool)), e)      # true places
    p = np.load(W / f"cube-{old}-P-all.npy"); T = fit.turn(p[4:7] / 79.); scale = (158.11 + p[3]) / 128             # boxes back to levels in the list's own frame
    for k in ("P", "A", "B"): z[k] = (z[k] + np.stack([F @ A[c] for c in range(4)], 1) @ T.T * scale).astype(np.float32)
    np.savez(W / f"{new}.npz", **z); print(new, "from", old)
