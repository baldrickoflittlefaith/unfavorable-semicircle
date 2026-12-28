"""BROTHER's brightness steps and colours, frame by frame (no averaging). python -B -I analysis/brother-texture/levels.py > levels.txt"""
import re, sys; from pathlib import Path; import numpy as np
P = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(P / "analysis/pictures-study"))
from pic import load; from unrate import fit, source_index
F = sorted((f for f in (P / "viewer/composites/series").glob("brother-*.rgb") if f.stem != "brother-2b"), key=lambda f: int(re.search(r"\d+", f.stem)[0]))
X = load(F).astype(int); 
for c in range(3):
    h = np.bincount(X[:, c], minlength=256); print("RGB"[c], "share at 0-3 %.3f; peaks above 3:" % (h[:4].sum() / h.sum()), [(int(v), int(h[v])) for v in range(4, 255) if h[v] == h[max(4, v - 4):v + 5].max() and h[v] > 150])
    print("   per 10 levels:", (h[:250].reshape(25, 10).sum(1) / h.sum()).round(4))
on = X > 40; k = on @ [4, 2, 1]; h = np.bincount(k, minlength=8) / len(k); print("channels lit (>40):", {("".join("RGB"[i] if j >> (2 - i) & 1 else "-" for i in range(3))): round(float(h[j]), 4) for j in range(8)})
sat = X > 200; k = sat @ [4, 2, 1]; h = np.bincount(k, minlength=8) / len(k); print("channels above 200:", {("".join("RGB"[i] if j >> (2 - i) & 1 else "-" for i in range(3))): round(float(h[j]), 4) for j in range(8)})
print("first 12 frames", X[:12].tolist()); print("last 40 frames of video 31", X[-40:].tolist())
