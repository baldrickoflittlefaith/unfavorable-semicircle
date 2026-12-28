"""Test 1. PY -B wave.py B_NAME A_NAMES(+ joined) LO HI [every=N]    e.g. wave.py "SNB 2" CRIMP 0.125 64
Every piece of B against all the sounding parts of A at every speed. Writes WORK/wave-B-A.npz and prints the best pieces. every=N: a piece every N seconds only. late: only from 2:20 on."""
from common import *; import time
bn, an = (sys.argv+["", ""])[1:3]; every = next((float(a[6:]) for a in sys.argv if a.startswith("every=")), 0)
def slowside(an, secs):
    o, mp, t = [], [], 0.
    for n in an.split("+"):
        x, m = sounding(read(n, 0, 400), most=secs-t if secs else None); o.append(x); mp += [(a+sum(len(z) for z in o[:-1])/SR, n, b, l) for a, b, l in m]; t += sum(l for *_, l in m)
        if secs and t >= secs-.2: break
    return np.concatenate(o), mp
crimp = sum(l for *_, l in sounding(read("CRIMP"))[1])
if __name__ == "__main__":
    lo, hi = float(sys.argv[3]), float(sys.argv[4])
    B = read(bn); A, mp = slowside(an, None if an == "CRIMP" else crimp); print(bn, "with", an, "%.1f s of sound" % sum(m[3] for m in mp), flush=True)
    end = len(B)/SR-1.6; ts = np.arange(140, end, .25) if "late" in sys.argv else np.arange(.2, end, every) if every else np.r_[np.arange(.2, 140, 1.), np.arange(140, end, .25)]
    ts = np.array([t for t in ts if B[int(t*SR):int((t+.25)*SR)].std(0).max() > 1e-3]); w = Wave(B, A, ts); qs = w.speeds(lo, hi); R = []; t0 = time.time()
    for i, q in enumerate(qs):
        r = w.run(q); R.append(r if r is not None else np.zeros((len(w.ts), 5), np.float32))
        if i % 300 == 0: print("  speed %.3f (%d of %d), %.0f s" % (q, i, len(qs), time.time()-t0), flush=True)
    R = np.array(R, np.float32); np.savez(f"{W}/wave-{bn}-{an}.npz".replace(" ", ""), R=R, qs=qs, ts=np.array(w.ts), mp=np.array([str(m) for m in mp])); s = abs(R[:, :, 0])
    print("best score of each piece, over all speeds: middle %.3f, highest %.3f" % (np.median(s.max(0)), s.max())); at = lambda t: next((f"{n} {t-a+b:.3f}" for a, n, b, l in mp[::-1] if t >= a), "?")
    for i in np.argsort(-s.max(0))[:25]: j = s[:, i].argmax(); c, t = w.ts[i]; print("   %s %7.2f s %s  %.3f at %.3f times slower, in %s %s%s; loudness %.3f" % (bn, t, "LR"[int(c)], s[j, i], qs[j], at(R[j, i, 1]), "LR"[int(R[j, i, 2])], " backwards" if R[j, i, 3] else "", R[j, i, 4]))
