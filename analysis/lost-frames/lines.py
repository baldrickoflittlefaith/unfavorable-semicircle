"""L2, second part: do the hits of pairs.py follow a line of numbers, and how many come when one side is moved by a whole compression square?
nice PYTHON -B analysis/lost-frames/lines.py > analysis/lost-frames/lines.txt   (after pairs.py)"""
from lib import *
from scipy.sparse import csr_matrix
from collections import defaultdict
base = lambda s: "BRINE" if s.startswith("BRINE") else re.sub(r"(_\d+)?(_mp4)?$", "", s) if not re.match(r"brill50000|BRILL|574016|\d", s) else "numbered" if re.fullmatch(r"\d{6}", s) else s
def seq(s, k):
    """a running number: BRINE b, frame k -> pixel; others: part and place"""
    k = int(k); m = re.search(r"_(\d+)", s); return 10000 * int(m[1]) + int(1.85 * k - 2.9) if s.startswith("BRINE") else int(38 * k / 30 + .35) if s == "BRILL_49999_long" else k + (int(m[1]) * 1000000 if m and not s.startswith("BRILL") else 0)
H = defaultdict(list)
for r in open(WORK + "hits.tsv"): a, i, b, j, d = r.split("\t"); H[base(a), base(b)].append((seq(a, i), seq(b, j), a.replace("_mp4", ""), b.replace("_mp4", "")))
print("pairs of series with 20 hits or more: hits, and the greatest number of them on one line (one part against one part, same pixel to within 30, speeds of 0.5 to 2.5 or the same number)")
for (a, b), h in sorted(H.items(), key=lambda t: -len(t[1])):
    if len(h) < 20: continue
    parts = defaultdict(list)
    for x, y, p, q in h: parts[p, q].append((x, y))
    best = (0,)
    for k, v in parts.items():
        x, y = np.array(v, float).T
        for s in np.r_[1, np.arange(.5, 2.5, .001)]:
            c = np.unique(np.floor((y - s * x) / 30), return_counts=True)[1].max()
            if c > best[0]: best = (int(c), k, round(float(s), 3), len(v))
    print(f"{a} and {b}: {len(h)} hits; best line {best}", flush=True)
def load(n): z = np.load(WORK + n + ".npz"); ok = (z["l"] != 0).sum(1) >= 6; return z["p"][ok].astype(int), z["l"][ok]
def mat(p, l, by=0):
    x, y = p % 50 + by, p // 50 + by; keep = (l != 0) & (p % 50 < 48) & (p // 50 < 48); x, y = np.where(x >= 48, x - 48, x), np.where(y >= 48, y - 48, y); r, c = np.nonzero(keep)
    return csr_matrix((np.ones(len(r), np.int16), (r, (y[r, c] * 50 + x[r, c]) * 2 + (l[r, c] > 0))), shape=(len(p), 5000))
R = [load(f"BRINE_{b}") for b in range(16)] + [load("BRILL_49999_long")]; rp, rl = [np.concatenate(x) for x in zip(*R)]; X = [mat(rp, rl, by).T.tocsr() for by in (0, 16, 32)]
for n in ("CLEAN_5", "CLEAN_6", "CLEAN_7", "FEND_4", "FEND_13", "LOCUS_10", "BROAD_0", "BRILL_49999_long"):
    M = mat(*load(n)); c = [0, 0, 0]
    for i in range(0, M.shape[0], 1500):
        for j, x in enumerate(X): c[j] += int(((M[i:i + 1500] @ x).data >= 6).sum())
    print(f"{n} against BRINE and BRILL 49999: in place {c[0]}, moved by one square {c[1]}, by two {c[2]}" + (" (in place it meets itself)" if n.startswith("BRILL") else ""), flush=True)
