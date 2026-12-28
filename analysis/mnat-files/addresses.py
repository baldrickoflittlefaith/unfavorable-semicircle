"""Step 3b of CHECKS.txt. usage: PYTHON -B addresses.py a.f32 FILE     (64-bit Windows library, image base 0x180000000)"""
import sys, struct, numpy as np
from decide import piece, B, LINES, N, F
import decide
raw = np.fromfile(sys.argv[2], "u1"); o = struct.unpack_from("<I", raw[60:64])[0]; base = struct.unpack_from("<Q", raw[o + 48:o + 56])[0]; q = o + 24 + 240; vs, va, rs, ro = struct.unpack_from("<4I", raw[q + 8:q + 24]); print("image base", hex(base), "code from", hex(va), "size", vs)
CON = {(1, 0): (16362787, 0), (1, 280): (15963296, .5), (-1, 1040): (22319226, .5), (-1, 700): (21798321, 0)}; Xs = []; V = []; G = []; g = 0
for l in LINES.split(";"):
    side, d, C, t0, t1 = map(int, l.split(",")); C, ph = CON[d, t0]
    for t in range(t0 + 10, t1, 20):
        x = piece(side, t, d, ph); p = C + 5000 * t if d > 0 else C - 5000 * (t + 4); s = -(-p // 8) * 8; a = np.arange(s, p + N - 8, 8); v = np.array([struct.unpack("<Q", raw[i:i + 8].tobytes())[0] for i in a]); ok = (v >= base + va) & (v < base + va + vs); a, v = a[ok], v[ok]
        if len(a) < 50: continue
        k = a - p; X = np.stack([x[k - 1], x[k], x[k + 1]], 1) if k[0] > 0 else np.stack([x[k[1:] - 1], x[k[1:]], x[k[1:] + 1]], 1); v = v if k[0] > 0 else v[1:]
        Xs.append((X - X.mean(0)) / x.std()); V.append(v - base); G.append(np.full(len(v), g)); g += 1        # x[k-1] = byte 0 less the byte before it; x[k] = byte 1 less byte 0; x[k+1] = byte 2 less byte 1
X = np.concatenate(Xs); V = np.concatenate(V).astype("i8"); G = np.concatenate(G); cnt = np.bincount(G); print(len(V), "addresses in", g, "pieces, different ones:", len(set(V.tolist())))
def score(v):
    b0, b1, b2 = (v & 255).astype(float), (v >> 8 & 255).astype(float), (v >> 16 & 255).astype(float); P = np.stack([b0, b1 - b0, -b1], 1)                     # byte 2 is left out of the prediction: only the two lowest bytes count
    for c in range(3): P[:, c] -= (np.bincount(G, P[:, c]) / cnt)[G]
    return float((P * X).sum() / np.sqrt((P ** 2).sum() * (X ** 2).sum()))
rg = np.random.default_rng(5); true = score(V); mv = [score(V + 16 * int(k)) for k in rg.choice(np.r_[-4096:0, 1:4097], 200, replace=False)]; sh = []
for _ in range(200): pm = np.lexsort((rg.random(len(G)), G)); sh.append(score(V[pm]))
for n, w in (("moved by one amount", mv), ("shuffled inside each piece", sh)): print(f"true values {true:.4f}; {n}: best {max(w):.4f}, mean {np.mean(w):.4f}, spread {np.std(w):.4f}, so {(true - np.mean(w)) / np.std(w):.1f} spreads above")
print("descriptive, no mark: score when all addresses are moved by so many bytes"); D = [-4096, -1024, -256, -128, -64, -48, -32, -16, 0, 16, 32, 48, 64, 128, 256, 1024, 4096]; print("   ", " ".join(f"{d}:{score(V + d):.4f}" for d in D))
best = [];
for h in range(g):
    m = G == h; X0, V0 = X[m], V[m]
    def one(v):
        b0, b1 = (v & 255).astype(float), (v >> 8 & 255).astype(float); P = np.stack([b0, b1 - b0, -b1], 1); P -= P.mean(0); return float((P * X0).sum() / np.sqrt((P ** 2).sum() * (X0 ** 2).sum() + 1e-9))
    r = {d: one(V0 + d) for d in range(-32768, 32768, 16)}; k = max(r, key=r.get); best.append((int(m.sum()), k, round(r[k], 3), round(r[0], 3)))
print("each piece alone: addresses, move with the best score among 4,096, that score, score unmoved"); print("   ", best)
