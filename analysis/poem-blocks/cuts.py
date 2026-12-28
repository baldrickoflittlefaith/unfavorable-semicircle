"""cuts.py   Where does the last chunk of a word begin, and is anything left over?   nice python3 -B analysis/poem-blocks/cuts.py > analysis/poem-blocks/cuts.txt"""
import math
from lib import *
g = np.random.default_rng(11); N = 10000; cs = real; C = cs.cuts(cs.b); WD = [TEXT[a:e] for a, e in cs.words]; U = [u for u in range(len(C)) if C[u][1] > 1]; c = np.array([C[u][0] for u in U]); n = np.array([C[u][1] for u in U])
P_ = []
def rep(name, x, null, more=""): p = p_of(x, null); P_.append((name, p)); print("  %s: %.4g | shuffles: mean %.4g, most extreme %.4g, p %.4g %s" % (name, x, np.mean(null), max(null), p, more))
turnback = sum(any(cs.b[w[k]] == 0 and cs.b[w[k + 1]] > 0 for k in range(len(w) - 1)) for w in cs.inner); a = [sum(any(b[w[k]] == 0 and b[w[k + 1]] > 0 for k in range(len(w) - 1)) for w in cs.inner) for b in (cs.A(g) for _ in range(N))]
print("words that go down again after a sideways step:", turnback, "| shuffles A: mean %.1f, least %d of %d" % (np.mean(a), min(a), N))
print("words of 2 or more letters:", len(U), "| wholly side by side (c = 0):", (c == 0).sum(), "| turned inside:", ((c > 0) & (c < n - 1)).sum(), "| nothing joined:", (c == n - 1).sum(), "| one letter:", len(C) - len(U))
print("cut c by length n of the word:"); [print("  n = %2d: " % k, dict(sorted(collections.Counter(c[n == k].tolist()).items()))) for k in sorted(set(n))]
print("words with a joined part (single letters + rest):", " ".join(WD[u][:C[u][0]] + "+" + WD[u][C[u][0]:] for u in U if C[u][0] < C[u][1] - 1))
def shufB(): q = c.copy(); [q.__setitem__(n == k, g.permutation(c[n == k])) for k in set(n)]; return q
def shufF(): return np.minimum(np.floor(g.permutation((c + .5) / n) * n), n - 1).astype(int)
print("\na SAME WORD, SAME CUT"); lw = [WD[u].lower().strip(".,") for u in U]; pr = [(i, j) for i in range(len(U)) for j in range(i) if lw[i] == lw[j] and n[i] == n[j]]
f = lambda q: sum(q[i] == q[j] for i, j in pr); rep("pairs of equal words with equal cut, of %d" % len(pr), f(c), [f(shufB()) for _ in range(N)])
d = collections.defaultdict(list); [d[lw[k]].append(WD[U[k]][:c[k]] + "+" + WD[U[k]][c[k]:] if c[k] < n[k] - 1 else WD[U[k]]) for k in range(len(U))]; print("   repeated words:", {k: v for k, v in d.items() if len(v) > 1})
print("\nb FILLING IN OF WORDS (autocomplete)"); bk = open(A + "/widths-and-delock/public/1342-0.txt", encoding="utf-8").read().lower(); cnt = collections.Counter(re.findall(r"[a-z]+", bk)); voc = cnt.most_common()
rk = {}
def rank(w, k):
    if (w, k) not in rk: me = cnt.get(w, 0); rk[w, k] = sum(1 for v, m in voc if m > me and v.startswith(w[:k])) if k else sum(1 for v, m in voc if m > me)
    return rk[w, k]
J = [k for k in range(len(U)) if c[k] < n[k] - 1]; score = lambda q: -np.mean([math.log1p(rank(lw[k], min(int(q[k]), len(lw[k])))) for k in range(len(U)) if q[k] < n[k] - 1])
rep("mean log(1 + commoner words with the same beginning), sign turned", score(c), [score(shufB()) for _ in range(2000)]); freq = np.array([math.log1p(cnt.get(w, 0)) for w in lw])
h = lambda q: np.mean(freq[q < n - 1]) - np.mean(freq[q == n - 1]); rep("words with a joined part are commoner (difference of log counts)", h(c), [h(shufB()) for _ in range(2000)]); h0 = lambda q: np.mean(freq[q == 0]) - np.mean(freq[q > 0]); rep("words wholly joined are commoner", h0(c), [h0(shufB()) for _ in range(2000)])
print("\nc-e WHICH CHANCE RULE GIVES THE CUTS?")
cat = lambda q: np.array([[((q == 0) & m).sum(), ((q > 0) & (q < n - 1) & m).sum(), ((q == n - 1) & m).sum()] for m in (n == 2, n == 3, (n > 3) & (n < 6), n > 5)]).ravel()
def draw(model, th):
    if model == "even": return (g.random(len(n)) * n).astype(int)
    if model == "hazard": return np.minimum(g.geometric(th[0], len(n)) - 1, n - 1)
    if model == "first+hazard": q = np.minimum(g.geometric(th[1], len(n)), n - 1); q[g.random(len(n)) < th[0]] = 0; return q
    if model == "whole or even": q = n - 1; t = g.random(len(n)) < th[0]; return np.where(t, (g.random(len(n)) * (n - 1)).astype(int), q)
at0 = c.sum() + 0; turns = (c < n - 1).sum(); h1 = turns / (turns + c.sum()); w0 = (c == 0).mean(); late = (c > 0) & (c < n - 1); h2 = late.sum() / (late.sum() + (np.minimum(c, n - 1) - 1).clip(0).sum()); tw = turns / len(c)
LL = {"even": -np.log(n).sum(), "hazard": sum((q * math.log(1 - h1)) + (math.log(h1) if q < m - 1 else 0) for q, m in zip(c, n)), "first+hazard": sum(math.log(w0) if q == 0 else math.log(1 - w0) + (q - 1) * math.log(1 - h2) + (math.log(h2) if q < m - 1 else 0) for q, m in zip(c, n)), "whole or even": sum(math.log(tw / (m - 1)) if q < m - 1 else math.log(1 - tw) for q, m in zip(c, n))}
for model, th in (("even", ()), ("hazard", (h1,)), ("first+hazard", (w0, h2)), ("whole or even", (tw,))):
    S = np.array([cat(draw(model, th)) for _ in range(5000)]); E = S.mean(0) + .2; x2 = lambda o: ((o - E) ** 2 / E).sum(); nul = [x2(o) for o in S]
    print("  %-14s settings %s | log likelihood %.1f, free numbers %d | misfit %.1f, middle of its own draws %.1f, p %.4f" % (model, ["%.3f" % t for t in th], LL[model], len(th), x2(cat(c)), np.median(nul), p_of(x2(cat(c)), nul)))
z = (c[late] - .5) / (n[late] - 2) if late.sum() else 0; print("  place of the turn inside the word, 0 = after the first letter, 1 = before the last pair: mean %.2f (even: 0.50 +- %.2f)" % (z.mean(), .29 / math.sqrt(late.sum())))
print("\nf IS ANYTHING LEFT? (shuffles B: cuts exchanged among words of equal length)")
def feats(q):
    v = np.where(n > 1, q / np.maximum(n - 1, 1), 0); t = (q < n - 1).astype(float); o = {}
    for nm, s in (("cut/(n-1)", v), ("joined or not", t)):
        s = s - s.mean(); ac = [(s[k:] * s[:-k]).sum() / (s * s).sum() for k in range(1, 11)]; o[nm + ": neighbours alike, distance 1"] = ac[0]; o[nm + ": largest likeness, distances 1 to 10"] = max(map(abs, ac))
    o["joined or not: fewest runs (sign turned)"] = -(1 + (t[1:] != t[:-1]).sum()); L = np.array([TEXT[:cs.words[u][0]].count("\n") for u in U]); o["joined or not: unevenness between lines"] = sum((t[L == k].sum() - t.mean() * (L == k).sum()) ** 2 / ((L == k).sum()) for k in range(19)); o["trend along the poem"] = abs(np.corrcoef(np.arange(len(t)), t)[0, 1])
    return o
x = feats(c); nul = [feats(shufB()) for _ in range(N)]; [rep(k, v, [m[k] for m in nul]) for k, v in x.items()]
L = np.array([TEXT[:cs.words[u][0]].count("\n") for u in U]); print("  joined words of all words with 2 letters or more, by line:", " ".join("%d/%d" % ((c < n - 1)[L == k].sum(), (L == k).sum()) for k in range(19)))
print("\nGAPS between words: blocks in the gap, after a word that ended"); G = collections.Counter((cs.ended(cs.b, u), "space" if set(TEXT[cs.words[u][1]:cs.words[u + 1][0]]) == {" "} else "line end", int(cs.b[w].sum())) for u, w in enumerate(cs.gaps)); [print("  ", *k, ":", v) for k, v in sorted(G.items())]
gb = np.array([cs.b[w].sum() for w in cs.gaps]); ty = [(cs.ended(cs.b, u)) for u in range(len(cs.gaps))]; sp = [u for u in range(len(cs.gaps)) if len(TEXT[cs.words[u][1]:cs.words[u + 1][0]]) == 1]
nx = lambda gg: sum(1 for i, u in enumerate(sp) if gg[i] < 2 and cs.inner[u + 1] and cs.b[cs.inner[u + 1][0]] == 0); s0 = [u for u in sp]; base = np.array([gb[u] for u in s0]); grp = np.array([ty[u] for u in s0])
def sg(): q = base.copy(); [q.__setitem__(grp == k, g.permutation(base[grp == k])) for k in sorted(set(grp))]; return q
rep("gaps with a missing block before a word wholly joined at its start", nx(base), [nx(sg()) for _ in range(N)])
H = lambda v: -sum(x / sum(v) * math.log2(x / sum(v)) for x in v if x); free = sum(H(list(collections.Counter(c[n == k].tolist()).values())) * (n == k).sum() for k in set(n)); most = np.log2(n).sum()
gs = sum(H(list(collections.Counter(base[grp == k].tolist()).values())) * (grp == k).sum() for k in set(grp)); print("\nROOM for a second text: cuts, as they are used %.0f bits (every cut equally often: %.0f); gaps %.0f bits; together %.0f bits = %.0f letters of 5 bits" % (free, most, gs, free + gs, (free + gs) / 5))
print("\ntests in this list:", len(P_), "| corrected mark p <", round(.05 / len(P_), 4), "| pass:", [k for k in P_ if k[1] * len(P_) < .05], "| below 0.05 uncorrected:", [k for k in P_ if k[1] < .05])
