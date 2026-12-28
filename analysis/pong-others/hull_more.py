"""hull_more.py HULL_BYTES HULL_SECOND TUTORIAL_LEFT_PADDLE PATHLIST : test 5 of CHECKS.txt."""
import sys, numpy as np, scipy.fft as sf
argv = sys.argv[:]; sys.argv = ["x", argv[1]]; sys.path[:0] = ["analysis/pong-others", "analysis/hull-source"]
import lib, boxes as bx; from hull_in import like
rng = np.random.default_rng(5); c = "150399"; S = lib.noise(c); D = 218085; h = np.clip(np.round(np.load(argv[1])[:22079]), 0, 255).astype("u1"); T = lib.slots(c)
pub = set()
for f in open(argv[4]):
    f = f.rstrip()
    if "/pk/" in f or "/ay/" in f or f.endswith((".n", ".py", ".npy", ".log", ".txt", ".pkl")): continue
    try: r = lib.names(open(f, "rb").read(400000))
    except OSError: continue
    if r and r[2]: pub.update(w for w in r[1] if len(w) in (12, 13) and all(32 <= ord(x) < 127 for x in w))
print("5a")
for w in ("LPaddle_Speed", "LPaddle Speed", "LPaddleSpeed", "RPaddle_Speed"):
    q = sorted((float(lib.misfits(c, S, p, l, [w])[0]), p) for p, l, _ in T if l == len(w))
    p = q[0][1]; V = sorted(x for x in pub if len(x) == len(w)); v = lib.misfits(c, S, p, len(w), V); s = lib.misfits(c, S, p, len(w), ["".join(rng.permutation(list(w))) for _ in range(2000)])
    print("  %-14s best of %d places: byte %d, misfit %.1f (next place %.1f); public names that fit better there %d of %d (best %.1f); other orders %d of 2,000 (best %.1f)" % (w, len(q), p, q[0][0], q[1][0] if len(q) > 1 else 99, (v < q[0][0]).sum(), len(V), v.min(), (s < q[0][0]).sum(), s.min()))
print("5b"); x = open(argv[3], "rb").read(); HB = [b for b in bx.boxes(bx.hull_texts(), 22079)[:-1] if len(b[2]) >= 3]; FB = [b for b in bx.boxes(bx.file_texts(x), len(x)) if len(b[2]) >= 3]; n, pair, _ = bx.match(HB, FB); X = np.frombuffer(x, "u1"); y = lib.wave(h, c); tot = [0, 0]
for b, p in zip(HB, pair):
    if p is None: continue
    a, L = b[0], min(b[1], FB[p][1]); u = X[FB[p][0]:FB[p][0]+L]; dif = np.flatnonzero(abs(u.astype(int)-h[a:a+L]) > 8); z = h.copy(); z[a+dif] = u[dif]; yt = lib.wave(z, c); m = np.zeros(22079, bool)
    for k in dif: m[max(0, a+k-3):a+k+4] = True
    s = S[D:D+22079]; eh, et = (float(np.sqrt(((s-q)[m]**2).mean())) if m.any() else 0 for q in (y, yt)); ch, ct = ((float(np.corrcoef(s[m], q[m])[0, 1]) if m.sum() > 9 else 0) for q in (y, yt))
    print("  box at HULL byte %5d, length %4d: %3d bytes differ from the tutorial; misfit there: HULL's bytes %5.1f, the tutorial's %5.1f; likeness %.2f and %.2f%s" % (a, L, len(dif), eh, et, ch, ct, "" if len(dif) >= 5 else "  (too few)")); 
print("5c"); h2 = np.load(argv[2]); print("  values", h2.shape, "from %.0f to %.0f" % (np.percentile(h2, 1), np.percentile(h2, 99))); h2 = np.clip(np.round(h2), 0, 255).astype("u1")
for c2 in lib.CL:
    S2 = lib.noise(c2)
    for ph in ((0, 1) if lib.CL[c2][1] == "s16" else (0,)):
        y2 = lib.wave(h2, c2, ph); n = sf.next_fast_len(len(S2)+120, real=True); FS = sf.rfft(S2, n); a1 = np.r_[0, np.cumsum(S2)]; a2 = np.r_[0, np.cumsum(S2*S2)]; A = [a for a in range(0, len(y2)-119, 120) if y2[a:a+120].std() > 8]; M = np.array([like(S2, y2[a:a+120], n, FS, a1, a2) for a in A], "f4")
        N = M.shape[1]-A[-1]; med = np.median(np.array([M[i, a:a+N] for i, a in enumerate(A)]), 0); o = np.argsort(-med); far = [q for q in o if abs(q-o[0]) > 200][0]; print("  %s: %d rows, best distance %d with middle likeness %.3f, next %.3f" % (c2, len(A), o[0], med[o[0]], med[far]))
print("5d"); k0 = min(b[0] for b in FB); u = X[:k0]; first = D+HB[0][0]
for back in (200, 400, 800, 1600, 3200):
    q = lib.wave(X[k0-back-100:k0+100], c)[100:-100]; q = q[-120-0:] if back < 120 else q[:120]; s = S[first-back:first-back+120]; print("  120 bytes, %d before the first box: likeness of the tutorial's paddle with 150399 %.2f, of HULL %.2f" % (back, np.corrcoef(q, s)[0, 1], np.corrcoef(lib.wave(h, c)[max(0, HB[0][0]-back):][:120], s)[0, 1]))
