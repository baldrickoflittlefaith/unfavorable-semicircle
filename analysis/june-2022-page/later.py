"""D2 and the two descriptions of ADDED LATER (1) in CHECKS.txt.   nice python3 -I later.py PROJECT GOLDEN.npy DUAL.npy LOCK.npy"""
import sys, contextlib, io, os, numpy as np
src = open(os.path.join(sys.argv[1], "analysis/june-2022-page/measure.py")).read()
with contextlib.redirect_stdout(io.StringIO()): exec(src)
print("D2. DIFFERENT IN-BETWEEN COLOURS, GREYS LEFT OUT, EACH COUNTED ONCE")
def once(name, x):
    x = x.reshape(-1, 3); q = np.unique(x[mid(x) & (np.ptp(x, 1) > 0)], axis=0); s = [can[key(np.clip(q.astype(int) + rng.integers(-3, 4, q.shape), 0, 255).astype(np.uint8))].mean() for _ in range(20)]
    print("  %-40s %5d colours, storable %.3f | moved at random %.3f (%.3f to %.3f)" % (name, len(q), can[key(q)].mean(), np.mean(s), min(s), max(s)))
sc = np.zeros(N * N, bool); sc[h] = 1; sc = sc.reshape(N, N)
once("GOLDEN posted, whole", P); once("GOLDEN posted, DUAL rectangle", P[rect]); once("GOLDEN posted, scattered DUAL pixels", P[sc]); once("GOLDEN posted, everything else", P[~rect & ~sc]); once("control: our PNG of the video", mine); once("LOCK posted", L)
print("greys that a video can store: %d of 256" % sum(can[key(np.array([[j, j, j]], np.uint8))][0] for j in range(256)))
e = A - T; print("\nRECTANGLE, posted minus DUAL as stored: mean Y %.3f U %.3f V %.3f | spread %.3f %.3f %.3f | largest %.2f %.2f %.2f" % (*e.mean((0, 1)), *e.std((0, 1)), *np.abs(e).max((0, 1))))
e = G - T; print("GOLDEN's video minus DUAL:              mean Y %.3f U %.3f V %.3f | spread %.3f %.3f %.3f | largest %.2f %.2f %.2f" % (*e.mean((0, 1)), *e.std((0, 1)), *np.abs(e).max((0, 1))))
print("mean difference from GOLDEN's own video: posted %.3f, DUAL's video %.3f" % (dif(A, G), dif(T, G)))
lv = np.load(fl).astype(float); li = np.floor(np.arange(len(lv)) * 19 / 15 + .35).astype(int); e = fwd(L.reshape(-1, 3)[li]) - lv; print("for comparison LOCK, posted minus its video: mean Y %.3f U %.3f V %.3f | spread %.3f %.3f %.3f" % (*e.mean(0), *e.std(0)))
Z = fwd(np.asarray(Image.open(R + "/analysis/forgery-test/OUR-RECONSTRUCTION-golden-not-original.png").convert("RGB"))[64:]); print("\nADDED LATER (2): our own fake of GOLDEN against DUAL: rectangle %.3f, scattered pixels %.3f" % (dif(Z[rr, cc], T), dif(Z.reshape(-1, 3)[h], Th)))
