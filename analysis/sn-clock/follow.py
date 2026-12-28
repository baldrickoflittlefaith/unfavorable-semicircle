"""follow.py SURVEY... : do the clocks follow the speed? Each sound that passes M1 is read at its clock, one value a step. Rows of values are laid over each other step for step (no free speed). Two sounds with the same values at different clocks are one sample replayed, and its clock has followed. Control: one of the two read backwards.
Then every group: its clocks, and records of 8 in its longest reading. Writes groups.tsv (scores only) and values to WORK."""
import sys, pickle
from records import *
S = []
for f in sys.argv[1:]:
    for l in list(open(f))[1:]:
        q = l.rstrip("\n").split("\t")
        if q[11] == "1": S.append((q[0], q[1], float(q[2]), float(q[3]), float(q[5])))
V = []
for k, c, a, d, r in S:
    B = 2300 if k[:2] == "BR" else 15000; x = np.array(load(k)[int((a+.004)*SR):int((a+d-.004)*SR), "LR".index(c)], float); r, v = values(x, r, B); V.append((k, c, a, d, r, v-v.mean()))
print(len(V), "sounds read", flush=True); pickle.dump(V, open(f"{W}/values.pkl", "wb"))
L = 200; n = len(V); lens = [len(v[5]) for v in V]; start = np.cumsum([0]+[l+L for l in lens]); Y = np.concatenate([np.r_[v[5]/(v[5].std()+1e-9), np.zeros(L)] for v in V]); M = next_fast_len(len(Y)+L)
YF = rfft(Y, M); c = np.cumsum(np.r_[0, Y]); q = np.cumsum(np.r_[0, Y*Y]); E = np.sqrt(np.maximum(q[L:]-q[:-L]-(c[L:]-c[:-L])**2/L, .1*L)); bad = np.zeros(len(E), bool)
for i in range(n): bad[max(0, start[i]+lens[i]-L+1):start[i+1]] = True             # an overlap must lie inside one sound
def best(t):
    "likeness of 200 values to every sound: highest in each"
    t = t-t.mean(); s = irfft(YF*np.conj(rfft(t, M)), M)[:len(E)]/E/(np.linalg.norm(t)+1e-9); s[bad] = 0; return np.maximum.reduceat(s, start[:-1])
G = list(range(n)); like = np.zeros((n, n)); rev = np.zeros((n, n))
def root(i):
    while G[i] != i: i = G[i]
    return i
for i in range(n):
    v = V[i][5]
    if lens[i] < L: continue
    for o in sorted({0, (lens[i]-L)//2, lens[i]-L}): like[i] = np.maximum(like[i], best(v[o:o+L])); rev[i] = np.maximum(rev[i], best(v[o:o+L][::-1]))
like = np.maximum(like, like.T); rev = np.maximum(rev, rev.T); pairs = []; back = rev[np.triu_indices(n, 1)]
for i in range(n):
    for j in range(i):
        if like[i, j] >= .7: pairs.append((i, j, like[i, j])); G[root(i)] = root(j)
back = np.array(back); print("pairs", len(back), "| forwards over 0.7:", len(pairs), "| backwards over 0.7:", int((back >= .7).sum()), "highest %.2f" % back.max())
dif = [(i, j, m) for i, j, m in pairs if abs(V[i][4]/V[j][4]-1) > .01]; R_ = np.array([v[4] for v in V]); D = np.abs(np.log(R_[:, None]/R_[None])) > .01; print("pairs whose clocks differ by more than 1%:", int((np.triu(like, 1)[D] >= .7).sum() + 0), "| backwards:", int((np.triu(rev, 1)[D] >= .7).sum()), "| over 0.8:", int((np.triu(like, 1)[D] >= .8).sum()), int((np.triu(rev, 1)[D] >= .8).sum()), "| over 0.9:", int((np.triu(like, 1)[D] >= .9).sum()), int((np.triu(rev, 1)[D] >= .9).sum()))
pickle.dump((like, rev), open(f"{W}/pairs.pkl", "wb")); g = {}
for i in range(n): g.setdefault(root(i), []).append(i)
o = open(f"{W}/groups.tsv", "w"); o.write("group\tsounds\ttracks\tclocks\tsemitones\tlongest_values\teighths\tother_periods\n")
for h, (k, m) in enumerate(sorted(g.items(), key=lambda t: -len(t[1]))):
    j = max(m, key=lambda i: lens[i]); e, u = eighths(V[j][5]); cl = sorted({round(12*np.log2(SR/V[i][4]), 2) for i in m}); o.write(f"{h}\t{len(m)}\t{','.join(sorted({V[i][0] for i in m}))}\t{','.join('%.0f' % (SR*2**(-c/12)) for c in cl)}\t{','.join(map(str, cl))}\t{lens[j]}\t{e[2]:.1f}\t{u:.1f}\n")
