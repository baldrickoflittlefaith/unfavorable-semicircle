"""others.py : test 6b of CHECKS.txt. HOLDOUT's points (analysis/holdout-source/points.tsv, signed) on 150399 and 809259, rows of 120, one each 60; control backwards."""
import sys, collections, numpy as np, scipy.fft as sf
sys.path.insert(0, "analysis/pong-others"); import lib; from hull_in import rows_on
P = np.array([float(l.split("\t")[1]) for l in open("analysis/holdout-source/points.tsv") if l[0].isdigit()]); ok = np.isfinite(P); b = np.clip(np.round(np.where(ok, P, 0)), -128, 127).astype(int) % 256
runs = [(i, i+120) for i in range(0, len(P)-120, 60) if ok[i:i+120].all()]; print("whole rows of HOLDOUT:", len(runs))
for c in ("150399", "809259"):
    S = lib.noise(c); e = lib.CL[c][1]
    for nm, q in (("forwards", b), ("backwards", b[::-1])):
        n = sf.next_fast_len(len(S)+120, real=True); FS = sf.rfft(S, n); c1 = np.r_[0, np.cumsum(S)]; c2 = np.r_[0, np.cumsum(S*S)]; hit = collections.Counter(); anyw = 0; from hull_in import like
        y = lib.wave(q, c); k_ = runs if nm == "forwards" else [(len(P)-z, len(P)-a) for a, z in runs]; top = []
        for a, z in k_:
            r = like(S, y[a:z], n, FS, c1, c2); k = np.flatnonzero(r >= {"150399": .85, "809259": .75}[c]); anyw += len(k) > 0; top.append(r.max())
            for d in k: hit[int(d)-a] += 1
        m = hit.most_common(1)[0] if hit else (0, 0); print("  %s %-9s one distance %.1f %%, any place %.1f %%, middle of the best likeness %.2f" % (c, nm, 100*m[1]/len(k_), 100*anyw/len(k_), np.median(top)))
