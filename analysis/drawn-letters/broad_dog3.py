"""Change 4: words of three letters in BROAD and in BROAD mirrored, with 0, 1 and 2 wrong pixels of 28.   nice PY -B analysis/drawn-letters/broad_dog3.py > analysis/drawn-letters/broad_dog3.txt"""
import contextlib, io
src = open("analysis/drawn-letters/broad_dog2.py").read().split('print("DOG\'s cut-out')[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
V0 = V.copy(); rng = np.random.default_rng(5); rows = [176, 181, 182, 185]; print("the four rows as they stand, columns 262 to 278:"); print("\n".join("  row %d  " % (r + 1) + "".join("#" if v > 40 else "." for v in V0[r, 261:278]) for r in range(174, 188)))
non = ["".join(rng.choice(KS, 3)) for _ in range(2000)]; non = [w for w in dict.fromkeys(non) if w not in W3]; T = sorted(W3) + non; pat = np.stack([np.pad(g[t[0]], ((0, 0), (0, 4))) | np.pad(g[t[1]], ((0, 0), (2, 2))) | np.pad(g[t[2]], ((0, 0), (4, 0))) for t in T]).reshape(len(T), 28).astype(np.float32); ps = pat.sum(1)
for nm, X in (("BROAD", V0), ("mirrored left-right", V0[:, ::-1]), ("upside down", V0[::-1]), ("turned by 180", V0[::-1, ::-1])):
    V = X; q = []
    for x, r, m in strips(7, 40):
        if len(r) > 3: z = np.lib.stride_tricks.sliding_window_view(m, 4, 0).transpose(0, 2, 1); q.append(z[r[3:] - r[:-3] <= 12].reshape(-1, 28))
    q = np.concatenate(q); q = q[(q.sum(1) >= 9) & (q.sum(1) <= 25)].astype(np.float32); D_ = np.zeros((3, len(T)), int)
    for i in range(0, len(q), 20000): b = q[i:i + 20000]; e = b.sum(1)[:, None] + ps[None] - 2 * b @ pat.T; D_ += np.stack([(e <= k + .1).sum(0) for k in range(3)])
    nw = len(W3); top = np.argsort(-D_[1, :nw])[:8]; print(f"{nm}: strips of four rows {len(q)}; places that spell a word with 0, 1, 2 wrong pixels: {D_[:, :nw].sum(1).tolist()} for {nw} words, {D_[:, nw:].sum(1).tolist()} for {len(T) - nw} random rows of letters; DOG {D_[:, T.index('DOG')].tolist()}; most often with one wrong: {[(T[i], int(D_[1, i])) for i in top]}", flush=True)
