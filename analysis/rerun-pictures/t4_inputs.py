"PY -B analysis/rerun-pictures/t4_inputs.py OLDPICS.npz OUT.npz : the old picture file with the four sources added at their present sizes"
import numpy as np, sys
z = dict(np.load(sys.argv[1])); s = np.load("analysis/shared-sources/set.npz"); z = {k: v for k, v in z.items() if not k.startswith(("~LOCUS", "~BREADTH"))}
for k in ("FMI", "REVI", "STRAND", "BRING"): z[k] = np.where(s[k] < 0, -999, s[k]).astype(np.int16)
np.savez(sys.argv[2], **z)
