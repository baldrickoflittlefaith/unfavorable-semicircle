"""meanwave.py OUT : bytes 20 to 23 of the time from the MEAN wave of all records, and (second way) record by record with the filter of calib3.py. Blind control: the 16-byte number of AppReadiness read in the same way. Prints upper time bytes, errors, spreads."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np; import calib3 as c3; from calib3 import X, P, BAS; from date import FIX, KNOWN
OUT = sys.argv[1]; q = np.load(OUT+"/waves.npz"); Z, V, M = q["Z"], q["V"], q["M"]; c = np.load(OUT+"/filter3.npz")["c"]; KM = np.tensordot(c[:-1], BAS, 1); S = c[-1]; at = lambda a: a-P[0]
# distinct records: copies agree in the low bytes of time and number; grouped by the plain values of bytes 8, 16 to 20 within 6 each
L = V[:, [at(a) for a in (8, 16, 17, 18, 19, 20)]]; grp = -np.ones(len(L), int); n = 0
for i in range(len(L)):
    if grp[i] < 0: s = (grp < 0) & (abs(L-L[i]) < 7).all(1); grp[s] = n; n += 1
if __name__ == "__main__":
    print("records %d, distinct %d; copies of one: median %d, most %d" % (len(Z), n, np.median(np.bincount(grp)), np.bincount(grp).max()))
model = V@KM.T+S; good = (Z > 1.5) & (Z < 250) & (model > 1.5) & (model < 250)
def held(free): return np.array([a in FIX and a not in free for a in P])
def mean_solve(w, free=()):
    """w: weight of each record. Returns the mean bytes over P."""
    w = w/w.sum(); use = (w@good) > .98; z = w@np.where(good, Z, model); v = w@V; h = held(free); x = v.copy()
    for a in free: x[at(a)] = 100.
    A = KM[use][:, ~h]; wt = np.where((P[~h] < -30) | (P[~h] > 340), .3, .01); r = z[use]-S-KM[use][:, h]@x[h]; g = np.where(np.isin(P[~h], free), 100., v[~h]); x[~h] = np.linalg.solve(A.T@A+np.diag(wt**2), A.T@r+wt**2*g); return x, use
def boot(f, N=200): rng = np.random.default_rng(1); return np.array([f(np.bincount(rng.integers(0, n, n), minlength=n)[grp].astype(float)) for _ in range(N)])
one = 1./np.bincount(grp)[grp]      # every distinct record counts once
if __name__ == "__main__":
    for nm, a in (("head +16", 16), ("list +130", 130)):
        x, use = mean_solve(one); B = boot(lambda w: mean_solve(w*one)[0][at(a+4):at(a+8)]); print("%-11s mean bytes 20 to 23: %s +- %s; usable places within 6 of it: %d of 60" % (nm, x[at(a+4):at(a+8)].round(2), B.std(0).round(2), use[(X > a-2) & (X < a+18)].sum()))
    e = []
    for a in (243, 251): x, _ = mean_solve(one, tuple(range(a, a+8))); e.append(x[at(a):at(a+8)]-KNOWN[a-183:a-175])
    print("blind control, mean wave: true", KNOWN[60:76].astype(int), "error", np.concatenate(e).round(2))
    # record by record
PP = P; hs = held(())
def solve(i, fix, free=()):
    h = held(free); x = V[i].copy(); hold = h.copy()
    for a, b in fix.items(): hold[at(a)] = True; x[at(a)] = b
    g = V[i].copy(); near = (P > -40) & (P < 345); hold |= ~near; use = (Z[i] > 2) & (Z[i] < 250.5)
    for _ in range(5):
        A = KM[use]; fr = ~hold; H = A.T@A+.03**2*np.eye(len(P)); b = A.T@(Z[i][use]-S)+.03**2*g; st = np.zeros(len(P), int)
        for _ in range(40):
            f = fr & (st == 0); x = np.where(fr & (st > 0), 255., np.where(fr & (st < 0), 0., x)); x[f] = np.linalg.solve(H[np.ix_(f, f)], b[f]-H[np.ix_(f, ~f)]@x[~f]); gr = H@x-b
            new = np.where(f, np.where(x < 0, -1, np.where(x > 255, 1, 0)), np.where((st < 0) & (gr < 0) | (st > 0) & (gr > 0), 0, st)); new[~fr] = 0
            if (new == st).all(): break
            st = new
        m = KM@x+S; u = ((Z[i] > 2) & (Z[i] < 250.5)) | ((Z[i] <= 2) & (m > 2.3)) | ((Z[i] >= 250.5) & (m < 249.5))
        if (u == use).all(): break
        use = u
    d = np.where(use, m-Z[i], 0); return x, np.minimum(d*d, 9).sum()
if __name__ == "__main__":
    D = (206, 207, 208, 209, 210, 211); PAIR = [(b, 209) for b in (159, 160, 161, 162, 163)]+[(b, 210) for b in (156, 157, 158, 159)]+[(b, 208) for b in (159, 160, 161, 162, 163, 164)]; T = {16: [], 130: []}; SS = {16: [], 130: []}; PS = {16: [], 130: []}; BL = []; GR = list(range(185, 335, 6))
    for i in range(len(Z)):
        x, _ = solve(i, {})
        for a in T: T[a].append(x[at(a+4):at(a+8)]); SS[a].append([solve(i, {a+6: d, a+7: 1})[1] for d in D]); PS[a].append([solve(i, {a+5: b, a+6: d, a+7: 1})[1] for b, d in PAIR])
        if i % 4 == 0: BL.append(np.concatenate([solve(i, {}, tuple(range(a, a+8)))[0][at(a):at(a+8)]-[FIX[k] for k in range(a, a+8)] for a in GR]))
    BL = np.array(BL); np.savez(OUT+"/perrec.npz", T16=np.array(T[16]), T130=np.array(T[130]), S16=np.array(SS[16]), S130=np.array(SS[130]), P16=np.array(PS[16]), P130=np.array(PS[130]), BL=BL, grp=grp)
    gm = lambda A: np.array([np.median(A[grp == j], 0) for j in range(n)])
    be = np.median(BL, 0).reshape(len(GR), 8); tr = np.array([[FIX[k] for k in range(a, a+8)] for a in GR]); print("(vi) groups of eight known bytes read as unknown: %d groups, every 4th record. Median error of a byte: rms %.2f, 90%% under %.2f, largest %.2f; bytes of 150 and more (%d): mean %+.2f, rms %.2f, lowest %.2f, highest %+.2f; 7th byte of the group (where byte 22 stands): rms %.2f; 6th: %.2f" % (len(GR), np.sqrt((be**2).mean()), np.percentile(abs(be), 90), abs(be).max(), (tr >= 150).sum(), be[tr >= 150].mean(), np.sqrt((be[tr >= 150]**2).mean()), be[tr >= 150].min(), be[tr >= 150].max(), np.sqrt((be[:, 6]**2).mean()), np.sqrt((be[:, 5]**2).mean())))
    rng = np.random.default_rng(2); J = [rng.integers(0, n, n) for _ in range(1000)]; both = 0
    for a, nm in ((16, "head +16"), (130, "list +130")):
        t = gm(np.array(T[a])); b = np.array([np.median(t[j], 0) for j in J]); s = gm(np.array(SS[a])); tot = s.sum(0); print("%-11s bytes 20 to 23, median %s +- %s; misfit over the least with byte 22 = %s: %s" % (nm, np.median(t, 0).round(2), b.std(0).round(2), D, (tot-tot.min()).round(0))); both = both+gm(np.array(PS[a]))
        q = np.polyfit(D[1:5], tot[1:5], 2); print("            lowest point of that curve: %.2f" % (-q[1]/2/q[0]))
        s = gm(np.array(PS[a])).sum(0); print("            pairs:", " ".join("(%d,%d):%.0f" % (*p, c) for p, c in zip(PAIR, s-s.min())))
    tot = both.sum(0); k = tot.argmin(); print("both places together, best pair", PAIR[k])
    for y in (208, 209, 210):
        j = [i for i, p in enumerate(PAIR) if p[1] == y]; m = j[int(tot[j].argmin())]
        if y != PAIR[k][1]: d = both[:, m]-both[:, k]; w = np.array([d[q].sum() for q in J]); print("   best pair with %d: %s, worse by %.0f +- %.0f = %.1f spreads; records that prefer the best one: %.2f" % (y, PAIR[m], d.sum(), w.std(), d.sum()/w.std(), (d > 0).mean()))
