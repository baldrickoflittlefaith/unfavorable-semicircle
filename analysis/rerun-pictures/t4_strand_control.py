"""Test 4, control at STRAND's size: 12 cuts of DUAL, 599 x 499, that hold part of the source of GOLDEN's top right; same script, same marks.
PY -B analysis/rerun-pictures/t4_strand_control.py inputs PICS4.npz OUT.npz   then t4_search.py OUT.npz DIR same CUT0,...,CUT11 "GOLDEN top right, second"   then ... judge DIR"""
import numpy as np, sys, pickle
r = np.random.default_rng(6); C = [(int(r.integers(0, 200)), int(r.integers(0, 170))) for _ in range(12)]          # places: row, column of the cut in DUAL
if sys.argv[1] == "inputs":
    z = dict(np.load(sys.argv[2]))
    for i, (y, x) in enumerate(C): z[f"CUT{i}"] = z["DUAL"][y:y + 499, x:x + 599]
    np.savez(sys.argv[3], **z)
else:
    n = 0
    for i, (y, x) in enumerate(C):
        d = pickle.load(open(f"{sys.argv[2]}/same-CUT{i}.pkl", "rb"))[3].get("GOLDEN top right, second"); J, Z, A, B = [d[k] for k in "JZAB"]; right = J[3] == 4 and abs(J[1] + y) <= 2 and abs(J[2] - 384 + x) <= 2
        near = A[3] == B[3] and abs(A[1] - B[1]) <= 2 and abs(A[2] - B[2]) <= 2; hit = J[0] >= 1.2 * .086 and Z[0] >= 1.2 * 9.8 and near and max(J[11], Z[11]) < 2 / 3 and right; n += hit
        print(f"cut from row {y}, column {x}: J {J[0]:.3f}, Z {Z[0]:.1f}, right place {right}, halves agree {near}, next best {max(J[11], Z[11]):.2f} of the peak: {'HIT' if hit else 'no hit'}")
    print("hits", n, "of", len(C))
