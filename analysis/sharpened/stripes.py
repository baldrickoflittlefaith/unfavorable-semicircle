"""FOND lines and the rule of A.   nice PY -B analysis/sharpened/stripes.py FOLDERS_WITH_PHOTOGRAPHS > analysis/sharpened/stripes.txt"""
from measure import *
T, _ = load(); a, m = real()["FOND lines"]; j = Judge(T, feats(T, np.ones(m.shape, bool))); r = np.random.default_rng(3)
def rule(x): p = j.score(j.new(stats(x, m)))[1]; return any(p[g] >= .1 for g in p if g[0] in "95") and all(p[g] < .03 for g in ("untouched", "noise", "posterised", "dithered", "edges"))
print("FOND lines", rule(a), "| rows shuffled, 20 times", sum(rule(r.permutation(a, axis=0)) for _ in range(20))); o = []
for i in range(40):
    c = []
    while len(c) < m.shape[1]: c += [r.integers(0, 256, 3) * (r.random(3) < .6)] * (1 if i % 2 else r.integers(2, 5))
    o.append(rule(video(q8(np.array(c[:m.shape[1]])[None] + r.normal(0, r.uniform(10, 60), m.shape + (3,))))))
print("our stripes that pass", sum(o), "of", len(o))
