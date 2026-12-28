"""Which frames of DELOCK's opening are in UPRIGHT, and what is left then? python -B opening.py RAR WORK ; marks: CHECKS.txt, test 1c."""
import sys; from lib import *; import upright as U, moments as M
z, keep, D, d, W = M.z, M.keep, U.D, U.d, U.W
n = 360; S = np.array([M.Tn(f - d) for f in D[:n]]); C = np.array([M.Tn(D[:k + 1].mean(0) - d) for k in range(n)])
print("DELOCK's frames 0 to 119, change on arriving (middle 40 % of levels would hide small ones; mean of all pixels):", np.round(np.abs(np.diff(D[:120], axis=0)).mean((1, 2)), 1).tolist())
for c in ("WebM", "MP4"):
    for nm, T in (("single frame", S), ("average of 0 to n", C)):
        q = [M.score(r, keep, T) for r in z[c + "_hr"]]; b = [int(x.argmax()) for x in q]; print(f"{c}, {nm}: first half names {b[0]} ({q[0][b[0]]:.3f}; on the second half {q[1][b[0]]:.3f}), second half names {b[1]} ({q[1][b[1]]:.3f}; on the first {q[0][b[1]]:.3f})")
        if T is S: print("   by frame, both halves together:", {k: round(float((q[0][k] + q[1][k]) / 2), 2) for k in (0, 1, 2, 3, 5, 8, 12, 16, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90, 120, 150, 200, 300)})
np.savez(W + "/opening.npz", S=S, C=C)
if len(sys.argv) > 3:
    a, b = [int(x) for x in sys.argv[3].split("-")]; e = D[a:b + 1].mean(0); U.d = e; print(f"--- UPRIGHT with DELOCK's frames {a} to {b}"); O = {}
    for c, f in U.FS.items(): O[c] = U.study(frames(f)[U.ix].astype("f4"), c)
    print(f"remainders of the two copies {co(O['WebM']['R'], O['MP4']['R']):.3f}"); np.savez(W + "/upright2.npz", **{f"{q}_{k}": v for q, o in O.items() for k, v in o.items()}, e=e)
