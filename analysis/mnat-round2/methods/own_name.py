"""own_name.py CLIP NOISE.pkl EN.tsv n slot:offset [slot:offset ...] [--skip] : reads a Blueprint's own name of n letters, heard in several slots of its name table (slot = byte of the
length field, offset = letters before the name in that slot, 0 for X and X_C, 9 for Default__X_C, 17 for ExecuteUbergraph_X). Marks: CHECKS.txt, test 1, second form.
Idea (one unknown word stands in several slots): mnat, github.com/MaheshNat/unfavorable-semicircle, MIT licence. Code: this project's. EN.tsv = English words and their frequency (wordfreq)."""
import sys, re, pickle, collections, itertools, numpy as np
sys.path.insert(0, "analysis/season15/ue4"); import clips as C
C.P = sys.argv[2]; k = sys.argv[1]; enc, ch = C.CL[k]; S = C.load()[k][:16000] * 128.; s16 = enc == "s16"; TAB = C.TAB["s8" if s16 else enc] * 128.
F = f"analysis/season15/ue4/names_{k}.txt"; n = int(sys.argv[4]); copies = [tuple(map(int, a.split(":"))) for a in sys.argv[5:] if ":" in a]
T, voc = pickle.load(open("analysis/season15/ue4/vocab.pkl", "rb"))
fr = collections.Counter(x for t in T.values() if 380 <= t[0] <= 490 and 60 < t[1] for x in set(t[4])); NF = sum(1 for t in T.values() if 380 <= t[0] <= 490 and 60 < t[1])
slots = []
for l in open(F):
    m = re.match(r"\s*(\d+)\s+(\d+) (.*)", l)
    if m: w = m[3]; slots.append((int(m[1]), int(m[2]), None if w.startswith("?") else re.sub(r"\s+[\d.]+\s*$", "", w).rstrip()))
end = slots[-1][0] + slots[-1][1] + 5; NB = end + 40; by = np.full(NB, np.nan); by2 = np.full(NB, 101.)       # bytes known for sure / best guess
sure = [w is not None and len(w) == L and fr[w] >= .1 * NF for p, L, w in slots]
for (p, L, w), s in zip(slots, sure):
    for a in (by, by2): a[p] = L + 1; a[p + 1:p + 4] = 0; a[p + 4 + L] = 0
    if w and len(w) == L: by2[p + 4:p + 4 + L] = list(w.encode()); by[p + 4:p + 4 + L] = list(w.encode()) if s else np.nan
def src(b):                                                                                # values at the player's input; 16 bit: the high byte of each pair
    u = np.full(len(b), np.nan); g = ~np.isnan(b); u[g] = TAB[b[g].astype(int)]; return u[1::2] if s16 else u
def place(q): return (q - 1) // 2 if s16 else q                                            # input value that a byte decides
val, val2 = src(by), src(by2); E = end // 2 if s16 else end
R = 8; J = np.arange(-R, R + 1)
def fit(c, hide):
    """blur and noise near input value c, learnt where all bytes are known"""
    v = val.copy(); v[hide[0]:hide[1]] = np.nan; a = 500
    while 1:
        t = np.arange(max(c - a, R * ch), min(c + a, E - R * ch)); X = v[t[:, None] - J * ch]; ok = ~np.isnan(X).any(1); t, X = t[ok], X[ok]
        if len(t) > 150 or a > 8000: break
        a = int(a * 1.5)
    g = np.exp(-.5 * ((t - c) / a) ** 2); A = np.c_[X, np.full(len(X), 64.)]; G = (A * g[:, None]).T @ A; G += np.eye(len(G)) * G.trace() * 1e-5; w = np.linalg.solve(G, (A * g[:, None]).T @ S[t]); r = S[t] - A @ w
    rr = np.full(len(S), np.nan); rr[t] = r; ac = np.nan_to_num([np.nanmean(rr[:-q * ch or None] * rr[q * ch:]) for q in range(5)]); return w[:-1], w[-1] * 64, ac
def quad(q0, m):
    """letters q0..q0+m unknown: score(v) = b v - v A v / 2 in the letters' values"""
    q = np.arange(q0, q0 + m); has = (q % 2 == 1) if s16 else np.ones(m, bool); u = place(q); lo, hi = u[has].min(), u[has].max() + 1; h, c, ac = fit((lo + hi) // 2, (lo, hi)); t = np.arange(max(0, lo - R * ch), min(E, hi + R * ch))
    H = np.zeros((len(t), m)); base = np.full(len(t), c); idx = {int(x): i for i, x in enumerate(u) if has[i]}
    for j, hh in zip(J * ch, h):
        for r, x in enumerate(t - j):
            if int(x) in idx: H[r, idx[int(x)]] += hh
            else: base[r] += hh * val2[min(max(x, 0), len(val2) - 1)]
    good = ~np.isnan(base); H, y, t = H[good], (S[t] - base)[good], t[good]; d = abs(t[:, None] - t[None])
    Rm = np.where((d % ch == 0) & (d // ch < 5), np.take(ac * (1 - np.arange(5) / 5.), np.minimum(d // ch, 4)), 0) + np.eye(len(t)) * ac[0] * .15; Ri = np.linalg.inv(Rm); return H.T @ Ri @ H, H.T @ Ri @ y
LET = np.array([ord(c) for c in "_ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 -"]); LI = {chr(c): i for i, c in enumerate(LET)}; V = TAB[LET]
PIECE = re.compile(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+|[_ -]"); ENGINE = re.compile(r"(CallFunc|K2Node|Temp|BndEvt|InpA|Default__|ExecuteUber|SKEL|/|::)")
own = [x for x in voc if 3 <= len(x) <= 40 and all(c in LI for c in x) and not ENGINE.search(x) and fr[x] < .05 * NF]; cnt = collections.Counter()
for x in own:
    for q in PIECE.findall(x): cnt[q] += 1
base_words = {}
for l in open(sys.argv[3]):
    w, z = l.split("\t"); z = 10 ** (float(z) - 9)
    if len(w) > 1: base_words[w.capitalize()] = z; base_words[w] = .3 * z; base_words[w.upper()] = .03 * z
sw = sum(base_words.values())
def model(minus=()):
    c = cnt.copy()
    for q in minus: c[q] -= 1
    s = sum(c.values()); W = {q: .85 * v / s for q, v in c.items() if v > 0}
    for q, z in base_words.items(): W[q] = W.get(q, 0) + .10 * z / sw
    for i in range(100): W[str(i)] = W.get(str(i), 0) + .0003
    for q in LET: W[chr(q)] = W.get(chr(q), 0) + .02 / len(LET)
    nx = collections.defaultdict(dict); bestp = {}; endp = {}
    for q, p in W.items():
        p = np.log(p); endp[q] = p
        for i in range(1, len(q) + 1):
            f = q[:i]
            if bestp.get(f, -99) < p: bestp[f] = p
            nx[q[:i - 1]][q[i - 1]] = f
    ch_ = {f: (np.array([LI[x] for x in d]), np.array([bestp[g] for g in d.values()]), list(d.values())) for f, d in nx.items()}; return ch_, bestp, endp
def read(A, b, m, M, B=1500):
    """first letter to last. state: text, open piece"""
    ch_, bestp, endp = M; A = A[::-1, ::-1] + np.eye(m) * 1e-5; U = np.linalg.cholesky(A).T; z = np.linalg.solve(U.T, b[::-1]); beam = [(0., "", "", ())]; root = ch_[""]
    for i in range(m - 1, -1, -1):
        new = {}
        for sc, s, f, vs in beam:
            r = z[i] - (U[i, i + 1:] @ np.array(vs) if vs else 0); d = -.5 * (r - U[i, i] * V) ** 2; opts = []
            if f in ch_: opts.append((ch_[f], sc - (bestp[f] if f else 0)))
            if f and f in endp: opts.append((root, sc - bestp[f] + endp[f]))
            for (ix, bp, nm), s0 in opts:
                g = s0 + bp + d[ix]
                for j in np.argsort(-g)[:25]:
                    key = (s + chr(LET[ix[j]]), nm[j])
                    if key not in new or new[key][0] < g[j]: new[key] = (g[j], (V[ix[j]],) + vs)
        beam = sorted(((g, a, f, vs) for (a, f), (g, vs) in new.items()), key=lambda t: -t[0])[:B]
    fin = {}
    for sc, s, f, vs in beam:
        if f in endp: sc = sc - bestp[f] + endp[f]; fin[s] = np.logaddexp(fin.get(s, -np.inf), sc)
    st = sorted(fin, key=lambda s: -fin[s]); l = np.array([fin[s] for s in st]); P = np.exp(l - np.logaddexp.reduce(l)); best = "".join(max(set(x), key=lambda c: sum(p for p, w in zip(P, x) if w == c)) for x in zip(*[s.lower() for s in st])); per = [sum(p for p, w in zip(P, st) if w[i].lower() == best[i]) for i in range(m)]; return list(zip(st[:6], P[:6])), best, per
def spots(m, par):
    """places where m letters in a row and their surroundings are known, for the controls"""
    o = []
    for q0 in range(12, end - m - 40):
        q = np.arange(q0, q0 + m)
        if (not s16 or q0 % 2 == par) and not np.isnan(by[q0 - 2:q0 + m + 2]).any() and (by[q] > 31).mean() > .7: o.append(q0)
    return o
def main():
    qs = [p + 4 + o for p, o in copies]; Q = [quad(q, n) for q in qs]; A, b = sum(x[0] for x in Q), sum(x[1] for x in Q); G = model(); np.set_printoptions(linewidth=200, precision=2, suppress=True)
    print(k, "copies at", copies, " error of one letter with all copies: %.1f; spread of letters %.1f" % (np.sqrt(np.median(1 / np.diag(A + 1e-6 * np.eye(n)))), np.std(V[27:53])))
    if not s16:                                                                            # mark 1d
        z = lambda q: (lambda x: (x - x.mean()) / x.std())(S[q:q + n]); al = [q for q in range(12, end - n) if (by2[q:q + n] > 31).all() and min(abs(q - x) for x in qs) > n]
        for i, j in itertools.combinations(range(len(qs)), 2): bg = np.array([z(qs[i]) @ z(q) / n for q in al]); r = z(qs[i]) @ z(qs[j]) / n; print("  waves of copies %d and %d: likeness %.2f, better than %.1f%% of %d other windows" % (i, j, r, 100 * (bg < r).mean(), len(al)))
    top, best, per = read(A, b, n, G); print("ALL COPIES", [(s, round(float(p), 3)) for s, p in top]); print("  letters", best, np.round(per, 2))
    for i in range(len(qs)): print("  without copy", i, [(s, round(float(p), 2)) for s, p in read(A - Q[i][0], b - Q[i][1], n, G)[0][:3]])
    if "--skip" in sys.argv: return
    rng = np.random.default_rng(5); pool = [x for x in own if len(x) == n]; pool = [pool[i] for i in rng.permutation(len(pool))[:80]]; sp = [spots(n, q % 2) for q in qs]; res = []; cache = {}
    med = [np.median(np.diag(x[0])[np.diag(x[0]) > 0]) for x in Q]
    for w in pool:
        AA, bb = 0, 0; tv = TAB[np.array(list(w.encode()))]
        for i in range(len(qs)):
            near = sorted(sp[i], key=lambda q: abs(q - qs[i]))[:max(12, len(sp[i]) // 4)]; q = near[rng.integers(len(near))]
            if q not in cache: cache[q] = quad(q, n)
            a_, b_ = cache[q]; AA = AA + a_; bb = bb + b_ + a_ @ (tv - TAB[by[q:q + n].astype(int)])
        tp, be, pr = read(AA, bb, n, model(PIECE.findall(w))); res.append((float(tp[0][1]), tp[0][0].lower() == w.lower(), w, tp[0][0], pr, [x == y for x, y in zip(be, w.lower())]))
    res.sort(key=lambda t: -t[0]); print("CONTROLS %d: whole name right %.0f%%, letters right %.1f%%" % (len(res), 100 * np.mean([r[1] for r in res]), 100 * np.mean([x for r in res for x in r[5]])))
    for lo in (.3, .5, .7, .9, .95, .99): g = [r[1] for r in res if r[0] >= lo]; print("  names with probability >= %.2f: %d, right %s" % (lo, len(g), sum(g)))
    pr = np.array([x for r in res for x in r[4]]); ok = np.array([x for r in res for x in r[5]])
    for lo in (.5, .7, .8, .9, .95, .99): print("  letters with probability >= %.2f: %d, right %.1f%%" % (lo, (pr >= lo).sum(), 100 * ok[pr >= lo].mean() if (pr >= lo).any() else 0))
    for r in res[:12]: print("   ", r[2], "->", r[3], "%.2f" % r[0])
if __name__ == "__main__": main()
