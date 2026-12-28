"""planted2.py STRANDS PUB S.pkl : the planted test of step 2 for the class under 2.0 with 2,400 names. The argument list is that of words5.py plus the averaged strands."""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/mnat-round5")
from words5 import *; S = pickle.load(open(sys.argv[3], "rb")); T = collections.Counter(); r = np.random.default_rng(61); ok = [n for n, d in S.items() if d["sg"] < 2]; cand = [t for t, w in NAMES.items() if 8 <= len(t) <= 30 and len(w) == 1 and re.search(r"[A-Za-z]{3}", t)]; B = collections.defaultdict(list)
for t in r.permutation(cand)[:2400]:
    d = S[int(r.choice(ok))]; e = np.concatenate([d["er"][j] for j in r.permutation(len(d["er"]))[:12]])[:len(t)]; i = next(iter(NAMES[t])); sk = {u for u in SPLIT.findall(t) if W1[u] <= {i}}
    if len(e) < len(t): continue
    v = verdict(np.array(list(t.encode())) + e, d["sg"], 20, sk); T["planted"] += 1; T[v[3] or "none"] += 1; T[(v[3] or "none") + " right"] += v[0] == t; B[int(min(v[1], 12))].append(v[0] == t)
print(dict(T)); print("right by margin:", {k: "%d of %d" % (sum(v), len(v)) for k, v in sorted(B.items())})
