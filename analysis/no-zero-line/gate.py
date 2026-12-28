"""gate.py GROUP KIND FROM TO OUT.tsv FOLDER : makes and tests the sounds of CHECKS.txt. GROUP dev or gate; KIND plain, text or file."""
import sys, os; sys.dont_write_bytecode = True
import time, numpy as np, core, sounds
G, K, A, B, O, D = sys.argv[1:7]; os.makedirs(D, exist_ok=True)
with open(O, "a") as o:
    for i in range(int(A), int(B)):
        t = time.time(); x, sr, truth, r = sounds.make(K, i, G, D); q = core.run(x, sr, 60, 1)
        z = q[0] if q else (0, 0, 0, "-", 0, (), 0, 0, 0); right = bool(r) and (abs(z[4]/r-1) < 1e-3 or (z[3] == "hard" and min(abs(z[4]/r-round(z[4]/r)), abs(r/max(z[4], 1)-round(r/max(z[4], 1)))) < 2e-3))
        o.write(f"{G}\t{K}\t{i}\t{truth}\t{z[0]:.2f}\t{z[1]}\t{z[2]:.2f}\t{z[3]}\t{z[4]:.3f}\t{z[5]}\t{z[6]:.3f}\t{'right' if right else ''}\t{core.top_pitch(x, sr):.0f}\t{time.time()-t:.0f} s\n"); o.flush()
