"""bytes.py PATHLIST OUT.tsv : test 3 of CHECKS.txt."""
import sys, os, collections, numpy as np, scipy.fft as sf
sys.path.insert(0, "analysis/pong-others"); import lib; from hull_in import like
L = [l.rstrip() for l in open(sys.argv[1])]; ay = [f for f in L if "/hull-source/ay/" in f and os.path.getsize(f) > 9000]; pk = [f for f in L if "/hull-source/pk/" in f and os.path.getsize(f) > 9000]; rest = [f for f in L if "/hull-source/" not in f and not f.endswith((".n", ".py", ".npy", ".log", ".txt", ".pkl"))]; np.random.default_rng(1).shuffle(rest); C = []; mk = {}
for f in rest:
    try: r = lib.names(open(f, "rb").read(400000))
    except OSError: continue
    if r and r[0] == 434 and r[2] and "EdGraphPin" in r[1] and len(r[1]) > 90: C.append(f)
    if len(C) == 150: break
out = open(sys.argv[2], "w")
for c in lib.CL:
    S = lib.noise(c); T = lib.slots(c); e = lib.CL[c][1]; ch = lib.CL[c][2]; W = 120; K = []
    for i in range(len(T)-14):
        b = []
        for p, l, w in T[i:i+14]:
            if not w: break
            b += [l+1, 0, 0, 0]+list(w.encode())+[0]
        p = T[i][0]; ph = p % 2 if e == "s16" else 0
        if len(b) < W*(2 if e == "s16" else 1)+12: continue
        if e == "s16" or ch == 2: b = [0]*(p % 2)+b; p -= p % 2
        y = lib.wave(np.array(b, "u1"), c); q = p//(2 if e == "s16" else 1); K.append(np.corrcoef(y[4:4+W], S[q+4:q+4+W])[0, 1])
    lim = float(np.percentile(K, 10)); A = [a for a in np.linspace(0, len(S)-W-1, 200).astype(int)//ch*ch if S[a:a+W].std() > np.median(np.abs(S))*.2]; R = []; A = np.array(A); N = 4096; Q = np.array([(S[a:a+W]-S[a:a+W].mean())/np.sqrt(((S[a:a+W]-S[a:a+W].mean())**2).sum()) for a in A], 'f4'); Q = sf.rfft(Q, N, axis=1).conj()
    for g, F in (("tutorial", ay), ("other pong", pk), ("control", C)):
        for f in F:
            b = np.fromfile(f, "u1"); best = (0, 0, 0, 0)
            for ph in ((0, 1) if e == "s16" or ch == 2 else (0,)):
                x = lib.wave(b, c, ph)
                if len(x) < W+10 or len(x) > 3e6: continue
                hit = collections.Counter(); got = np.zeros(len(A), bool); x = x.astype("f4"); c1 = np.r_[0, np.cumsum(x, dtype=float)]; c2 = np.r_[0, np.cumsum(x*x, dtype=float)]; v = 1/np.sqrt(np.maximum((c2[W:]-c2[:-W])-(c1[W:]-c1[:-W])**2/W, 30.*W))
                for z in range(0, len(x)-W+1, N-W):                                          # pieces of N values, one after another
                    s_ = x[z:z+N]; r = sf.irfft(sf.rfft(s_, N)*Q, N, axis=1)[:, :max(0, len(s_)-W+1)][:, :N-W]*v[z:z+min(N-W, max(0, len(s_)-W+1))]
                    for i, k in zip(*np.nonzero(r >= lim)):
                        if (z+k) % ch == 0: got[i] = True; hit[int(z+k)-int(A[i])] += 1
                a_ = got.sum()
                m = hit.most_common(1)[0] if hit else (0, 0); best = max(best, (a_/len(A), m[1]/len(A), m[0], ph))
            R.append((g, best, os.path.basename(f)[9:] if g == "tutorial" else "/".join(f.split("/")[-2:]), len(b)))
            out.write("%s\t%s\t%.3f\t%.3f\t%d\t%d\t%s\n" % (c, g, best[0], best[1], best[2], len(b), R[-1][2])); out.flush()
    print("%s: limit %.3f (middle of known text %.3f, %d pieces), %d rows" % (c, lim, np.median(K), len(K), len(A)))
    for g in ("tutorial", "other pong", "control"):
        q = sorted([r for r in R if r[0] == g], key=lambda r: -r[1][0])[:4]; print("   %-10s %s" % (g, "; ".join("%s any %.0f %%, one distance %.1f %%" % (r[2][-40:], 100*r[1][0], 100*r[1][1]) for r in q)), "| highest at one distance %.1f %%" % (100*max(r[1][1] for r in R if r[0] == g)))
    sys.stdout.flush()
