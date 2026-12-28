"""hull_place.py HULL_BYTES PATHLIST : test 4b of CHECKS.txt."""
import sys, collections, numpy as np, scipy.fft as sf
sys.path.insert(0, "analysis/pong-others"); import lib; from hull_in import rows_on, like
c = "150399"; S = lib.noise(c); h = np.clip(np.round(np.load(sys.argv[1])[:22079]), 0, 255).astype("u1"); n = sf.next_fast_len(len(S)+120, real=True); FS = sf.rfft(S, n); c1 = np.r_[0, np.cumsum(S)]; c2 = np.r_[0, np.cumsum(S*S)]
T = lib.slots(c); L = []
for i in range(len(T)-6):                                                                      # power: rows of the name table, rebuilt from its engine names
    if all(t[2] for t in T[i:i+7]):
        b = []; 
        for p, l, w in T[i:i+7]: b += [l+1, 0, 0, 0]+list(w.encode())+[0]
        y = lib.wave(np.array(b, "u1"), c)[4:124]; p = T[i][0]+4
        if len(y) == 120: L.append(np.corrcoef(y, S[p:p+120])[0, 1])
L = np.array(L); print("POWER: %d pieces of 120 values of the table: middle likeness %.3f, at 0.9 or more %.0f %%, at 0.8 or more %.0f %%" % (len(L), np.median(L), 100*(L >= .9).mean(), 100*(L >= .8).mean()))
y = lib.wave(h, c); A = [a for a in range(0, len(y)-119, 60) if y[a:a+120].std() > 8]; M = np.array([like(S, y[a:a+120], n, FS, c1, c2) for a in A], "f4")
lo, hi = -A[0], M.shape[1]-A[-1]; D = np.array([[M[i, d+a] for i, a in enumerate(A)] for d in range(0, hi)]); med = np.median(D, 1); o = np.argsort(-med); far = [q for q in o if abs(q-o[0]) > 200][0]
print("middle likeness of all %d rows, by distance: best %d with %.3f; next more than 200 away %d with %.3f; half of all distances between %.3f and %.3f" % (len(A), o[0], med[o[0]], far, med[far], *np.percentile(med, (25, 75))))
r = D[o[0]]; print("share of rows >= 0.9: %.0f %%, >= 0.8: %.0f %%, >= 0.6: %.0f %%" % tuple(100*(r >= t).mean() for t in (.9, .8, .6)))
print("along HULL, middle of 12 rows (720 bytes) each:", " ".join("%.2f" % np.median(r[i:i+12]) for i in range(0, len(r), 12)))
for i in range(0, len(A)-11, 12):                                                              # does a stretch fit elsewhere?
    s = np.median([M[i+k, A[i+k]:][:hi-1] for k in range(12)], 0); q = int(s.argmax())
    if abs(q-o[0]) > 2: print("  HULL bytes %d-%d: best at distance %+d (%.2f) from the common one (%.2f)" % (A[i], A[i+11]+120, q-o[0], s[q], np.median(r[i:i+12])))
np.save(sys.argv[3], r) if len(sys.argv) > 3 else None
V = [l.rstrip() for l in open(sys.argv[2])]; tut = [f for f in V if "/ay/" in f and ("Paddle_L" in f or "Pawn_R" in f or "EnemyP" in f or "BP_Ball." in f)]; rest = [f for f in V if "/ay/" not in f and "/pk/" not in f]
def best(f):
    b = np.fromfile(f, "u1"); q = [(0., 0, 0., 0., 0)]
    for a in range(0, max(1, len(b)-22079+1), 22079): q.append(rows_on(S, lib.wave(b[a:a+22079], c), mx=150))
    return max(q)
for f in tut: print("tutorial", f.split("/")[-1][9:], "best piece: %.1f %% at one distance" % (100*best(f)[0]), flush=True)
np.random.default_rng(1).shuffle(rest); n = 0; C = []
for f in rest:
    b = open(f, "rb").read(200)
    r = lib.names(open(f, "rb").read(400000))
    if r and r[0] == 434 and r[2] and "K2Node_CallFunction" in r[1]: C.append(100*best(f)[0]); n += 1
    if n == 60: break
C = np.array(C); print("%d other Blueprints of 4.7: best piece, highest %.1f %%, middle %.1f %%" % (len(C), C.max(), np.median(C)))
