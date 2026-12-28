"""As broad_dog.py, with the empty rows of each strip dropped (change 3).   nice PY -B analysis/drawn-letters/broad_dog2.py > analysis/drawn-letters/broad_dog2.txt"""
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): exec(open("analysis/drawn-letters/broad_dog.py").read())
V = B.max(2)
def strips(w, th):
    "every strip w columns wide, its empty rows dropped: column, rows kept, lit pixels"
    M = V > th; cs = np.pad(np.cumsum(M, 1), ((0, 0), (1, 0)))
    for x in range(W - w + 1): r = np.flatnonzero(cs[:, x + w] - cs[:, x]); yield x, r, M[r, x:x + w]
def near(cut, w, h):
    o = []
    for x, r, m in strips(w, 40):
        if len(r) < h: continue
        s = sum(np.abs(B[r[i:len(r) - h + 1 + i], x:x + w] - cut[i]).mean((1, 2)) for i in range(h)) / h; i = int(s.argmin()); o.append((round(float(s[i]), 1), r[i:i + h].tolist(), x))
    return sorted(o)[:3]
print("DOG's cut-out, best places (mean error of 255, rows, column):", near(D, 7, 4)); print("LUNA's:", near(U, 15, 5))
WL = sorted(W3); print("the three-letter words tried:", len(WL))
for nm, step in (("sharing a column", 2), ("side by side", 3), ("one column between", 4)):
    n = 2 * step + 3; T = Counter(); code = lambda a: (a.reshape(*a.shape[:-2], 12) * (1 << np.arange(12))).sum(-1); inv = {int(code(g[k])): k for k in KS}; ok = np.isin(np.arange(4096), list(inv))
    for th in (40,):
        for x, r, m in strips(n, th):
            if len(r) < 4: continue
            q = np.lib.stride_tricks.sliding_window_view(m, 4, 0).transpose(0, 2, 1); q = q[r[3:] - r[:-3] <= 12]; c = [code(q[:, :, s:s + 3].reshape(len(q), 4, 3)) for s in (0, step, 2 * step)]
            for i in np.flatnonzero(ok[c[0]] & ok[c[1]] & ok[c[2]]): T["".join(inv[int(k[i])] for k in c)] += 1
    print(f"{nm}: DOG {T['DOG']} times; {sum(T.values())} places spell three letters, {len(T)} different rows of 17,576; as often as DOG or more: {sum(v >= max(T['DOG'], 1) for v in T.values())}; words: {[(k, T[k]) for k in sorted(W3 & set(T), key=lambda k: -T[k])]}; commonest {T.most_common(6)}")
def anywhere(w):
    t = word(w).astype(float); z = t - t.mean(); z /= np.linalg.norm(z); h, k = t.shape; best = (-1,)
    for x, r, m in strips(k, 10):
        if len(r) < 5: continue
        m = m.astype(float); n = len(r) - 4; s = sum(m[i:n + i] @ z[i] for i in range(5)); c = sum(m[i:n + i].sum(1) for i in range(5)); q = s / np.sqrt(np.maximum(c - c * c / (h * k), 1e-6)); q[r[4:] - r[:-4] > 12] = -1; i = int(q.argmax()); best = max(best, (float(q[i]), int(r[i]), x))
    return best
l = anywhere("LUNA"); o = {w: anywhere(w)[0] for w in c4[:60]}; print("LUNA anywhere:", l, "| 60 other words anywhere: middle %.3f, best %.3f, as good as LUNA or better %d" % (np.median(list(o.values())), max(o.values()), sum(v >= l[0] for v in o.values())), sorted(o, key=lambda k: -o[k])[:10])
