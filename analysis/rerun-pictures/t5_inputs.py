"Inputs of test 5.   PY -B analysis/rerun-pictures/t5_inputs.py OUT_FOLDER : ALL.npz every separated part, all pixels; LIT.npz without the commonest colour; MIX and LUCK, whole and lit"
import numpy as np, sys
s = np.load("analysis/shared-sources/set.npz"); O = sys.argv[1]; r = np.random.default_rng(3)
K = [k for k in s.files if (k.startswith(("JALVINSACH ", "FOND ", "GOLDEN ", "HARVEST ")) and "GOLDEN bottom" not in k)]; A = {k.replace(" ", "_").replace(",", ""): s[k].reshape(-1, 3) for k in K}
A["GOLDEN_bottom_left_whole"] = np.r_[s["GOLDEN bottom left, first"].reshape(-1, 3), s["GOLDEN bottom left, second"].reshape(-1, 3)]; A = {k: v[v.min(1) >= 0].astype(float) for k, v in A.items()}
A["MUL_noise_with_colour"] = np.load("analysis/cab-mul/data/meta.npz")["mbg"].astype(float); A["MUL_noise_with_colour"] = A["MUL_noise_with_colour"][A["MUL_noise_with_colour"].min(1) >= 0]
def lit(X): q = np.round(X / 3).astype(int); u, c = np.unique(q, axis=0, return_counts=True); m = u[c.argmax()] * 3; return X[np.abs(X - m).max(1) > 4]
sh = lambda X: np.stack([r.permutation(X[:, c]) for c in range(3)], 1)
M = {f"{k}__{n}": np.abs(np.array(c) - v) for k, v in A.items() if "MUL" not in k for n, c in (("orange", (253, 120, 0)), ("blue", (20, 60, 200)), ("green", (60, 170, 90)))}
L = {f"{k}__{e}": sh(lit(v)) for k, v in A.items() if "MUL" not in k for e in range(5)}
three = lambda d: {k: v[:, None, :] for k, v in d.items()}
np.savez(O + "/all.npz", **three(A)); np.savez(O + "/lit.npz", **three({k: lit(v) for k, v in A.items()})); np.savez(O + "/mix_all.npz", **three(M)); np.savez(O + "/mix_lit.npz", **three({k: lit(v) for k, v in M.items()})); np.savez(O + "/luck.npz", **three(L))
for k, v in A.items(): print(k, len(v), "pixels,", len(lit(v)), "without the commonest colour")
