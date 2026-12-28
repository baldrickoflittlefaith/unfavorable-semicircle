"Test 2: both marks for every picture.   PY -B analysis/rerun-pictures/t2_judge.py PICS.npz WEAVE.txt   (WEAVE.txt from analysis/weaves/weave.py on PICS.npz)"
import re, sys, collections, numpy as np
from scipy.ndimage import gaussian_filter as g
Z = np.load(sys.argv[1]); C = collections.defaultdict(list); pic = part = None
for l in open(sys.argv[2]):                                        # as analysis/weaves/passes.py
    if l.startswith("=="): pic = re.sub(r" \d+ x \d+$", "", l[3:].split(" shown")[0])
    elif "lone points" in l: part = l.split("|")[0].strip()
    elif " A1 class" in l:
        k = l[:17].strip(); m = re.search(r"A1 class +(\d+):.*?gain (\S+) \(chance to ([^)]+)\).*A2 class +(\d+) stands out (\S+) \(chance to ([^)]+)", l); c1, g1, m1, c2, g2, m2 = [float(v) for v in m.groups()]
        if g1 == g1 and g1 > m1 and g1 >= .067: C[pic, k, "A1", int(c1)].append((part, g1))
        if g2 > m2 and g2 >= .015: C[pic, k, "A2", int(c2)].append((part, g2))
def cc(a, b):                                                      # as analysis/weaves/families.py
    a = a - g(a, 24.); b = b - g(b, 24.); e = 4 if min(a.shape) > 40 else 2; return np.corrcoef(a[e:-e, e:-e].ravel(), b[e:-e, e:-e].ravel())[0, 1]
def fam(a):
    ok = a[..., 0] >= 0; b = np.where(ok, a.max(2), 0).astype(np.float32); y, x = np.mgrid[:a.shape[0], :a.shape[1]]; f = lambda m: g(b * (m & ok), 4.) / np.maximum(g((m & ok).astype(np.float32), 4.), 1e-4); R = {}
    for n, v in (("rows", y), ("columns", x)):
        F = [f(v % 4 == i) for i in range(4)]; R[n] = (cc(F[0], F[2]) + cc(F[1], F[3])) / 2 - (cc(F[0], F[1]) + cc(F[0], F[3]) + cc(F[1], F[2]) + cc(F[2], F[3])) / 4
    h = (y // 2 + x // 2) % 2; o = (y % 2 == 1) & (x % 2 == 1); A = [f(o & (h == i)) for i in (0, 1)]; B = [f(~o & (h == i)) for i in (0, 1)]; R["grid"] = min(cc(*A), cc(*B)) - (cc(A[0], B[1]) + cc(A[1], B[0])) / 2; return R
S = collections.Counter(); N = collections.Counter()
for k in Z.files:
    if k in ("DEPTH", "GOLDEN-2022", "HARVEST"): continue
    v = sorted(((len([t for t in q if t[0] != "whole"]), max(t[1] for t in q), key) for key, q in C.items() if key[0] == k), reverse=True); v = [t for t in v if t[0] >= 2]; F = fam(Z[k]); gap = max(F.values()); one, two = bool(v), gap >= .1
    print(f"{k}: slides mark {'yes, ' + ' '.join(map(str, v[0][2][1:])) + f' in {v[0][0]} tiles, gain up to {v[0][1]:.2f}' if one else 'no'}; families gap " + ", ".join(f"{a} {b:.2f}" for a, b in F.items()), "| WEAVE" if one and two else "| faint period" if one or two else "| nothing")
    m = re.match(r"(.+) \+ \w+ by (\w+)", k); t = ("woven, " + m[2] + ": " + m[1]) if m else ("alone: " + k.split(" as ")[1]) if " as " in k else None
    if t: N[t] += 1; S[t] += one and two
for t in sorted(N): print("==", t, "pass both marks", S[t], "of", N[t])
