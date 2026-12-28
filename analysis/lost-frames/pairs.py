"""L2: which pictures of different videos share six or more dots (place and sign)?  nice PYTHON -B analysis/lost-frames/pairs.py > analysis/lost-frames/pairs.txt   (after harvest.py)"""
from lib import *
from scipy.sparse import csr_matrix
from collections import Counter
def load(name):
    z = np.load(WORK + name + ".npz"); return z["where"], z["p"].astype(np.int32), z["l"]
def mat(p, l, turn=False):
    q = 2499 - p if turn else p; r, c = np.nonzero(l); return csr_matrix((np.ones(len(r), np.int8), (r, q[r, c] * 2 + (l[r, c] > 0))), shape=(len(p), 5000), dtype=np.int8)
group = lambda s: "BRINE" if s.startswith("BRINE") else "FMI" if s.startswith("FMI") else s
names = sorted(os.path.basename(f)[:-4] for f in glob.glob(WORK + "*.npz"))
ref = [n for n in names if re.match(r"brill|N_|BRILL_49999_long|BRINE|CAB|MUL|LEE|EL$|RIA|DEPTH_concat_full|574016|REVI|FMI", n)]
R, tag, wh = [], [], []
for i, n in enumerate(ref):
    w, p, l = load(n); ok = (l != 0).sum(1) >= 6; R.append((p[ok], l[ok])); tag += [i] * int(ok.sum()); wh += w[ok].tolist()
rp, rl = np.concatenate([x[0] for x in R]), np.concatenate([x[1] for x in R]); tag, wh = np.array(tag), np.array(wh); A, T = mat(rp, rl).T.tocsr(), mat(rp, rl, True).T.tocsr()
print(len(rp), "reference pictures with six dots or more:", dict(Counter(np.array(ref)[tag].tolist())), flush=True)
out = open(WORK + "hits.tsv", "w")
for n in names:
    if n in ("NIL",): continue
    w, p, l = load(n); ok = (l != 0).sum(1) >= 6; w, p, l = w[ok], p[ok], l[ok]
    if not len(p): print(n, "no picture with six dots"); continue
    h, t = Counter(), Counter(); M = mat(p, l)
    for i in range(0, len(p), 1500):
        for B, c, real in ((A, h, 1), (T, t, 0)):
            m = (M[i:i + 1500] @ B).tocoo(); k = m.data >= 6
            for r, q, d in zip(m.row[k] + i, m.col[k], m.data[k]):
                a = ref[tag[q]]
                if group(a) == group(n) and (group(n) == "BRINE" and a.replace("_mp4", "") == n.replace("_mp4", "") or a == n): continue
                c[a] += 1
                if real: out.write(f"{n}\t{w[r]}\t{a}\t{wh[q]}\t{d}\n")
    print(n, f"{len(p)} pictures; hits {dict(h) or 0}; turned {dict(t) or 0}", flush=True)
