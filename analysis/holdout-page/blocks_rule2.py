"""blocks_rule2.py > blocks_rule2.txt : the rule found by blocks_rule.py (files of 250 stored characters) tested with its setting fixed. Plan and mark: CHECKS-blocks.txt. Run from the project folder. Needs numpy."""
import contextlib, io, sys
import numpy as np
sys.path.insert(0, "analysis/holdout-page")
src = open("analysis/holdout-page/blocks_rule.py").read().split("best = search")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
silent = np.array(marks + ends)
def borders(points): return rule(per_turn(np.asarray(points, int), np.ones(len(points), int), 0), 250, 0)
fit = lambda points: int((borders(points) == border).sum())
print("fixed rule, files of 250 stored characters:", fit(silent), "of 23")
R = np.random.default_rng(2); c = np.array([fit(R.integers(0, N + 1, len(silent))) for _ in range(100000)])
print("(a) 100,000 texts with 30 silent characters at random places: best %d, middle %d, with 23: %d" % (c.max(), np.median(c), (c == 23).sum()))
stored = "\n".join(raw) + "\n"; assert len(stored) == 738
print("(b) borders that remain when one silent character is left out")
i = 0
for j, ch in enumerate(stored):
    if ch in ",.\n":
        h = sum(x not in ",.\n" for x in stored[:j]); p = list(silent); p.remove(h)
        print("   %-10s after %r: %d" % ({"\n": "line end", ",": "comma", ".": "full stop"}[ch], stored[max(0, j - 12):j].replace("\n", "/"), fit(p)))
print("(c) the last three stored characters of each file, and the noise that is missing")
text = stored * 8; h = "".join(heard) * 8; b = borders(silent)
for k in range(23): print("   file %2d ends %r | missing %r" % (k, text[250 * k + 247:250 * k + 250], h[b[k] - 1]))
print("length of a turn as stored 738; 23 files x 250 = 5,750 stored characters, %d with a noise, %d heard" % (b[-1], b[-1] - 23))
