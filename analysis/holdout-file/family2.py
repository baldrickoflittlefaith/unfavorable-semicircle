"""family2.py ADPCM.so BYTES.npz KEY.npy : two independent pairs in 4 points, by format; and the spread of the loud low byte (A-law)."""
import sys, numpy as np; av = sys.argv[:]
sys.stdout, so = open("/dev/null", "w"), sys.stdout; import family as F; sys.stdout = so; g = np.random.default_rng(3); n = 20000; best = {}
def two(p):
    p = p-0; o = (0,)
    for z in range(4):
        s = p > 0; c = s[z:len(s)-4+z]; c = c[:len(c)//4*4].reshape(-1, 4); q = [np.mean(c[:, 0] == c[:, 1]), np.mean(c[:, 2] == c[:, 3]), np.mean(c[1:, 0] != c[:-1, 0]), np.mean(c[1:, 2] != c[:-1, 2]), np.mean(c[:, 0] == c[:, 2])]; sc = min(q[0], q[1], .99)/.99*min(q[2], q[3], .6)/.6*(1 if .35 <= q[4] <= .65 else .5); o = max(o, (sc, *q))
    return o
for lv in (1, 2, 4, 8, 15, 30, 60):
    for a, b in ((0, 0), (-.9, 0), (-1.4, .7), (-1.8, .9), (.8, .3)):
        x = g.normal(size=(n, 2)); x = x+a*np.roll(x, 1, 0)+b*np.roll(x, 2, 0); x = np.round(x/x.std(0)*lv); src = {"16 bit, two channels": x.astype("<i2").tobytes(), "16 bit, one channel": x[:, 0].astype("<i2").tobytes(), "8 bit signed, two channels": x.astype("i1").tobytes(), "8 bit unsigned, two channels": (np.clip(x, -127, 127)+128).astype("u1").tobytes()}
        for k, B in src.items():
            for nm in ("unsigned 8 bit", "VOX, high half first", "VOX, low half first", "IMA, high half first", "IMA, low half first"):
                best[nm, k] = max(best.get((nm, k), (0,)), two(F.pts(nm, np.frombuffer(B, "u1"))))
print("two independent pairs in 4 points (agree, agree, flip, flip, on one side)")
for (nm, k), b in sorted(best.items()): print("  %-21s %-29s %s  %s" % (nm, k, " ".join("%.2f" % v for v in b[1:]), "REACHES IT" if b[0] >= .999 else "refused"))
B = np.load(av[2])["b"]; key = np.load(av[3], allow_pickle=True).item(); print("loud low byte: share within 1/16 of full height of the middle (even: 0.0625)"); o = []
for q in sorted(key, key=lambda q: key[q]):
    b = B[q][:4996].reshape(-1, 4); s = b > 128; ag = [np.mean(s[:, a] == s[:, a+1]) if a < 3 else np.mean(s[:-1, 3] == s[1:, 0]) for a in range(4)]; fl = [np.mean(s[1:, a] != s[:-1, a]) for a in range(4)]; P = [a for a in range(4) if ag[a] > .99 and fl[a] > .3]
    if len(P) == 1: z = b[:, (P[0]+2) % 4]; o.append(np.mean(abs(z-128) < 8)); print("%r %.3f" % (key[q], o[-1]), end="  ")
x = F.alaw(np.arange(256).astype("u1")); print("\nmedian %.3f, highest %.3f of %d characters; A-law with even bytes: %.2f" % (np.median(o), max(o), len(o), np.mean(abs(x) < 1/16)))
