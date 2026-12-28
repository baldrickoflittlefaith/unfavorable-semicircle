"""Galleries for test 3.   PY -B analysis/rerun-pictures/t3_inputs.py OLD_G2.npz OUT_A.npz OUT_B.npz
OLD_G2: analysis/blends/6_gallery.py's output. A: the old set with FMI, REVI, STRAND at true size and BRING added. B: everything from set.npz."""
import numpy as np, sys
g = dict(np.load(sys.argv[1])); s = np.load("analysis/shared-sources/set.npz"); nan = lambda a: np.where(a < 0, np.nan, a).astype(np.float32); print("old sizes:", {k: g[k].shape[:2] for k in ("FMI", "REVI", "STRAND")})
for k in ("FMI", "REVI", "STRAND", "BRING"): g[k] = nan(s[k])
np.savez_compressed(sys.argv[2], **g); b = {}
for k in s.files:
    if k in ("EL", "LEE", "CAB", "RIA", "MUL", "GOLDEN", "HARVEST") or "bottom right" in k and "GOLDEN" in k: continue
    b[{"Season 16": "S16", "Season 17": "S17"}.get(k, k)] = nan(s[k])
np.savez_compressed(sys.argv[3], **b); print("A", len(g), "B", len(b), "arrays (EL, RIA, LEE, CAB and MUL come from their own files)")
