"4, added: H against itself with its blocks in another order, in the pictures where it ranked high.   PY -B analysis/jalvinsach-whole/elsewhere2.py > .../elsewhere2.txt"
import sys, io, contextlib; sys.path.insert(0, "analysis/jalvinsach-whole")
src = open("analysis/jalvinsach-whole/elsewhere.py").read().split('Z = np.load')[0]; exec(src)
import re
g = np.random.default_rng(41); M = np.stack([H] + [np.concatenate([np.roll(H, 7 * i)[k * 50:k * 50 + 50] for k in g.permutation(14)]) for i in range(100)]).astype(np.float32); Z = np.load("analysis/shared-sources/set.npz")
old = {}
for l in open("analysis/jalvinsach-whole/elsewhere.txt"):
    m = re.match(r"(.+) \d+ x \d+, over (\d+): .*as high (\d+)", l)
    if m: old[m[1], int(m[2])] = int(m[3])
line("JALVINSACH", picture((J[1:].max(2) > 50).astype(np.float32))); n = hi = 0
for (k, t), r in old.items():
    if r > 2 or k not in Z.files: continue
    a = Z[k].astype(np.float32); a = a[1:-1] if k in ("HARVEST", "DEPTH") else a; m = a.max(2); m[a[..., 0] < 0] = np.nan; q = picture(np.where(np.isnan(m), np.nan, m > t).astype(np.float32)); line(f"{k}, over {t}", q); n += 1; hi += q[0] > q[1:].max()
print("above all 100 re-ordered H:", hi, "of", n)
