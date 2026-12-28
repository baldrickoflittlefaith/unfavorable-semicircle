"""Test 3 of CHECKS.txt: what are the dots at FORM's right edge?   PY -B form_dots.py > form_dots.txt"""
import numpy as np; from scipy.ndimage import convolve; rg = np.random.default_rng(3)
P = "../../viewer/composites/one-offs/form-%d.rgb"; J = np.concatenate([np.fromfile(P % i, np.uint8).reshape(-1, 3) for i in range(3)]); m = len(J) // 1664; im = J[:m * 1664].reshape(m, 1664, 3).astype(int); D = np.array([[0, 1, 1, 0], [1, 1, 1, 1], [1, 1, 1, 1], [0, 1, 1, 0]], bool)
black = im.sum(2) < 40; pink = (im[..., 0] >= 200) & (im[..., 1] < 90); ink = black | pink
def lattice(mask, r1, r2, c1=1630, c2=1664):
    """row and column of the first dot (0 to 7), rows every 4, columns every 8, each second row moved by 4"""
    best = (-1,)
    for a in range(8):
        for b in range(8):
            z = np.zeros((r2 - r1 + 8, 1664 + 8), bool)
            for k in range(-2, (r2 - r1) // 4 + 2):
                for c in range(b + 4 * (k % 2), 1664, 8):
                    r = a + 4 * k
                    if 0 <= r < r2 - r1: z[r:r + 4, c:c + 4] |= D
            z = z[:r2 - r1, :1664]; q, w = z[:, c1:c2], mask[r1:r2, c1:c2]; s = (q == w).mean()
            if s > best[0]: best = (s, a, b, q)
    return best
def sites(r1, r2, a, b, c0=1612): return [(r1 + a + 4 * k, c, k) for k in range(0, (r2 - r1) // 4 + 1) for c in range(b + 4 * (k % 2), 1664, 8) if c >= c0 and r1 + a + 4 * k + 4 <= r2 and c + 4 <= 1664]
for i, (r1, r2) in enumerate(((0, 68), (69, 136), (137, 205))):
    s, a, b, _ = lattice(ink, r1, r2); print(f"FORM {i}: rows {r1} to {r2-1}, first dot at row {r1+a}, column {b} (modulo 8); pixels from column 1630 as the lattice says {s:.4f}")
    if i == 0:
        z = np.zeros((66, 1664), bool)
        for r in range(a - 4, 66, 4):
            k = (r - a) // 4
            for c in range(b + 4 * (k % 2), 1664, 8):
                for y in range(4):
                    for x in range(4):
                        if D[y, x] and 0 <= r + y < 66 and c + x < 1664: z[r + y, c + x] = True
        q = black[:66]; print("   black pixels, rows 0 to 65, on a dot of the lattice: %.4f of %d; black pixels in rows 0 and 1 (dots cut by the upper edge) %d, in the last two columns (cut by the right edge) %d" % ((z & q).sum() / q[:, 1600:].sum(), q[:, 1600:].sum(), q[:2, 1600:].sum(), q[:, 1662:].sum()))
    S = sites(r1, r2, a, b, 1632); lit = [ink[r:r + 4, c:c + 4] for r, c, _ in S]; sz = np.array([x.sum() for x in lit]); same = np.mean([(x == D).all() for x in lit]); pk = [x for x, (r, c, _) in zip(lit, S) if (pink | black)[r + 1:r + 3, c + 1:c + 3].all()]; print(f"   places with a pink or black middle: {len(pk)}, of these with exactly the 12 pixels {sum((x == D).all() for x in pk)}"); print(f"   whole dots from column 1632: {len(S)}, with exactly the 12 pixels {same:.3f}; sizes", dict(zip(*map(lambda v: v.tolist(), np.unique(sz, return_counts=True)))))
s, a, b, _ = lattice(ink, 0, 68); S = [q for q in sites(0, 68, a, b, 1612) if q[0] <= 65]; B = {(k, (c - b) // 4): bool(black[r:r + 4, c:c + 4][D].mean() > .5) for r, c, k in S}; full = [k for k in range(0, 18) if any(q[0] == k for q in B)]
print("BLACK OR NOT at each place, rows of dots 1 to %d (# black, o not, blank: no place)" % (max(full) + 1)); cs = sorted({c for _, c in B})
for k in full: print("   ", "".join("#" if B.get((k, c)) else "o" if (k, c) in B else " " for c in range(cs[0], cs[-1] + 1)), " picture row", a + 4 * k)
v = np.array(list(B.values())); print(f"black {v.sum()} of {len(v)} = {v.mean():.3f}; without the two last rows {np.mean([x for (k, c), x in B.items() if k < max(full) - 1]):.3f} of {sum(k < max(full) - 1 for k, _ in B)}")
def foretell(B, only=None):
    h = n = 0
    for (k, c), x in B.items():
        if only and k not in only: continue
        q = [B[(k + i, c + j)] for i in (-1, 1) for j in (-1, 1) if (k + i, c + j) in B]
        if len(q) >= 2: n += 1; h += (np.mean(q) > .5) == x if np.mean(q) != .5 else .5
    return h / n, n
kk = [k for k in full if k < max(full) - 1]; print("black foretold by the nearest places (rows without the last two): %.3f of %d; commonest alone %.3f" % (*foretell(B, kk), max(np.mean([B[q] for q in B if q[0] in kk]), 1 - np.mean([B[q] for q in B if q[0] in kk]))))
# colours of the dots that are not black, below row 66: is the kind given by the column?
for i, (r1, r2) in enumerate(((69, 136), (137, 205))):
    _, a2, b2, _ = lattice(ink, r1, r2); C = {(k, (c - b2) // 4): im[r:r + 4, c:c + 4][D].mean(0) for r, c, k in sites(r1, r2, a2, b2)}; kind = lambda q: "green" if q[1] > 150 else "pink" if q[0] > 200 else "dark"; K = {p: kind(q) for p, q in C.items()}; hit = 0
    for (k, c), x in K.items(): o = [y for (k2, c2), y in K.items() if c2 == c and k2 != k]; hit += max(set(o), key=o.count) == x
    print(f"FORM {i+1}: kinds {dict((x, list(K.values()).count(x)) for x in set(K.values()))}; foretold by the column alone {hit/len(K):.3f} of {len(K)}")
# control: made patterns
yy, xx = np.mgrid[:64, :48]; bg = im[80:144, 1560:1608]
def cells(mask): return [mask[r:r + 4, c:c + 4] for k in range(16) for r in [4 * k] for c in range(4 * (k % 2), 45, 8)]
def name(mask):
    nb = convolve(mask.astype(int), np.ones((3, 3), int), mode="wrap") - mask
    if not mask.any() or (nb[mask] >= 3).mean() < .5: return "O"
    x = [q for q in cells(mask) if q.any()]; sz = [q.sum() for q in x]; u = [q for q in x if q.sum() >= 4]
    if np.mean([(q == D).all() for q in x]) >= .9: return "P"
    big = np.any([q for q in x if q.sum() == max(sz)], 0); return "H" if len(set(sz)) >= 4 and np.mean([(q & big).sum() / q.sum() for q in x]) >= .8 else "?"
bay = np.array([[0]]); 
for _ in range(3): bay = np.block([[4 * bay, 4 * bay + 2], [4 * bay + 3, 4 * bay + 1]])
rank = np.array([[12, 6, 7, 13], [5, 0, 1, 8], [4, 3, 2, 9], [15, 11, 10, 14]]); scr = np.full((8, 8), 16); scr[:4, :4] = rank; scr[4:, 4:] = rank; res = {}
for want in "HOPM":
    for _ in range(100):
        g = np.clip(rg.uniform(.05, .3) + rg.uniform(.1, .5) * (xx / 48 * np.cos(t := rg.uniform(0, 6.28)) + yy / 64 * np.sin(t)), .03, .95); on = {(k, j): True for k in range(16) for j in range(6)}; full_ = np.zeros((64, 56), bool)
        for k in range(16):
            for j, c in enumerate(range(4 * (k % 2), 45, 8)): full_[4 * k:4 * k + 4, c:c + 4] = D
        full_ = full_[:, :48]; mk = {"H": scr[yy % 8, xx % 8] < g * 17, "O": bay[yy % 8, xx % 8] < g * 64, "P": full_, "M": full_}[want] ^ (rg.random((64, 48)) < .002); K = name(mk)
        if want in "PM":
            A = {(k, 2 * j + k % 2): (rg.random() < .56 if want == "M" else (k > 7)) for k in range(16) for j in range(6)}; f = foretell(A)[0]; K = "M" if K == "P" and f < .8 else K
        res[want, K] = res.get((want, K), 0) + 1
print("CONTROL, made and named:", {a + " as " + b: n for (a, b), n in sorted(res.items())})
