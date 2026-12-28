"""Does any other picture share DUAL's colours? Colour counts in 16-level cells, compared by overlap (1 = same share of every colour),
for every colour file and every community picture. Also the same with every channel order and each channel flipped. python3 -I."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from solid import *
import itertools, re
Image.MAX_IMAGE_PIXELS = None


def h(p, flat=True):
    q = p.clip(0, 255).astype(int) >> 4; return np.bincount(q[:, 0] * 256 + q[:, 1] * 16 + q[:, 2], minlength=4096) / len(q)


D = held([f"{SERIES}/dual-{i}.rgb" for i in range(10)], 2); V = []
for fl in itertools.product((0, 1), repeat=3):
    Q = np.where(np.array(fl) == 1, 255 - D, D)
    for o in itertools.permutations(range(3)): V.append((h(Q[:, o]), str(fl) + str(o)))
R = []; n = 0
S = {}; docs = []
for line in open(DATA + "/histmatch-list.txt").read().splitlines():          # group <tab> path in the project
    k, p = line.split("\t"); docs.append(ROOT + "/" + p) if k == "doc" else S.setdefault(k, []).append(ROOT + "/" + p)
for k, ps in S.items():
    a = load(ps[:12]); a = a[::max(1, len(a) // 600000)]; n += 1; t = h(a); R.append((float(np.minimum(t, V[0][0]).sum()), max((float(np.minimum(t, v).sum()), o) for v, o in V), k))
for p in docs:
    try: a = np.asarray(Image.open(p).convert("RGB")).reshape(-1, 3)
    except Exception as e: print("could not open", p, e); continue
    a = a[::max(1, len(a) // 300000)]; n += 1; t = h(a); R.append((float(np.minimum(t, V[0][0]).sum()), max((float(np.minimum(t, v).sum()), o) for v, o in V), "doc " + os.path.basename(p)))
r = [x for x in R if not re.search("dual", x[2], re.I)]; print(n, "pictures;", "DUAL against itself, halves:", round(float(np.minimum(h(D[::2]), h(D[1::2])).sum()), 3))
print("plain, best:"); [print("  %.3f" % a, k) for a, _, k in sorted(R, reverse=True)[:14]]
print("any of 48 channel orders/flips, best (without DUAL):"); [print("  %.3f" % b[0], b[1], k) for _, b, k in sorted(r, key=lambda x: -x[1][0])[:8]]
with open(OUT + "/results/histmatch.tsv", "w") as f:
    f.write("picture\tplain overlap\tbest of 48\twhich (flips)(order)\n"); f.writelines(f"{k}\t{a:.4f}\t{b[0]:.4f}\t{b[1]}\n" for a, b, k in sorted(R, reverse=True))
