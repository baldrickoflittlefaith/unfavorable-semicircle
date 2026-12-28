"""redo.py OLD OUT TAG DF [RUN ...] : the pieces laid back with the exact rule and the join rate 27.292253+DF ("old": the numbers of golden-source), then the values.
OLD: scratch of analysis/golden-source (low.npy, ph.npy), only read. -> OUT/TAG_RUN.npz (y, v, m, p, e, R). Prints scores only."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+"/../golden-source"); sys.dont_write_bytecode = True
OLD, OUT, TAG, DF = sys.argv[1:5]; RUNS = sys.argv[5:]; sys.argv = [sys.argv[0], OLD]
import numpy as np, undo2 as u, final as f
from events import events
p = 2**(20.10/12)
if DF != "old": u.FF = 5616*0+48000*p/5616+float(DF); u.PP = 515.97/p; u.ADV = 515.97/p**2      # joins a second; piece and advance at 4,410
print("%s: joins %.6f a second, piece %.5f, advance %.5f (at 4,410)" % (TAG, u.FF, u.PP, u.ADV), flush=True)
S = {}; A = np.r_[0, u.br]; B = np.r_[u.br, len(u.t)]
for a, b in zip(A, B):
    g = "%05d" % u.t[a]
    if b-a < 8 or (RUNS and g not in RUNS): continue
    y, e, o, c, d = u.undo2(a, b); S[g] = (y, e, o)
G = np.arange(171.40, 171.56, .001); P = np.zeros(len(G)); own = {}      # rate of the values: grid of narrow dips and peaks, whole runs
for g, (y, e, o) in S.items():
    k = events(y.astype("f8")); q = np.abs(np.exp(2j*np.pi*np.outer(G, k)).sum(1))**2/max(len(k), 1); own[g] = G[q.argmax()], q.max(), len(k); P += q
R = G[P.argmax()]; f.R = R; print("%s: rate of the values, all runs together %.3f; strength / events %.3f" % (TAG, R, P.max()/sum(v[2] for v in own.values())), flush=True)
for g, (y, e, o) in S.items():
    if len(y)/4410*R < 700: continue
    q, b = f.start(y.astype("f8")); v, m, m0 = f.read(y.astype("f8"), q); np.savez(OUT+"/%s_%s.npz" % (TAG, g), y=y.astype("f4"), v=v, m=m, p=q, e=e.astype("f4"), o=o, R=R)
    print("%s run %s: %6d values, own rate %.3f; overlaps %.3f %.3f %.3f; misfit %.3f" % (TAG, g, np.isfinite(v).sum(), own[g][0], *np.percentile(e, [50, 90, 99]), np.nanmedian(m)), flush=True)
