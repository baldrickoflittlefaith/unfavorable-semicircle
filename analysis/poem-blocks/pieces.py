"""pieces.py   The piece rule: single characters, or runs to the next space.   nice python3 -B analysis/poem-blocks/pieces.py > analysis/poem-blocks/pieces.txt"""
from lib import *
def parse(cs, b, rule="main"):
    """least number of steps against the rule, runs, and the block of every slot in that cut. States between slots: 0 = next character starts a piece, n>0 = inside a run of n characters so far."""
    T = cs.text; M = len(T) - 1; which = np.zeros(M, int); pos = np.zeros(M, int)
    for k in range(len(cs.b)):
        for q in range(cs.idx[k], cs.idx[k + 1]): which[q] = k; pos[q] = q - cs.idx[k]
    fb = np.minimum(b, cs.r); best = {(0, 0): (0, 0, None)}                                  # (length of the piece before this character, blocks so far in this step) -> cost, runs, history
    for i in range(M):
        new = {}; k = which[i]; last = pos[i] == cs.r[k] - 1; nxt_cr = T[i + 1] == "\r"
        for (n, acc), (co, ru, hi) in best.items():
            opts = []                                                                        # (block, new n, new run?)
            if T[i] == "\r": opts = [(0, -1, 0)]
            elif n == -1: opts = [(1, 0, 0)]                                                 # after CR LF
            elif n == 0:
                opts = [(1, 0, 0)]
                if not nxt_cr and not (rule == "no start on a space" and T[i] == " ") and not (rule == "stops before the space" and T[i + 1] == " "): opts.append((0, 1, 1))
            else:
                m = n + 1
                if rule in ("main", "no start on a space"): stop = T[i] == " " or nxt_cr
                elif rule == "stops before the space": stop = T[i + 1] == " " or nxt_cr
                else: stop = m >= int(rule) or nxt_cr
                opts = [(1, 0, 0)] if stop else [(0, m, 0)]
            for bl, m, r1 in opts:
                a = acc + bl; c = co + (last and a != fb[k]); st = (m, 0 if last else a); v = (c, ru + r1, (hi, bl))
                if st not in new or v[:2] < new[st][:2]: new[st] = v
        best = new
    c, ru, hi = min(best.values(), key=lambda v: v[:2]); s = []
    while hi: s.append(hi[1]); hi = hi[0]
    return c, ru, s[::-1]
def choices(T, s):
    """the pieces of a cut, and for each piece start that had a choice: 1 run, 0 single"""
    cut = [0] + [i + 1 for i, v in enumerate(s) if v] + [len(T)]; pc = [T[a:e] for a, e in zip(cut, cut[1:])]; free = [(a, len(p) > 1) for a, p in zip(cut, pc) if p != "\r\n" and T[a + 1:a + 2] not in ("", "\r")]
    return pc, np.array([a for a, _ in free]), np.array([int(x) for _, x in free])
def bad(cs, s): return [k for k in range(len(cs.b)) if sum(s[cs.idx[k]:cs.idx[k + 1]]) != min(cs.b[k], cs.r[k])]
def gapshuffle(cs, g):
    b = cs.b.copy(); by = collections.defaultdict(list)
    for u, w in enumerate(cs.gaps): by[tuple(cs.r[w]), cs.ended(cs.b, u)].append(u)
    for us in by.values():
        for u, v in zip(us, g.permutation(us)): b[cs.gaps[u]] = cs.b[cs.gaps[v]]
    return b
if __name__ == "__main__":
    g = np.random.default_rng(5); cs = real; N = 1000; T = TEXT
    print("rule | steps against it, of", len(cs.b), "| runs used | shuffles A: mean, least | shuffles B: mean, least, p | gaps alone shuffled: mean, least, p")
    for rule in ("main", "no start on a space", "stops before the space", "2", "3", "4"):
        x = parse(cs, cs.b, rule); n = N if rule == "main" else 200; a = [parse(cs, cs.A(g), rule)[0] for _ in range(200)]; b = [parse(cs, cs.B(g), rule)[0] for _ in range(n)]; q = [parse(cs, gapshuffle(cs, g), rule)[0] for _ in range(n)]
        neg = lambda v: [-t for t in v]; print(rule, "|", x[0], "|", x[1], "| %.0f, %d | %.1f, %d, p %.4f | %.1f, %d, p %.4f" % (np.mean(a), min(a), np.mean(b), min(b), p_of(-x[0], neg(b)), np.mean(q), min(q), p_of(-x[0], neg(q))))
    c, ru, s = parse(cs, cs.b); pc, at, ch = choices(T, s); print("\nsteps against the piece rule:", [(k + 1, vis(T[max(0, cs.idx[k] - 9):cs.idx[k] + 1]) + "/" + vis(T[cs.idx[k] + 1:cs.idx[k + 1] + 4]), int(cs.r[k]), int(cs.b[k])) for k in bad(cs, s)])
    print("steps with blocks to spare:", [(k + 1, int(cs.b[k] - cs.r[k])) for k in range(len(cs.b)) if cs.b[k] > cs.r[k]])
    print("pieces:", len(pc), "| with a free choice:", len(ch), "| runs:", ch.sum(), "share %.3f" % ch.mean()); print("\nthe cut (| one block):"); print("|".join(vis(p) for p in pc).replace("¶", "¶\n").replace("\n|", "|\n"))
    def kind(a): return "space" if T[a] == " " else "first letter" if a == 0 or T[a - 1] in " \n" else "last letter" if T[a + 1] == " " else "inside"
    K = np.array([kind(a) for a in at]); print("\nchance of a run by the place where the piece begins:"); obs = 0
    for k in ("first letter", "inside", "last letter", "space"): m = K == k; obs += (ch[m].sum() - m.sum() * ch.mean()) ** 2 / (m.sum() * ch.mean() * (1 - ch.mean())); print("  %-12s %3d of %3d = %.3f" % (k, ch[m].sum(), m.sum(), ch[m].mean()))
    def x2(v): return sum((v[K == k].sum() - (K == k).sum() * ch.mean()) ** 2 / ((K == k).sum() * ch.mean() * (1 - ch.mean())) for k in set(K))
    tests = {"chance differs between the four kinds of place": (x2(ch), [x2(g.permutation(ch)) for _ in range(20000)])}
    def simulate():                                                                          # each piece start draws by itself with the chance of its kind; the text is walked anew
        pr = {k: ch[K == k].mean() for k in set(K)}; i = 0; o = []; aa = []
        while i < len(T):
            if T[i] == "\r": i += 2; continue
            if T[i + 1:i + 2] in ("", "\r"): i += 1; continue
            r = g.random() < pr[kind(i)]; o.append(int(r)); aa.append(i); j = i + 1
            if r:
                while j < len(T) and T[j] != "\r" and T[j - 1] != " " or j == i + 1 and T[j] != "\r": j += 1
            i = j
        return np.array(o), np.array(aa)
    def fe(v, a):
        w = v - v.mean(); ac = [(w[k:] * w[:-k]).sum() / (w * w).sum() for k in range(1, 21)]; L = np.array([T[:q].count("\n") for q in a]); d = np.diff(np.where(v)[0])
        return {"likeness of neighbours, distance 1": abs(ac[0]), "largest likeness, distances 1 to 20": max(map(abs, ac)), "unevenness between lines": sum((v[L == k].sum() - v.mean() * (L == k).sum()) ** 2 / (L == k).sum() for k in set(L)), "trend along the poem": abs(np.corrcoef(np.arange(len(v)), v)[0, 1]), "spread of the distances between runs / their mean": d.std() / d.mean(), "evenness of the distances (sign turned)": -d.std() / d.mean()}
    sims = [simulate() for _ in range(5000)]; x = fe(ch, at); nul = [fe(*q) for q in sims]; print("own draws of the chance rule: free choices %.0f, runs %.0f on average" % (np.mean([len(a) for a, _ in sims]), np.mean([a.sum() for a, _ in sims])))
    for k in x: tests[k] = (x[k], [m[k] for m in nul])
    print("\nIS THE CHOICE RANDOM? test: value | mean of its own chance rule | p"); ps = {}
    for k, (v, n) in tests.items(): ps[k] = p_of(v, n); print("  %s: %.3f | %.3f | %.4f" % (k, v, np.mean(n), ps[k]))
    print("list of", len(ps), "corrected mark p <", round(.05 / len(ps), 4), "| pass:", [k for k in ps if ps[k] * len(ps) < .05]); q = ch.mean(); print("room: %d choices at %.3f = %.0f bits" % (len(ch), q, -len(ch) * (q * np.log2(q) + (1 - q) * np.log2(1 - q))))
    print("choices as a string:", "".join(map(str, ch))); print("singles between runs:", (np.diff(np.concatenate([[-1], np.where(ch)[0]])) - 1).tolist())
