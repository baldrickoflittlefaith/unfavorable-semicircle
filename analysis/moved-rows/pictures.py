"Shared: every picture of CHECKS.txt as height x width x 3 (-1 = pixel never shown). MOTH's chart is tested apart, in moth.py."
import sys, numpy as np
sys.path.insert(0, "analysis/jalvinsach-whole"); import common as C
THIRD = {"PORT", "RUN", "NODE", "CFO", "GEN", "COEF"}
def load():
    Z = np.load("analysis/shared-sources/set.npz"); P = {}; O = "viewer/composites/one-offs/"
    for k in Z.files:
        if not k.startswith(("Season", "SECOND", "JALV")): P[k] = Z[k].astype(np.int16)
    J = C.J.astype(np.int16).copy(); P["JALVINSACH"] = J; K = J.copy(); K[0] = -1; K[:, C.GRID] = -1; K[:, C.LINES] = -1; K[6::12] = -1; P["JALVINSACH, no grid"] = K
    P["FOLD, 37 wide"] = np.fromfile(O + "fold.rgb", np.uint8).reshape(-1, 37, 3).astype(np.int16)
    b = P["BROTHER"].reshape(-1, 3); P["BROTHER, 511 wide"] = b[:len(b) // 511 * 511].reshape(-1, 511, 3); r = P["RAPID"].reshape(-1, 3); P["RAPID, 499 wide"] = r[:len(r) // 499 * 499].reshape(-1, 499, 3)
    return dict(sorted(P.items(), key=lambda t: t[1].size))
