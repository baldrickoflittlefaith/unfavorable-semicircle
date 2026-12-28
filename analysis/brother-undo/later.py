"""Later addition: two other learners, and moves of single blocks.   python -B analysis/brother-undo/later.py > analysis/brother-undo/later.txt"""
import sys; sys.path[:0] = ["analysis/brother-undo", "analysis/brother-corner"]
from brother import *; from plant import made
from sklearn.ensemble import RandomForestClassifier as F, RandomForestRegressor as R
from sklearn.linear_model import LogisticRegression as L


def back(new, old, kind):
    out = []
    for a, b in ((ONE, TWO), (TWO, ONE)):
        x, t = patches(new, a, 2), state(old[a]); m = F(500, min_samples_leaf=20, max_features=8, oob_score=True, n_jobs=1, random_state=0) if kind == "forest" else L(max_iter=300); m.fit(x, t)
        q = m.oob_decision_function_ if kind == "forest" else m.predict_proba(x); lit = np.sort(1 - q[:, 0])[::-1]; out.append(right(called(m.predict_proba(patches(new, b, 2)), lit[(t > 0).sum()]), state(old[b])))
    return out


def ahead(new, old):
    out = []
    for a, b in ((ONE, TWO), (TWO, ONE)): q = R(200, min_samples_leaf=20, max_features=8, n_jobs=1, random_state=0).fit(patches(old, a, 2), new[a]).predict(patches(old, b, 2)); out.append(((q - new[b]) ** 2).mean() / new[b].var())
    return out


for name, n, o in [("BROTHER", NEW, OLD)] + [(f"made, {k} {h}", w, o) for o, w, k, h in map(made, range(1, 6))]: print(name, "| lit right: forest", show(back(n, o, "forest")), "logistic", show(back(n, o, "logistic")), "| forward forest, spread left over", show(ahead(n, o)), flush=True)
best = {}
for y in range(116, 396, 24):
    for x in range(116, 396, 24):
        s = slice(y, y + 24), slice(x, x + 24)
        if PAIRS[s].all() and min((NEW[s] > 30).sum(), (OLD[s] > 30).sum()) >= 40:
            v = {(i, j): np.corrcoef(NEW[s].ravel(), np.roll(OLD, (i, j), (0, 1))[s].ravel())[0, 1] for i in range(-2, 3) for j in range(-2, 3)}; k = max(v, key=v.get); best[k] = best.get(k, 0) + 1
print("best move of blocks of 24 x 24 pixels:", best)
