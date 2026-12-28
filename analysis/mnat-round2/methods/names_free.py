"""names_free.py CLIP NOISE.pkl : reads names that are in no word list from the name table of a season 15 Unreal noise. Marks: CHECKS.txt, test 1.
The idea of adding the copies X, X_C, Default__X_C of one unknown word is mnat's (github.com/MaheshNat/unfavorable-semicircle, MIT licence, src/verify/s15_73671.rs); the code is this project's.
run from the project folder: PY -B analysis/mnat-round2/methods/names_free.py d66ea459 analysis/season15/inputs/noise.pkl OUT.pkl"""
import sys, re, pickle, collections, numpy as np
sys.path.insert(0, "analysis/season15/ue4"); import clips as C
C.P = sys.argv[2]; k = sys.argv[1]; enc, ch = C.CL[k]; S = C.load()[k][:12000] * 128.; TAB = C.TAB[enc] * 128.
F = {"fa8ce465": "analysis/season15/files/names_fa8ce465.txt"}.get(k, f"analysis/season15/ue4/names_{k}.txt")
T, voc = pickle.load(open("analysis/season15/ue4/vocab.pkl", "rb"))
fr = collections.Counter(n for t in T.values() if 380 <= t[0] <= 490 and 60 < t[1] for n in set(t[4])); NF = sum(1 for t in T.values() if 380 <= t[0] <= 490 and 60 < t[1])
slots = []
for l in open(F):
    m = re.match(r"\s*(\d+)\s+(\d+) (.*)", l)
    if m and not l.startswith(k):
        w = m[3]; w = None if w.startswith("?") else re.sub(r"\s+[\d.]+\s*$", "", w).rstrip(); slots.append([int(m[1]), int(m[2]), w])
sure = [w is not None and len(w) == L and fr[w] >= .1 * NF for p, L, w in slots]
end = slots[-1][0] + slots[-1][1] + 5; val = np.full(len(S), np.nan)                      # value of every known byte
for (p, L, w), s in zip(slots, sure):
    val[p] = TAB[L + 1]; val[p + 1:p + 4] = TAB[0]; val[p + 4 + L] = TAB[0]
    if s: val[p + 4:p + 4 + L] = TAB[np.frombuffer(w.encode(), "u1")]
R = 8; J = np.arange(-R, R + 1); W = 700
def rows(a, b, hide=()):                                                                  # samples whose whole surroundings are known
    v = val.copy()
    for q, n in hide: v[q:q + n] = np.nan
    t = np.arange(max(a, R * ch), min(b, end - R * ch)); X = v[t[:, None] - J * ch]; ok = ~np.isnan(X).any(1); return t[ok], X[ok]
def fit(p, L):
    a = W
    while 1:
        t, X = rows(p - a, p + L + a, [(p + 4, L)])
        if len(t) > 150 or a > 6000: break
        a *= 1.5; a = int(a)
    g = np.exp(-.5 * ((t - p) / a) ** 2); A = np.c_[X, np.ones(len(X)) * 64]; G = (A * g[:, None]).T @ A; G += np.eye(len(G)) * G.trace() * 1e-5; w = np.linalg.solve(G, (A * g[:, None]).T @ S[t])
    r = S[t] - A @ w; rr = np.full(len(S), np.nan); rr[t] = r; ac = [np.nanmean(rr[:-q * ch or None] * rr[q * ch:]) if q else np.nanmean(rr * rr) for q in range(5)]; return w[:-1], w[-1] * 64, np.nan_to_num(ac)
def quad(p, L, i0, n):
    """copy of the unknown word: letters i0..i0+n of slot p are unknown, others of this slot known in val2. returns A, b with score = b v - v A v / 2"""
    h, c, ac = fit(p, L); a = p + 4 + i0; t = np.arange(max(0, a - R * ch), min(end, a + n + R * ch)); K = val2[t[:, None] - J * ch]; pos = t[:, None] - J * ch
    H = np.zeros((len(t), n)); base = np.full(len(t), c); un = (pos >= a) & (pos < a + n)
    for q in range(len(J)):
        u = un[:, q]; H[np.flatnonzero(u), pos[u, q] - a] += h[q]; kk = np.where(u, 0, K[:, q]); base += h[q] * kk
    good = ~np.isnan(base); H, y, t = H[good], (S[t] - base)[good], t[good]; d = abs(t[:, None] - t[None])
    Rm = np.where((d % ch == 0) & (d // ch < 5), np.take(ac * (1 - np.arange(5) / 5.), np.minimum(d // ch, 4)), 0) + np.eye(len(t)) * ac[0] * .15; Ri = np.linalg.inv(Rm)
    return H.T @ Ri @ H, H.T @ Ri @ y
CH = [ord(c) for c in "_ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 :-"]; IX = {c: i for i, c in enumerate(CH)}; N = 5
allnames = [n for n in voc if 3 <= len(n) <= 60 and all(ord(c) in IX for c in n)]
def lm(bad):
    """counts of reversed letter runs; bad = the word that must stay unknown"""
    g = {bad[i:i + 6].lower() for i in range(len(bad) - 5)} if bad else set(); cnt = [collections.defaultdict(lambda: np.zeros(len(CH))) for _ in range(N)]
    for n in allnames:
        if bad and (n == bad or any(x in n.lower() for x in g)): continue
        s = "$" * (N - 1) + n[::-1]
        for i in range(N - 1, len(s)):
            for o in range(N): cnt[o][s[i - o:i]][IX[ord(s[i])]] += 1
    return cnt
full = None
def logp(cnt, ctx, memo):
    if ctx in memo: return memo[ctx]
    p = np.ones(len(CH)) / len(CH)
    for o in range(N):
        c = cnt[o].get(ctx[len(ctx) - o:] if o else "")
        if c is not None: s = c.sum(); u = (c > 0).sum(); p = (c + u * p) / (s + u)
    memo[ctx] = np.log(p); return memo[ctx]
V = TAB[np.array(CH)]
def read(As, bs, n, cnt, memo, start="", B=600):
    A = sum(As); b = sum(bs); A = A + np.eye(n) * 1e-4; U = np.linalg.cholesky(A).T; z = np.linalg.solve(U.T, b)            # |U v - z|^2 ; U upper: last letter first
    beam = [(0., start, ())]
    for i in range(n - 1, -1, -1):
        new = []
        for sc, s, vs in beam:
            r = z[i] - (U[i, i + 1:] @ np.array(vs) if vs else 0); g = sc - .5 * (r - U[i, i] * V) ** 2 + logp(cnt, ("$" * (N - 1) + s)[-(N - 1):], memo)
            new += [(g[j], s + chr(CH[j]), vs, j) for j in np.argsort(-g)[:12]]
        new.sort(key=lambda t: -t[0]); beam = [(sc, s, (V[j],) + vs) for sc, s, vs, j in new[:B]]
    sc = np.array([x[0] for x in beam]); P = np.exp(sc - sc.max()); P /= P.sum(); st = [x[1][len(start):][::-1] for x in beam]; best = st[0]
    per = [sum(p for p, w in zip(P, st) if w[i].lower() == best[i].lower()) for i in range(n)]; return best, float(P[0]), per, st[:4]
val2 = val.copy()
def fill():                                                                                # neighbours that are not sure: use the guess, it matters only at the rim
    for p, L, w in slots:
        if w and len(w) == L and np.isnan(val2[p + 4]): val2[p + 4:p + 4 + L] = TAB[np.frombuffer(w.encode(), "u1")]
        elif np.isnan(val2[p + 4]): val2[p + 4:p + 4 + L] = TAB[101]
fill()
if __name__ == "__main__":
    full = lm(None); M = {}; out = {"control": [], "unknown": []}; rng = np.random.default_rng(1)
    con = [i for i in range(len(slots)) if sure[i] and slots[i][1] >= 5]; con = sorted(rng.permutation(con)[:45])
    for i in con:
        p, L, w = slots[i]; A, b = quad(p, L, 0, L); c2 = lm(w); best, P, per, st = read([A], [b], L, c2, {}); ok = [x.lower() == y.lower() for x, y in zip(best, w)]; out["control"].append((p, L, w, best, P, per, ok)); print("C %5d %2d %-40s %-40s %.2f %3d%%" % (p, L, w, best, P, 100 * np.mean(ok)), flush=True)
    e = [x for r in out["control"] for x in r[6]]; q = np.array([x for r in out["control"] for x in r[5]]); e = np.array(e); print("letters right %.1f%% of %d; words right %.0f%%" % (100 * e.mean(), len(e), 100 * np.mean([all(r[6]) for r in out["control"]])))
    for lo in (.5, .8, .9, .95, .99): print("  letters with probability >= %.2f: %d, right %.1f%%" % (lo, (q >= lo).sum(), 100 * e[q >= lo].mean() if (q >= lo).any() else 0))
    for i, (p, L, w) in enumerate(slots):
        if sure[i]: continue
        A, b = quad(p, L, 0, L); best, P, per, st = read([A], [b], L, full, M); a = [slots[j][2] if j >= 0 and j < len(slots) else None for j in (i - 1, i + 1)]
        out["unknown"].append((p, L, w, best, P, per, st)); print("U %5d %2d old guess %-34s read %-34s %.2f  letters>=.9: %s   between %s / %s" % (p, L, w, best, P, "".join(c if x >= .9 else "." for c, x in zip(best, per)), a[0], a[1]), flush=True)
    pickle.dump(out, open(sys.argv[3], "wb"))
