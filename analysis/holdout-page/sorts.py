"""sorts.py : do noises of one sort stand together in the order a..z A..Z space? Sorts from analysis/holdout-file/numbers_test.txt: how many of the four neighbouring pairs of values in a group stand on the same side in over 98.5 % of groups (0, 1 or 2 quiet halves). This uses neither the clock nor the joins. The order was known when this was written."""
import re, random
AL = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "; k = {}
for m in re.finditer(r"^'(.)'\s+\[([^\]]+)\]", open("analysis/holdout-file/numbers_test.txt").read(), re.M): k[m[1]] = sum(float(v) > .985 for v in m[2].split())
o = sorted(k, key=AL.index); print("noise and number of quiet halves: " + "  ".join("%r %d" % (c, k[c]) for c in o)); runs = lambda s: 1+sum(a != b for a, b in zip(s, s[1:])); s = [k[c] for c in o]; r = random.Random(1); h = []
for _ in range(100000): t = s[:]; r.shuffle(t); h.append(runs(t))
print("stretches of one sort: %d; 100,000 random orders: at least %d, middle %d" % (runs(s), min(h), sorted(h)[50000]))
