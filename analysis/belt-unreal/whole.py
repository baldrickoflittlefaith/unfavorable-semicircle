"""whole.py EXPORTS.pkl belt-20-table.tsv : the whole sizes of ⊕BELT 20 against every held export table, also for part of a file or an earlier state of it: the best window of 10 rows in a row (at least 6 different sizes), at every place. Control: the sizes upwards, and dealt out anew."""
import sys, pickle, numpy as np
E = pickle.load(open(sys.argv[1], "rb")); S = np.array([int(l.split("\t")[1]) for l in open(sys.argv[2]).readlines()[1:-1]]); T = [(v[0][2], v[4][:, 5].astype(int)) for v in E.values() if v[4] is not None and len(v[4]) >= 10]; big = np.concatenate([np.r_[s, np.full(200, -999)] for _, s in T]); rng = np.random.default_rng(1)
def best(q, tol=4, w=10):
    b = 0; N = len(big)-len(q); A = None
    Z = [np.abs(big-x) <= tol for x in q]; h = []
    for i in range(len(q)-w+1):
        if len({round(x/6) for x in q[i:i+w]}) < 6: continue
        h.append(int(sum(Z[i+j][j:len(big)-w+j+1].astype("i1") for j in range(w)).max()))
    return max(h), h
f, h = best(S); u, hu = best(S[::-1]); r = [best(rng.permutation(S))[0] for _ in range(3)]
print("tables", len(T), "rows", len(big)-200*len(T), "| best agreement in 10 rows: forwards", f, "mean %.2f" % np.mean(h), "| upwards", u, "mean %.2f" % np.mean(hu), "| dealt out anew", r)
