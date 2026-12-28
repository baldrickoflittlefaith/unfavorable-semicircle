"Inputs of test 2: OUT.npz holds the five pictures at their present sizes, the old positives, and woven ones made by us.   PY -B analysis/rerun-pictures/t2_inputs.py OLDPICS.npz REAL.npz PLANTED.npz   (OLDPICS from analysis/speckle/build.py)"
import numpy as np, sys
o = np.load(sys.argv[1]); s = np.load("analysis/shared-sources/set.npz"); base = {k: o[k] for k in ("GOLDEN-2022", "HARVEST", "DEPTH")}
x = np.fromfile("viewer/composites/one-offs/cullet.rgb", np.uint8).reshape(-1, 3).astype(np.int16); d = np.abs(np.diff(x.astype(int), axis=0)).max(1) > 1
at = [int(d[np.arange(len(d)) % 6 == p].sum()) for p in range(6)]; p = int(np.argmin(at)); print("CULLET: changes from frame k to k+1, by k mod 6:", at, "-> frames", p + 1, "mod 6 are the repeats"); c = x[np.arange(len(x)) % 6 != (p + 1) % 6]; print("left", len(c), "=", len(c) / 960, "rows")
f = lambda a: np.where(a < 0, -999, a).astype(np.int16)
N = {"FMI": f(s["FMI"]), "REVI": f(s["REVI"]), "BRING": f(s["BRING"]), "STRAND": f(s["STRAND"]), "STRAND rows 0-248": f(s["STRAND"][:249]), "CULLET": c[:960 * 452].reshape(452, 960, 3)}
np.savez(sys.argv[2], **base, FOND=o["FOND"], JALVINSACH=o["JALVINSACH"], **N)
W = {}; r = np.random.default_rng(1)
for k, a in N.items():
    h, w = a.shape[:2]; y, x = np.mgrid[:h, :w]
    for q in ("BROTHER", "PORT", "BRILL", "RUN"):
        S = f(np.round(o[q])); S = np.where(S < 0, 0, S)
        if S.shape[0] < h or S.shape[1] < w: S = np.tile(S, (-(-h // S.shape[0]), -(-w // S.shape[1]), 1))
        i, j = r.integers(0, S.shape[0] - h + 1), r.integers(0, S.shape[1] - w + 1); b = np.where(a < 0, -999, S[i:i + h, j:j + w])
        for n, m in (("rows", y % 2 == 1), ("columns", x % 2 == 1), ("grid", (y % 2 == 1) & (x % 2 == 1))): W[f"{k} + {q} by {n}"] = np.where(m[..., None], b, a).astype(np.int16)
        W[f"{q} alone as {k}"] = b.astype(np.int16)
np.savez(sys.argv[3], **base, **W); print(len(W), "made pictures")
