"""tail.py STRANDS PUB S.pkl : step 6. Rows of words on the end of the 13-letter name"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/mnat-round5")
from words5 import *; S = pickle.load(open(sys.argv[3], "rb")); y = pickle.load(open(sys.argv[3] + ".y13", "rb")); sg = S[64]["sg"]; r = np.random.default_rng(8)
def ends(z):
    """best row for each start: score a letter against a flat list of 62 signs"""
    o = []
    for a in range(5):
        u = z[a:]; v = decode(u, sg, B=20); o.append((v[2] + len(u) * math.log(62), a, v[0], v[1], v[3]))
    return sorted(o, reverse=True)
o = ends(y); print("by start (gain over chance letters, start, row, margin, error):"); [print("   %.1f  from place %d  %-14s margin %.1f error %.2f" % (g, a + 1, w, m, e)) for g, a, w, m, e in o]
g0 = next(g for g, a, *_ in o if a == 2); print("row from place 3:", next(x[2:] for x in o if x[1] == 2)); n = 0; N = 0
for k in range(400): z = r.permutation(y) if k else y[::-1]; n += ends(z)[0][0] >= g0; N += 1
print("backwards and shuffled with a row as good, from any place: %d of %d" % (n, N)); cand = [t for t, w in NAMES.items() if 9 <= len(t) <= 11 and len(SPLIT.findall(t)) == 2 and len(w) >= 2 and t.isalpha()]; T = collections.Counter()
for t in r.permutation(cand)[:300]:
    u = "".join(r.choice(list("abcdefghijklmnopqrstuvwxyz"), 13 - len(t))) + t; e = np.concatenate([S[64]["er"][j] for j in r.permutation(len(S[64]["er"]))[:12]])[:13]; x = ends(np.array(list(u.encode())) + e)[0]; T["planted"] += 1
    if x[3] >= 2 and x[4] < 1.4 * sg and x[0] >= g0: T["passes"] += 1; T["right"] += x[2] == t or x[2].endswith(t)
print("PLANTED with chance letters in front:", dict(T))
