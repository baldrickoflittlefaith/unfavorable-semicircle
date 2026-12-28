"""DOG and LUNA in BROAD: how often do rows of pixels spell other words?   nice PY -B analysis/drawn-letters/broad_dog.py > analysis/drawn-letters/broad_dog.txt"""
import itertools, re, numpy as np
from collections import Counter
from PIL import Image
B = np.load("analysis/shared-sources/set.npz")["BROAD"].astype(np.float32); L = B.max(2) > 40; H, W = L.shape; print("lit share of BROAD %.4f" % L.mean())
def cells(p, h, w):
    a = np.asarray(Image.open(p).convert("RGB")).astype(float); r, c = a.shape[:2]; return a[((np.arange(h) + .5) * r / h).astype(int)][:, ((np.arange(w) + .5) * c / w).astype(int)]
def seek(c, lit):
    h, w = c.shape[:2]; s = np.zeros((H - h + 1, W - w + 1))
    for y in range(h):
        for x in range(w): s += np.abs(B[y:H - h + 1 + y, x:W - w + 1 + x] - c[y, x]).mean(2)
    s /= h * w; i = np.argsort(s.ravel())[:2]; return [(round(float(s.flat[j]), 1), *divmod(int(j), W - w + 1)) for j in i]
D = cells("sources/community-wiki/docs/broad_dog.png", 4, 7); U = cells("sources/community-wiki/docs/broad_luna.png", 5, 15); sd, su = seek(D, 40), seek(U, 10); print("cut-out DOG found in BROAD (mean error, row, column; best and next)", sd, "| LUNA", su)
show = lambda a: "\n".join("   " + "".join("#" if v else "." for v in r) for r in a)
_, y, x = sd[0]; print(show(L[y:y + 4, x:x + 7])); _, yl, xl = su[0]; Q = B.max(2)[yl:yl + 5, xl:xl + 15]; print(Q.astype(int)); print(show(Q > 10))
G4 = dict(A=".#. #.# ### #.#", B="##. ### #.# ###", C=".## #.. #.. .##", D="##. #.# #.# ##.", E="### ##. #.. ###", F="### ##. #.. #..", G=".## #.. #.# .##", H="#.# ### #.# #.#", I="### .#. .#. ###", J="..# ..# #.# .#.", K="#.# ##. #.# #.#", L="#.. #.. #.. ###", M="### ### #.# #.#", N="##. #.# #.# #.#",
          O=".#. #.# #.# .#.", P="### #.# ### #..", Q=".#. #.# ### .##", R="##. #.# ##. #.#", S=".## #.. ..# ##.", T="### .#. .#. .#.", U="#.# #.# #.# ###", V="#.# #.# #.# .#.", W="#.# #.# ### ###", X="#.# .#. .#. #.#", Y="#.# #.# .#. .#.", Z="### ..# #.. ###")
g = {k: np.array([[c == "#" for c in r] for r in v.split()]) for k, v in G4.items()}; KS = sorted(g)
text = " ".join(open(f"analysis/widths-and-delock/public/{k}.txt", encoding="utf-8", errors="ignore").read() for k in ("1342-0", "43-0", "59", "75", "136", "93-0")); wc = Counter(re.findall(r"(?<![\w’'])[a-z]{3,4}(?![\w’'])", text)); W3 = {w.upper() for w, n in wc.items() if len(w) == 3 and n >= 3} | {"DOG"}
def count(M, step):
    m = {}
    for k in KS:
        z = np.ones((H - 3, W - 2), bool)
        for i in range(4):
            for j in range(3): z &= M[i:H - 3 + i, j:W - 2 + j] == g[k][i, j]
        m[k] = z
    w = W - 2 - 2 * step; out = {}
    for a, b in itertools.product(KS, KS):
        p = m[a][:, :w] & m[b][:, step:step + w]
        if p.any():
            for c in KS: out[a + b + c] = int((p & m[c][:, 2 * step:2 * step + w]).sum())
        else:
            for c in KS: out[a + b + c] = 0
    return out
rng = np.random.default_rng(1)
for nm, step in (("letters sharing a column, as in DOG", 2), ("letters side by side", 3), ("one column between", 4)):
    r = count(L, step); v = np.array(list(r.values())); w = {k: r[k] for k in W3}; print(f"{nm}: DOG {r['DOG']} times; rows of three letters found at least once: {(v > 0).sum()} of {len(v)}; found as often as DOG or more: {100 * (v >= max(r['DOG'], 1)).mean():.1f}% of all, {sum(q >= max(r['DOG'], 1) for q in w.values())} of {len(w)} words; words found: {sorted((k for k in w if w[k]), key=lambda k: -w[k])[:40]}")
G5 = {k: np.array([[c == "#" for c in r] for r in v.split()]) for k, v in dict(A=".#. #.# ### #.# #.#", B="##. #.# ##. #.# ##.", C=".## #.. #.. #.. .##", D="##. #.# #.# #.# ##.", E="### #.. ##. #.. ###", F="### #.. ##. #.. #..", G=".## #.. #.# #.# .##", H="#.# #.# ### #.# #.#", I="# # # # #", J="..# ..# ..# #.# .#.", K="#.# #.# ##. #.# #.#", L="#. #. #. #. ##", M="#...# ##.## #.#.# #...# #...#",
      N="#..# ##.# #.## #..# #..#", O=".#. #.# #.# #.# .#.", P="##. #.# ##. #.. #..", Q=".#. #.# #.# ### .##", R="##. #.# ##. #.# #.#", S=".## #.. .#. ..# ##.", T="### .#. .#. .#. .#.", U="#.# #.# #.# #.# ###", V="#.# #.# #.# #.# .#.", W="#...# #...# #.#.# ##.## #...#", X="#.# #.# .#. #.# #.#", Y="#.# #.# .#. .#. .#.", Z="### ..# .#. #.. ###").items()}
word = lambda w: np.concatenate([np.pad(G5[c], ((0, 0), (0, 1))) for c in w], 1)[:, :-1]
def fit(w):
    t = word(w); best = -1
    for th in (10, 40): 
        for dx in range(-2, 4):
            a = B.max(2)[yl:yl + 5, xl + dx:xl + dx + t.shape[1]] > th
            if a.shape == t.shape: best = max(best, float(np.corrcoef(a.ravel(), t.ravel())[0, 1]))
    return best
c4 = [w.upper() for w, n in wc.most_common() if len(w) == 4 and w.upper() != "LUNA"]; f = {w: fit(w) for w in c4[:300]}; l = fit("LUNA"); print(f"LUNA at its place: likeness {l:.3f}; first 60 other words: best {max(f[w] for w in c4[:60]):.3f}, as good or better {sum(f[w] >= l for w in c4[:60])}; of 300: {sum(v >= l for v in f.values())}; best {sorted(f, key=lambda k: -f[k])[:8]}")
t = word("LUNA"); h, w = t.shape; z = (t - t.mean()) / np.linalg.norm(t - t.mean()); M = L.astype(np.float32); S = sum(M[i:H - h + 1 + i, j:W - w + 1 + j] * z[i, j] for i in range(h) for j in range(w)); n = sum(M[i:H - h + 1 + i, j:W - w + 1 + j] for i in range(h) for j in range(w)); q = S / np.sqrt(np.maximum(n - n * n / (h * w), 1e-6)); print("places of BROAD where LUNA fits better than there:", int((q > l).sum()), "best", round(float(q.max()), 3))
