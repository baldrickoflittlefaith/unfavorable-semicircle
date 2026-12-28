"""The shape of LOCUS with only the words of its page. FOLDER holds LOCUS0.rgb to LOCUS15.rgb, one colour a frame (the mean of all pixels):
ffmpeg -nostdin -i VIDEO -vf scale=1:1:flags=area -pix_fmt rgb24 -f rawvideo LOCUSn.rgb       python -B locus_shape_by_hand.py FOLDER"""
import sys
import numpy as np
v = [np.fromfile('%s/LOCUS%d.rgb' % (sys.argv[1], n), np.uint8).reshape(-1, 3).astype('f4') for n in range(16)]
print('frames in a video', {len(a) for a in v}); N = len(v[0])
dark = [a.sum(1) < 60 for a in v]; print('black frames, one in', *('%.1f' % (1 / d.mean()) for d in dark))
for n, d in enumerate(dark):
    e = np.flatnonzero(np.diff(np.r_[0, d.astype(int), 0])); i = np.diff(e)[::2].argmax(); run = np.diff(e)[::2][i]
    if run > 4: s = e[::2][i]; print('  LOCUS %d: %d black frames from %d:%02d:%02d' % (n, run, s // 108000, s // 1800 % 60, s // 30 % 60))
for n in (0, 1):
    m = abs(np.diff(v[n], axis=0)).sum(1); g = ~dark[n][1:] & ~dark[n][:-1]
    print('LOCUS %d, average change after frame k of six, k = 0 to 5:' % n, *('%.2f' % m[k::6][g[k::6]].mean() for k in range(6)))
# The jump comes after frame 0, so the squares begin with the second frame: 786,151 = 1 + 6 x 131,025. This is not on the page.
def squares(k):
    a = np.concatenate([v[2 * k][1:], v[2 * k + 1][1:]]).reshape(-1, 6, 3); d = np.concatenate([dark[2 * k][1:], dark[2 * k + 1][1:]]).reshape(-1, 6)
    w = (~d).astype('f4'); c = w.sum(1); return a, d, (a * w[..., None]).sum(1) / np.maximum(c, 1)[:, None], c > 3
P = [squares(k) for k in range(8)]; print('squares in a pair of videos', len(P[0][2]))
def carry(a, b):                                                 # the one movement that carries list a onto list b
    A, B = a - a.mean(0), b - b.mean(0); U, _, V = np.linalg.svd(A.T @ B); return U @ V, a.mean(0), b.mean(0)
rng = np.random.default_rng(1); back = [P[0][2]]; mirror = []; R = [np.eye(3)]
for k in range(1, 8):
    g = P[0][3] & P[k][3]; a, b = P[k][2], P[0][2]; r, ma, mb = carry(a[g], b[g]); q = (a - ma) @ r + mb; back.append(q); R.append(r)
    miss = np.sqrt(((q - b)[g] ** 2).mean(0)); j = rng.permutation(np.flatnonzero(g)); r2, ma, mb = carry(a[j], b[g]); bad = np.sqrt((((a[j] - ma) @ r2 + mb - b[g]) ** 2).mean(0))
    print('copy %d: %s, miss in each colour %s, list shuffled %s' % (k + 1, 'mirrored' if np.linalg.det(r) < 0 else 'turned  ', miss.round(2), bad.round(1)))
normal = [np.linalg.eigh(R[k] + R[k].T)[1][:, 0] for k in (1, 2, 4)]                              # a reflection turns its own normal round
print('angles between the mirrors', *('%.2f' % np.degrees(np.arccos(abs(normal[i] @ normal[j]))) for i, j in ((0, 1), (0, 2), (1, 2))))
print('how far from pure reflections', *('%.2f' % np.degrees(np.arccos(np.clip((np.trace(R[k] @ (np.eye(3) - 2 * np.outer(n, n))) - 1) / 2, -1, 1))) for k, n in zip((1, 2, 4), normal)))
for name, k, m in (('copy 4 = mirrors 1 and 2', 3, (0, 1)), ('copy 6 = 1 and 3', 5, (0, 2)), ('copy 7 = 2 and 3', 6, (1, 2)), ('copy 8 = all three', 7, (0, 1, 2))):
    T = np.eye(3)
    for i in m: T = T @ (np.eye(3) - 2 * np.outer(normal[i], normal[i]))
    print('  %s: off by %.2f degrees' % (name, np.degrees(np.arccos(np.clip((np.trace(T.T @ R[k]) - 1) / 2, -1, 1)))))
ok = np.stack([p[3] for p in P]); piece = (np.stack(back) * ok[..., None]).sum(0) / ok.sum(0)[:, None]
print('size of the averaged piece: middle 98% of the squares', (np.percentile(piece, 99, 0) - np.percentile(piece, 1, 0)).round(0), '| all but 0.01% each side', (np.percentile(piece, 99.99, 0) - np.percentile(piece, .01, 0)).round(0), '| greatest and smallest', np.ptp(piece, 0).round(0))
B = np.stack(back); B[~ok] = np.nan; g = ok.all(0)
one = np.sqrt(np.mean([((B[i][g] - B[j][g]) ** 2).sum(1).mean() / 2 for i in range(8) for j in range(i)])); print('error of a position: one copy %.2f, average of eight, from copies 1-4 against 5-8, %.2f' % (one, np.sqrt(((B[:4, g].mean(0) - B[4:, g].mean(0)) ** 2).sum(1).mean()) / 2))
print('angle of mirror 1 with green %.1f, mirror 3 with blue %.1f degrees' % (np.degrees(np.arccos(abs(normal[0][1]))), np.degrees(np.arccos(abs(normal[2][2])))))
rep = lambda n, L: abs(np.exp(2j * np.pi * (piece @ n) / L).mean()); L = np.arange(4.5, 5.5, .01)
print('rows: distance and strength along the three mirrors', *('%.2f %.3f' % (L[i], s[i]) for s in ([rep(n, x) for x in L] for n in normal) for i in [int(np.argmax(s))]))
q = rng.normal(size=(200, 3)); q /= np.linalg.norm(q, axis=1)[:, None]; q = [n for n in q if max(abs(n @ m) for m in normal) < .985]; print('%d other directions: at most %.3f' % (len(q), max(rep(n, 4.96) for n in q)))
# six frames: product of the same difference in two copies, so that separate errors cancel. In the mirrored copies frames 2 and 5 change places (the page: "the corners run the other way round")
odd = [np.linalg.det(r) < 0 for r in R]; good = ~np.any([p[1].any(1) for p in P], 0); print('squares without a black frame in any copy', good.sum())
F = [(p[0] @ r) for p, r in zip(P, R)]; print('frames 2 and 5, average product: same hand %.2f, other hand %.2f' % tuple(np.mean([((F[a][good, 1] - F[a][good, 4]) * (F[b][good, 1] - F[b][good, 4])).sum(1).mean() for a in range(8) for b in range(a) if (odd[a] != odd[b]) == w]) for w in (False, True)))
F = [f[:, [0, 4, 2, 3, 1, 5]][good] if o else f[good] for f, o in zip(F, odd)]
def apart(i, j, normals=None):
    d = [f[:, i] - f[:, j] for f in F]; w = []
    if normals is None: w = [(d[a] * d[b]).sum(1).mean() for a in range(8) for b in range(a)]
    else:
        for own, n in ((range(4), normals[1]), (range(4, 8), normals[0])):
            size = np.linalg.norm(n, axis=1); use = size > .5; n = n[use] / size[use, None]; q = [(d[a][use] * n).sum(1) for a in own]; w += [(q[a] * q[b]).mean() for a in range(4) for b in range(a)]
    return np.sign(np.mean(w)) * np.sqrt(abs(np.mean(w)))
pairs = [(i, j) for i in range(6) for j in range(i + 1, 6)]; print('frames compared, as they are:', *('%d-%d %.2f' % (i + 1, j + 1, apart(i, j)) for i, j in pairs))
# Not on the page, from analysis/slim-order/CHECKS.txt: a late colour lies in the plane through the square before, this one and the next. Only the direction at right angles to it is used, taken from the other four copies.
m = [np.nanmean(B[h], 0) for h in (slice(0, 4), slice(4, 8))]; normals = [np.cross(np.roll(x, 1, 0) - x, np.roll(x, -1, 0) - x)[good] for x in m]; normals = [np.nan_to_num(n) for n in normals]
print('at right angles to that plane:', *('%d-%d %.2f' % (i + 1, j + 1, apart(i, j, normals)) for i, j in pairs))
# order by boxes, along the mirrors. The page gives the side of the cube (158) but not its middle; the middle is found here from the page's statement that the last 3.1% lie on the first three cuts
x = piece @ np.array(normal).T; x[ok.sum(0) == 0] = np.nan; last = x[253950:]; mid = np.zeros(3)
for _ in range(5):
    for q in range(3):
        rest = np.min([abs(last[:, o] - mid[o]) if _ or o < q else np.full(len(last), 9.) for o in range(3) if o != q], 0) > 1.5; c = np.arange(np.nanpercentile(x[:, q], 5), np.nanpercentile(x[:, q], 95), .25)
        mid[q] = c[np.argmax([(abs(last[rest, q] - z) < 1.5).sum() for z in c])]
near = lambda y: float((np.nanmin(abs(y - mid), 1) < 1.5).mean()); print('within 1.5 levels of a cut: last 8,100 squares %.1f%%, the others %.1f%%' % (100 * near(last), 100 * near(x[:253950])), '| middle in the colours of copy 1', (np.linalg.inv(np.array(normal)) @ mid).round(1))
main = x[:253950]; main = np.where(np.isnan(main), mid, main); box = (main > mid) @ (4, 2, 1); runs = [(int(np.median(np.flatnonzero(box == b))), b, int((box == b).sum())) for b in range(8) if (box == b).any()]; runs.sort()
print('boxes in the order sent, with their squares:', *('%d%d%d %d' % (b >> 2, b >> 1 & 1, b & 1, n) for _, b, n in runs)); rank = np.zeros(8, int)
for i, (_, b, _) in enumerate(runs): rank[b] = i
i, j = np.sort(rng.integers(0, len(main), (2, 100000)), 0); lone = (abs(main - mid).min(1) > 1.5); u = lone[i] & lone[j]; print('pairs from boxes in the wrong order: %.2f%%' % (100 * (rank[box[i]] > rank[box[j]])[u].mean()))
key = np.zeros(len(main), int); low, side = np.tile(mid - 79, (len(main), 1)), 158.
for _ in range(5): side /= 2; b = (main > low + side); low = low + b * side; key = key * 8 + rank[b @ (4, 2, 1)]
print('the same with five halvings: %.1f%% (with the list shuffled 50%%)' % (100 * (key[i] > key[j]).mean()))
