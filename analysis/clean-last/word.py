"""word.py : 1a, 1d, 1e, 1f. The five letters of the opening word, solved together from 38 repeats, in six encodings"""
from volume import *
v = text(); FL = 1.2
def solve_free(x, t0, g, h, Q, v, free, a, b):
    """v: all values with context (index = value + T0 + LAG). free: list of index lists, one unknown each. Heights of values a..b-1. -> unknowns, misfit"""
    v = v.copy(); B = []
    for idx in free:
        u = np.zeros(len(v)); u[idx] = 1; v[idx] = 0; Qn = Q.copy(); Qn[:, -1] = 0; B.append(g * model(u, Qn)[T0 + a:T0 + b].ravel())
    B = np.array(B).T; c = g * model(v, Q)[T0 + a:T0 + b].ravel() + h; y = wave(x, t0, a, b).ravel(); use = y > FL
    for _ in range(10):
        w = np.linalg.lstsq(B[use], (y - c)[use], rcond=None)[0]; m = B @ w + c; new = (y > FL) | (m > FL + .3)
        if (new == use).all(): break
        use = new
    e = np.where(y > FL, m - y, np.maximum(m - FL, 0)); return w, float(np.sqrt((e ** 2).mean()))
I = lambda k: k + T0 + LAG                                                                  # value number -> index in v
WORD = [[I(-T0 + 5 * r + j) for r in range(NR)] for j in range(5)]
def calib(x, c, Q, sel=None): return lay(x, model(v, Q)[T0 + 3:T0 + NL - 3], PLACE[c[1]], 3, sel)
if __name__ == "__main__":
    RES = {}; OUT = {}; TRUE = np.array([71, 82, 69, 69, 84.])
    for nm, Q in (("cut at 0.88", ideal(.88)), ("round 7", P7)):
        print("PULSE", nm)
        for c in COPIES:
            x = sound(*c); mis, t0, g, h, e = calib(x, c, Q); gm, hm, _, em = main_volume(*c)
            if nm == "round 7": RES[c] = e.ravel(); RES[c, "main"] = em.ravel()
            for cal in "AB":
                EE = []
                for b in range(0, NL, 5):                                                    # 1d: blocks of 5 values unknown
                    k = np.arange(b, min(b + 5, NL)); sel = np.ones(NL - 6, bool); sel[max(b - 5, 0):b + 4] = False; q = calib(x, c, Q, sel); g_, h_ = (q[2], q[3]) if cal == "A" else (gm, hm)
                    w, _ = solve_free(x, q[1], g_, h_, Q, v, [[I(i)] for i in k], max(b - 6, 0), min(b + 11, NL)); EE += [(i, w[j] - LIST[i]) for j, i in enumerate(k)]
                ch = np.array([d for i, d in EE if i % 3 == 0]); G, Hh = (g, h) if cal == "A" else (gm, hm); OUT[nm, c, cal] = ch
                w, m = solve_free(x, t0, G, Hh, Q, v, WORD, -T0 + 1, -2)
                one = np.array([solve_free(x, t0, G, Hh, Q, np.where(np.isin(np.arange(len(v)), sum(WORD, [])), 0, v) + np.isin(np.arange(len(v)), sum(WORD, [])) * np.array([w[(i - LAG) % 5] for i in range(len(v))]), [[WORD[j][r]] for j in range(5)], -T0 + 5 * r - 3, -T0 + 5 * r + 8)[0] for r in range(1, NR - 1)])
                print("CLEAN %d %-4s %s volume %.4f constant %+.2f | known 0 to Z: E %.2f mean %+.2f, rounded right %.2f | word %s misfit %.2f | single rounds, scatter %s" % (*c, cal, G, Hh, np.sqrt((ch ** 2).mean()), ch.mean(), (abs(ch) < .5).mean(), " ".join("%.2f" % t for t in w), m, " ".join("%.2f" % t for t in one.std(0))), flush=True)
                if c[0] == 0:
                    if cal == "A":
                        J = []
                        for s in range(6): sel = np.ones(NL - 6, bool); sel[s * 21:(s + 1) * 21] = False; q = calib(x, c, Q, sel); J.append(solve_free(x, q[1], q[2], q[3], Q, v, WORD, -T0 + 1, -2)[0])
                        print("     a sixth of the list left out of the calibration: largest change of the five values", " ".join("%.2f" % t for t in np.abs(np.array(J) - w).max(0)))
                    r = []
                    for L in range(65, 91): u = v.copy(); u[WORD[4]] = L; r.append((solve_free(x, t0, G, Hh, Q, u, WORD[:4], -T0 + 1, -2)[1], chr(L)))
                    print("     fifth letter held, other four free, misfit:", " ".join("%s %.2f" % (l, e) for e, l in sorted(r)[:5]))
                    for d in (-3, 3, -40, 40):
                        if cal == "B" and abs(d) == 3: print("     start %+d samples: %s" % (d, " ".join("%.2f" % t for t in solve_free(x, t0 + d, G, Hh, Q, v, WORD, -T0 + 1, -2)[0])))
    print("COPIES: correlation of what is left over, list 0 to Z / main text")
    m = model(v, P7)[T0 + 3:T0 + NL - 3]; vm = (0, "mp4"); RES[vm] = lay(sound(*vm), m, PLACE["mp4"], 3)[4].ravel(); RES[vm, "main"] = main_volume(*vm)[3].ravel()
    K = COPIES + [vm]
    for i, a in enumerate(K): print("  CLEAN %d %-4s" % a, " ".join("%.2f/%.2f" % (np.corrcoef(RES[a], RES[b])[0, 1], np.corrcoef(RES[a, "main"], RES[b, "main"])[0, 1]) for b in K[:i + 1]))
    for cal in "AB":
        for nm in ("cut at 0.88", "round 7"): d = (OUT[nm, (0, "webm"), cal] + OUT[nm, (0, "rar"), cal]) / 2; print("mean of the WebM and archive MP4 readings of 0 to Z,", cal, nm, ": E %.2f, correlation of their errors %.2f" % (np.sqrt((d ** 2).mean()), np.corrcoef(OUT[nm, (0, "webm"), cal], OUT[nm, (0, "rar"), cal])[0, 1]))
