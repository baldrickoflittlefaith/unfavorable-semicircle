"""digits.py : part 2. The lines of digits beside "hours" in CLEAN 0's left channel, every value free in every repeat, line ends given; control on known digits in CLEAN 2"""
from base import *
from scipy.optimize import least_squares
sys.argv = sys.argv[:1]; os.environ.setdefault("ROUND7_TMP", H + "/tmp7"); FS = 44100; d2 = 220.5
PAT2 = "x" * 10 + "||" + "x||" * 11 + "x" + "xxx" + "||" * 4 + "xx"
PAT0 = "x||x||||x||||x||xxxxxx||x||xx||x||xx||x||x||||x||xx||x||x||x||x||x||xx||x||x||xx||||xxxxx||||xxxxx||xxxxx||xxxxx||xxxxxx||x||x||x||x||xxx||xx||"
def ends(p):
    E = {}; i = 0
    while i < len(p):
        if p[i] == "|": E[i] = 13; E[i + 1] = 10; i += 2
        else: i += 1
    return E
BY = np.loadtxt(os.path.join(H, "..", "clean-left", "bytes.txt")); BL = BY.copy()
for i, t in {93: 33, 96: 147, 99: 35, 102: 36, 105: 13, 106: 10, 107: 120, 108: 37, 109: 120, 112: 145, 760: 153, 763: 174, 766: 169}.items(): BL[i] = t
LE = {i for i in range(767) if BL[i] in (10, 13)}
def snd(n, k, a, b): return left(RAR + "/\u2650CLEAN %d.mp4" % n if k == "rar" else video(n, k), a, b, 0) + 128
def heights(x, s, n, d=d2):
    t = s + d * (np.arange(n)[:, None] + np.arange(PH)[None] / PH); i = np.floor(t).astype(int); w = t - i; return x[i] * (1 - w) + x[i + 1] * w
def volume(n, k):
    """volume and constant of the 100-a-second list, rounds 5 to 8, with the round 7 pulse"""
    x = snd(n, k, 740., 775.); m = np.maximum(np.c_[rows(np.r_[BL[-LAG:], BL, BL[:LAG]]), np.ones(767)] @ P7.T, 0);
    y = x[::21][: 767 * 21 * 2]; mm = np.repeat(m[:, 0], 21); c = [np.corrcoef(mm[::7], y[o:o + 767 * 21][::7])[0, 1] for o in range(0, 767 * 21, 5)]; s = int(np.argmax(c)) * 5 * 21
    M = m; r = lambda q: (np.maximum(q[0] * (np.c_[rows(np.r_[BL[-LAG:], BL, BL[:LAG]]), np.ones(767)] @ P7.T) + q[1], 0) - np.maximum(heights(x, s + q[2], 767, 441.), 0)).ravel()
    b = min((least_squares(r, (1, 0, z), x_scale=(.01, 1, 20)) for z in (-250, -100, 0, 100, 250)), key=lambda t: t.cost); return b.x[0], b.x[1], float(np.sqrt(np.mean(b.fun ** 2)))
def solve(Y, held, before, after, g, h, floor, ridge=1e-5):
    """Y: heights (n x PH). held: value number -> byte. before, after: LAG values each. -> all values, misfit, what is left over"""
    n = len(Y); v = np.r_[before, np.zeros(n), after]; free = np.array([i for i in range(n) if i not in held]);
    for i, t in held.items(): v[i + LAG] = t
    c = g * (np.c_[rows(v), np.ones(n)] @ P7.T) + h; j = np.arange(n)[:, None] - free[None] + LAG; ok = (j >= 0) & (j <= 2 * LAG); A = np.array([np.where(ok, P7[p][np.clip(j, 0, 2 * LAG)], 0) * g for p in range(PH)]).transpose(1, 0, 2).reshape(n * PH, -1)
    y = Y.ravel(); c = c.ravel(); use = y > floor
    for _ in range(12):
        w = np.linalg.solve(A[use].T @ A[use] + ridge * np.eye(len(free)), A[use].T @ (y - c)[use] + ridge * 50); m = A @ w + c; new = (y > floor) | (m > floor + .3)
        if (new == use).all(): break
        use = new
    q = v[LAG:-LAG].copy(); q[free] = w; e = np.where(y > floor, m - y, np.maximum(m - floor, 0)); return q, float(np.sqrt((e ** 2).mean())), e.reshape(n, PH)
def known_start(x, seq, guess, span, g, h):
    m = np.c_[rows(seq), np.ones(len(seq) - 2 * LAG)] @ P7.T
    s = max((np.corrcoef(m[:, 0], heights(x, s, len(m))[:, 0])[0, 1], s) for s in np.arange(guess - span, guess + span, 10.))[1]
    return least_squares(lambda q: (np.maximum(g * m + h, 0) - np.maximum(heights(x, s + q[0], len(m)), 0)).ravel(), (0,)).x[0] + s
A2 = 284.; OFF = dict(webm=0, rar=1500)
def control(k, floors=(1.2, 3, 5, 7)):
    g, h, m0 = volume(2, k); print("%s: volume %.4f, constant %+.2f (misfit %.2f) from the 100-a-second list of CLEAN 2" % (k, g, h, m0)); x = snd(2, k, A2, 324.)
    s1 = known_start(x, BL, (285.49426 + 1528 / 200 - A2) * FS + OFF[k], 500, g, h); plays = [s1 + d2 * o for o in (0, 2299, 4604)]; a, b = 95, 672
    def play(s, fl): q, m, e = solve(heights(x, s + a * d2, b - a), {i - a: BL[i] for i in LE if a <= i < b}, BL[a - LAG:a], BL[b:b + LAG], g, h, fl); return q - BL[a:b], m
    t = BL[a:b]; dg = (t >= 33) & (t <= 64); r = [(float(np.sqrt((play(plays[0], fl)[0][dg] ** 2).mean())), fl) for fl in floors]; fl = min(r)[1]; print("   floor chosen on play 1:", fl, r)
    D = np.array([play(s, fl)[0] for s in plays]); M = D.mean(0)
    rep = lambda nm, d: print("   %-46s %3d: E %.2f, mean %+.2f, worst %.2f, rounded right %.2f | within 0.35 of a whole number %d, of these right %.3f" % (nm, len(d), np.sqrt((d ** 2).mean()), d.mean(), abs(d).max(), (abs(d) < .5).mean(), (abs(d - np.round(d)) <= .35).sum(), (abs(d) < .5)[abs(d - np.round(d)) <= .35].mean()))
    rep("list, digits and marks, single plays", D[:, dg].ravel()); rep("list, digits and marks, mean of three", M[dg]); sm = (t >= 97) & (t <= 122); rep("list, small letters, mean of three", M[sm])
    H2 = ends(PAT2); dl = [i for i in range(12, 48, 3)]; tr = 48. + np.arange(12); S = []
    for o in (0, 2299, 4604):
        n = 25 * 59; s = s1 - 1528 * d2 + o * d2
        Yc = heights(x, s - LAG * d2, n + 2 * LAG)[:, 0]; best = []
        for ds in (np.arange(-30, 31, 5.) if o == 0 else (S0,)):
            held = {i + 59 * r: z for r in range(25) for i, z in H2.items()}; Y = heights(x, s + ds, n); q, m, e = solve(Y, held, Yc[:LAG], Yc[-LAG:], g, h, fl); best.append((m, ds, q))
        m, S0, q = min(best, key=lambda z: z[0]); q = q.reshape(25, 59)[1:-1][:, dl] - tr; S.append(q); print("   block of CLEAN 2, group from value %d: misfit %.2f, start %+.0f, scatter of single digits %.2f" % (o, m, S0, q.std(0).mean()))
    G = np.array([q[i:i + 5].mean(0) for q in S for i in range(0, 20, 5)]); rep("block, single rounds", np.concatenate(S).ravel()); rep("block, means of 5 rounds", G.ravel()); print("   block, each of the 12 lines, mean over 69 rounds minus the true number:", np.round(np.concatenate(S).mean(0), 2)); return fl
def lag(k):
    """samples by which the passage lies later than in the WebM copy, from the likeness of the two sounds"""
    a, b = snd(0, "webm", 356., 363.), snd(0, k, 356., 363.); return max((np.corrcoef(a[80000:200000], b[80000 + z:200000 + z])[0, 1], z) for z in range(-200, 2500))[1]
def passage(k, fl):
    g, h, m0 = volume(0, k); print("%s: volume %.4f, constant %+.2f (misfit %.2f) from the 100-a-second list of CLEAN 0" % (k, g, h, m0)); x = snd(0, k, 356., 363.); s = (357.88551 - 356. + .21 / 200) * FS + lag(k); y = heights(x, s, 960)[:, 0]; n = max(i for i in range(960) if abs(y[i] - 128) > 3) + 1
    pat = "".join("|" if t < 22 else "x" for t in y[:n]); assert all(pat[143 * r:143 * r + 143] == PAT0 for r in (1, 2, 3, 4)); held = ends(pat); sil = np.full(LAG, 128.); R = []
    for ds in np.arange(-40, 41, 5.): q, m, e = solve(heights(x, s + ds, n), held, sil, sil, g, h, fl); R.append((m, ds, q, e))
    R.sort(key=lambda z: z[0]); m, ds, q, e = R[0]; print("   passage: %d values, misfit %.2f, start %+.0f samples" % (n, m, ds), "| other starts:", " ".join("%+.0f %.2f" % (z[1], z[0]) for z in R[1:4]))
    same = next(i for i in range(143) if pat[715 + i] != PAT0[i] or i >= 105); print("   last part agrees with the pattern of a round for %d values" % same)
    Q = np.full((5, 143), np.nan); Q[:4] = q[143:715].reshape(4, 143); Q[4, :same] = q[715:715 + same]; return Q, e, q, pat
if __name__ == "__main__":
    fl = {}
    for k in ("webm", "rar"): fl[k] = control(k)
    if os.environ.get("CONTROL_ONLY"): sys.exit()
    Q = {}; EE = {}; ALLQ = {}
    for k in ("webm", "rar"): Q[k], EE[k], ALLQ[k], pat = passage(k, fl[k])
    n = min(len(EE["webm"]), len(EE["rar"])); print("COPIES: correlation of what is left over in the passage: %.2f" % np.corrcoef(EE["webm"].ravel(), EE["rar"].ravel())[0, 1])
    np.savez(os.path.join(H, "digits.npz"), webm=ALLQ["webm"], rar=ALLQ["rar"], pattern=pat)
    def table(k):
        q = Q[k]; return np.nanmean(q, 0), np.nanstd(q, 0, ddof=1) / np.sqrt(np.sum(~np.isnan(q), 0))
    (a, sa), (b, sb) = table("rar"), table("webm"); E0 = ends(PAT0); nr = 0; ns = 0; nd = 0; line = 0; txt = []; ln = ""
    print("place line | archive MP4: single repeats, mean, error from the repeats | WebM mean | sign | read? (R = archive MP4 within 0.35; S = WebM too)")
    for i in range(143):
        if i in E0:
            if E0[i] == 13: line += 1; ln += "\n"
            continue
        r = round(a[i]); R = abs(a[i] - r) <= .35; S_ = R and abs(b[i] - r) <= .35; dig = 48 <= r <= 57 and a[i] < 60; nd += dig; nr += R and dig; ns += S_ and dig
        ln += chr(r) if R else "[" + chr(r) + "]"; print("%3d %3d | %s | %6.2f %.2f | %6.2f | %s | %s" % (i, line + 1, " ".join("%6.2f" % t for t in Q["rar"][:, i]), a[i], sa[i], b[i], chr(r), "RS" if S_ else "R" if R else "-"))
    print("digits: %d, read %d, settled by the original mark %d. Mean distance from the whole number %.2f" % (nd, nr, ns, np.mean([abs(a[i] - round(a[i])) for i in range(143) if i not in E0])))
    print("one round, open signs in brackets:"); print(ln)
    five = [i for i in range(84, 143) if PAT0[i:i + 5] == "xxxxx" and PAT0[i - 1] == "|"]
    for k in ("rar", "webm"): w = np.array([[np.nanmean(Q[k][:4, i + j]) for j in range(5)] for i in five]); print("five words, %-4s mean %s, spread of the five %s" % (k, " ".join("%.2f" % t for t in w.mean(0)), " ".join("%.2f" % t for t in w.std(0, ddof=1))))
    def lines(q, a, b):
        o, cur = [], []
        for i in range(a, b):
            if pat[i] == "x": cur.append("%.1f" % q[i])
            elif cur: o.append(" ".join(cur)); cur = []
        return " | ".join(o + ([" ".join(cur)] if cur else []))
    print("FIRST PART, single readings, archive MP4:", lines(ALLQ["rar"], 0, 143)); print("LAST PART after the pattern ends, archive MP4:", lines(ALLQ["rar"], 800, len(pat)))
