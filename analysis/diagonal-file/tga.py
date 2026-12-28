"""Addition: what the pictures with ##. groups are, and how their low place moves.   PY -B tga.py WORK USE.tsv STATS.tsv... > tga.txt"""
from common import *
from stats import values, cut
from rows import shifts
L = [l.rstrip("\n").split("\t") for l in open(sys.argv[2])]; S = collections.defaultdict(lambda: np.zeros(4, int)); seen = set()
for f in sys.argv[3:]:
    for r in (l.rstrip("\n").split("\t") for l in open(f)):
        if len(r) != 16 or float(r[7]) < .035 or r[3] != "byte": continue
        p = L[int(r[2])][3]; M = np.memmap(p, "u1", "r"); a = int(r[4]); b = cut(np.asarray(M[a:a + N + 1])); s, c = shifts(b); k = "%s type %d, %d bits" % (Path(p).suffix, M[2], M[16]) if p.endswith(".tga") else Path(p).suffix; S[k] += [1, *c]; print(r[0], r[2], k, "row", (int(M[12]) + 256 * int(M[13])) * int(M[16]) // 8 if p.endswith(".tga") else "", "A", r[7], "stays, by 1, by 2:", c, "distance", r[14])
print("sums (windows, stays, by 1, by 2):", {k: v.tolist() for k, v in S.items()})
