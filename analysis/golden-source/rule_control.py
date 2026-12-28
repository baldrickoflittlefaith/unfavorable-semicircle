"""rule_control.py DIR : is it SoundTouch's rule? One run laid with the rule as it is, and with wrong rules at the same weight."""
import undo2 as u, numpy as np, sys
i = [j for j, q in enumerate(np.r_[0, u.br]) if u.t[q] == 1106][0]; a, b = np.r_[0, u.br][i], np.r_[u.br, len(u.t)][i]; R0 = u.rule
W = {"rule as in the source code": R0, "constant part taken off (45)": lambda y, k: R0(y, k, 45.), "place always the middle": lambda y, k: np.full(u.NO, u.HALF), "rule turned round (window mirrored)": lambda y, k: 34.5-R0(y, k), "rule of a piece 100 further on": lambda y, k: R0(y, min(k+100, 8000))}
for n, f in W.items(): u.rule = f; y, e, o, c, d = u.undo2(a, b); print("%-38s names %.3f within 10 samples; left over %.2f %.2f %.2f" % (n, (d <= 1).mean(), *np.percentile(e, [50, 90, 99])), flush=True)
