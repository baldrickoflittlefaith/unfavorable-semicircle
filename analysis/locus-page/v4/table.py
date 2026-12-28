"""The CRC-32 table in LOCUS 6 (2:07:27) with its dither, and the lengths of the game's files. Marks in CHECKS.txt.
   nice python -B analysis/locus-page/v4/table.py FOLDER_WITH_THE_VIDEOS > analysis/locus-page/v4/table.txt      (numpy, scipy, ffmpeg)
The table is calculated from its formula, the dither from Audacity's rule and the starting number 1479098033 (analysis/locus-page/v2/follow.py). Only the bytes between the start of the block and the table are read from the sound.
Writes table.npz for figure.py."""
import os, sys, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../v2")
from follow import F, ahead, FIRST, LIB, BLOCK, SEED, L, heard, noise, like, piece
T = []
for n in range(256):
    c = n
    for _ in range(8): c = (c >> 1) ^ (0xEDB88320 if c & 1 else 0)
    T.append(c)
T = np.array(T, "<u4").view("u1").astype(int); f = FIRST[6]; near = f + (7647.263 * 360 - 14) / 2; w = int(near // BLOCK) * BLOCK; N = 7600; best = None
for h in (14, 15):   # the place of the first high byte in the sound: both are tried, as in follow.py
    k = h + 2 * (w - f) - 1 - 1024; y, p = heard(sys.argv[1], 6, k, 2 * N + 2048 + 4096); y[1::2] *= -1; xs = []
    for a in (0, len(y) - 16384): xs.append(piece(y[a:a + 16384])[0])
    x = np.concatenate([xs[0][:8192], xs[1][8192 - (len(y) - 16384):]])[1024:1024 + 2 * N]; lo, hi = x[::2], x[1::2]
    s = [like(hi[i:i + 1024], L[T]) for i in range(N - 1024)]; i = int(np.argmax(s)); r = (s[i], h, k, lo, hi, i, p)
    if best is None or r[0] > best[0]: best = r
s, h, k, lo, hi, i, p = best; at = (k + 1024 + 2 * i) / 360
print(f"M1. Block of the WAV file from value {w:,}; the table begins at value {w + i:,}, {at:.3f} s into LOCUS 6 ({i:,} values after the start of the block)")
b = np.abs(hi[:, None] - L).argmin(1); b = b + (np.abs(lo - 3.5) < 4) & 255; print(f"bytes of the table read from the sound without it: {int((b[i:i + 1024] == T).sum())} of 1,024 exactly right"); b[i:i + 1024] = T; b = b[:i + 1024]
lo, hi = lo[i:i + 1024], -hi[i:i + 1024]; run = lambda **a: noise(b, w, **a)[i:]
def test(n):
    v = ((T - 128) * 256 + n) & 65535; a, c = L[v & 255], L[v >> 8]; e = np.stack([a, c], 1).ravel(); g = np.stack([lo, hi], 1).ravel(); return like(a, lo), like(c, hi), like(e, g), float(np.sqrt(((a - lo) ** 2).mean())), float(np.sqrt(((c - hi) ** 2).mean()))
def say(name, n): r = test(n); print(f"{name}: dither heights {r[0]:.4f} | byte heights {r[1]:.4f} | all 2,048 heights {r[2]:.4f} | miss {r[3]:.2f} and {r[4]:.2f} of 128 units"); return r
def many(seed=SEED, late=0, beside=0, M=20000):
    """dither of the table's 1,024 bytes from M random memories of the last five rounding errors; the memory that fits the first 256 heights best is kept"""
    s = ahead(seed, 2 * (w + i + beside) + late); C = [F(c) for c in (2.033, -2.165, 1.959, -1.590, .6149)]; e = list(np.random.default_rng(3).uniform(-1.5, 1.5, (5, M)).astype(F)); out = np.empty((1024, M), "i2"); half = F(.5); top = F(32767)
    for j, c in enumerate(T.tolist()):
        s = s * 214013 + 2531011 & 0xffffffff; p = s >> 16 & 32767; s = s * 214013 + 2531011 & 0xffffffff; r = s >> 16 & 32767; v = (c - 128) * 256; x = np.full(M, v, F)
        for k, z in zip(C, e): x = x + z * k
        o = np.rint(x + ((F(p) / top - half) + (F(r) / top - half))).astype(F); e = [x - o] + e[:4]; out[j] = np.maximum(o, -32768) - v
    a = L[out[:256] & 255]; a = a - a.mean(0); g = lo[:256] - lo[:256].mean(); m = int(np.argmax((a * g[:, None]).sum(0) / np.sqrt((a * a).sum(0) + 1e-9))); return out[:, m].astype(int), m
late768 = lambda n: like(L[n[256:] & 255], lo[256:])
q = run(); print("Likeness, 1 = identical, 0 = unrelated. M1, memory from the bytes read before the table"); say("starting number 1479098033", q)
for a in (1, 8, 32, 128, 512): print(f"   from byte {a} of the table on: dither heights {like(L[(((T - 128) * 256 + q) & 255)[a:]], lo[a:]):.4f}")
r = test(np.ones(1024, int)); print(f"no dither (every first byte the same): byte heights {r[1]:.4f} | all 2,048 heights {r[2]:.4f}"); say("random numbers one draw late", run(late=1)); say("random numbers one byte late", run(beside=1)); say("random numbers one byte early", run(beside=-1))
rng = np.random.default_rng(2); o = [test(run(seed=z))[0] for z in rng.integers(1, 2 ** 31, 20).tolist()]; print(f"20 other starting numbers: dither heights {min(o):.3f} to {max(o):.3f}")
q, m = many(); print(f"M1b. Memory chosen by the first 256 values among 20,000; judged on the other 768"); say("starting number 1479098033, all 1,024", q); v = ((T - 128) * 256 + q) & 65535
print(f"   the 768: dither heights {late768(q):.4f}; low bytes read as calculated (all below 0 count as one) {np.mean(np.abs(L[v & 255][256:] - lo[256:]) < .5 + 0 * lo[256:]):.3f} within half a unit; by 128 values:", *(f"{like(L[q[a:a + 128] & 255], lo[a:a + 128]):.3f}" for a in range(0, 1024, 128)))
z = many(late=1)[0]; print(f"   controls, the 768: one draw late {late768(z):.4f}; one byte late {late768(many(beside=1)[0]):.4f}; one byte early {late768(many(beside=-1)[0]):.4f}")
o = [late768(many(seed=z)[0]) for z in np.random.default_rng(2).integers(1, 2 ** 31, 20).tolist()]; print(f"   20 other starting numbers: {min(o):.3f} to {max(o):.3f}")
def follow(seed=SEED, late=0, beside=0, M=20000):
    """as many(), but in steps of 64: predict the next 64 with the best calculation so far, then look, keep the 200 best and vary their memories by about 0.02"""
    g = np.random.default_rng(3); s = ahead(seed, 2 * (w + i + beside) + late); C = [F(c) for c in (2.033, -2.165, 1.959, -1.590, .6149)]; e = list(g.uniform(-1.5, 1.5, (5, M)).astype(F)); half, top = F(.5), F(32767); cost = np.zeros(M); said = np.empty(1024, int)
    for a in range(0, 1024, 64):
        out = np.empty((64, M), "i2")
        for j in range(64):
            s = s * 214013 + 2531011 & 0xffffffff; p = s >> 16 & 32767; s = s * 214013 + 2531011 & 0xffffffff; r = s >> 16 & 32767; v = (int(T[a + j]) - 128) * 256; x = np.full(M, v, F)
            for k, z in zip(C, e): x = x + z * k
            o = np.rint(x + ((F(p) / top - half) + (F(r) / top - half))).astype(F); e = [x - o] + e[:4]; out[j] = np.maximum(o, -32768) - v
        said[a:a + 64] = out[:, int(np.argmin(cost))]; new = np.minimum((L[out & 255] - lo[a:a + 64, None]) ** 2, 9).sum(0); keep = np.argsort(.5 * cost + new)[:200]   # older misses count half at each step
        cost = np.repeat((.5 * cost + new)[keep], M // 200); e = [np.repeat(z[keep], M // 200) + (g.normal(0, .02, M) * (np.arange(M) % (M // 200) > 0)).astype(F) for z in e]
    return said
last = lambda n: like(L[n[128:] & 255], lo[128:]); q = follow(); print("M1c. Memory followed; every height predicted before it was used"); say("starting number 1479098033, all 1,024", q); cls = lambda n: np.where(n < 0, -1, n); read = np.array([0, 1, 2, 3, 4, 5, 6, 7, -1])[np.abs(lo[:, None] - L[[0, 1, 2, 3, 4, 5, 6, 7, 255]]).argmin(1)]
print(f"   the 896 from value 128 on: dither heights {last(q):.4f}, read as calculated {np.mean(cls(q)[128:] == read[128:]):.3f}; by 128 values:", *(f"{like(L[q[a:a + 128] & 255], lo[a:a + 128]):.3f}" for a in range(0, 1024, 128)))
z = follow(late=1); print(f"   controls, the 896: one draw late {last(z):.4f}, read as calculated {np.mean(cls(z)[128:] == read[128:]):.3f}; one byte late {last(follow(beside=1)):.4f}; one byte early {last(follow(beside=-1)):.4f}")
o = [last(follow(seed=z)) for z in np.random.default_rng(2).integers(1, 2 ** 31, 20).tolist()]; print(f"   20 other starting numbers: {min(o):.3f} to {max(o):.3f}")
print("dither calculated: smallest and largest", q.min(), q.max()); np.savez(H + "/table.npz", T=T, q=q, lo=lo, hi=hi, at=at)
A, B = 2485312, 1111304; print(f"\nM2. First two files: {A:,} + {B:,} = {A + B:,} bytes")
for n, m in ((14, 1120332), (6, 5837228)): print(f"LOCUS {n}: first readable value {FIRST[n]:,} of the WAV file, less the two files = byte {FIRST[n] - A - B:,} of the third; mnat {m:,}")
G = 13669640; g = LIB - A - B - G; print(f"third file by mnat {G:,} bytes, so it ends at value {A + B + G:,}; libcef.dll begins at {LIB:,}; between them {g:,} = {g / 512:g} x 512")
