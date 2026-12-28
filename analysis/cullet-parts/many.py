"""As match.py, for candidates with many runs each. python -B many.py WORK/cages.json WORK/x.json PART[:undo[:flip]]"""
import sys, json; from match import *
a = [int(x) for x in sys.argv[3].split(":")]; T = target(*a); D = json.load(open(sys.argv[2])); L = {}; R = []; tn = name(T); C = {}
for k, runs in D.items():
    seen = {}
    for B in runs: seen.setdefault(str(name(B)), [B, 0])[1] += 1
    for d in ("", " | turned over"):
        f = lambda X: flip(X) if d else X; best = 0; nf = no = 0
        for s, (B, n) in seen.items():
            X = f(B); best = max(best, share(T, X))
            if len(X) == len(T): nf += n * full(T, X); no += n * order(T, X)
        R.append((nf / len(runs), no / len(runs), best, "%s%s | %d runs, %d lists" % (k, d, len(runs), len(seen))))
R.sort(reverse=True); print("faces of the part: %d | candidates: %d, two directions | runs: %d" % (len(T), len(D), sum(map(len, D.values()))))
for r in [r for r in R if r[0]] + [r for r in R if not r[0]][:4]: print("  FULL in %5.1f%% of runs, order only %5.1f%%, best %d of %d in place | %s" % (100 * r[0], 100 * r[1], r[2], len(T), r[3]))
random.seed(1); s = []
for _ in range(1000): X = [list(f) for f in T]; random.shuffle(X); s.append(share(T, X))
print("  the part's own faces in shuffled order, 1,000 times: most in place", max(s), "mean %.1f" % (sum(s) / 1000))
