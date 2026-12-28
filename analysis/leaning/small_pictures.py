"""BROTHER and CLEAN for the scripts of analysis/drawn-letters.   PY -B analysis/leaning/small_pictures.py WORK     writes WORK/pictures.npz as pictures.py there would"""
import sys, numpy as np; sys.path.insert(0, "analysis/leaning"); from fix import load
Z = load(); P = {}
for k in ("BROTHER", "CLEAN"): a = Z[k].astype(np.float32).copy(); a[a < 0] = np.nan if np.nanmin(a) >= -1 else 0; P[f"{k}|{k.lower()}"] = a
np.savez(sys.argv[1] + "/pictures.npz", **P); print({k: v.shape for k, v in P.items()})
