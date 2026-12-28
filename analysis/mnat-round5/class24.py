"""class24.py STRANDS.pkl PUB.pkl : the object class of 24 letters in strands 3 and 5. Marks: CHECKS.txt, step 7"""
from words5 import *
T = np.array(list(b"Character_C"), float); g = np.random.default_rng(3); ORD = np.array([g.permutation(T) for _ in range(20000)]); Y = []
def err(y, C): C = np.atleast_2d(C); d = y - C; b = np.clip(d.mean(1), -4, 4); return np.sqrt(((d - b[:, None]) ** 2).mean(1))
for n, a in ((3, 624), (5, 843)):
    y = read(O[n], WT[n], a, 24); e = [err(y[i:i + 11], T)[0] for i in range(14)]; s = err(y[13:], ORD); print("strand %d: sigma %.1f; error at the end %.1f, best of the other 13 places %.1f, best of 20,000 orders %.1f (%d as good); length field %.0f" % (n, LO[n][0], e[13], min(e[:13]), s.min(), (s <= e[13]).sum(), read(O[n], WT[n], a - 4, 1)[0] - 1)); Y.append((y - (y[13:] - T).mean(), 1 / LO[n][0] ** 2))
y = sum(v * w for v, w in Y) / sum(w for _, w in Y); v = verdict(y[:13], 4.); print("first 13 letters as words: %s (margin %.1f, error %.1f)" % (v[3] or "open", v[1], v[2]))
for t in ("FirstPerson", "ThirdPerson", "First_Person_", "BP_FirstPerso"):
    if len(t) == 13: print("  ", t, round(float(err(y[:13], list(t.encode()))[0]), 1))
pub = sorted({x[5] for p in q for x in entries(p[1]) if x[5].endswith(b"Character_C")}); print("public classes that end so:", len(pub), "lengths", sorted(collections.Counter(len(x) for x in pub).items()), "| of 24 letters, errors", [round(float(err(y, list(x))[0]), 1) for x in pub if len(x) == 24])
