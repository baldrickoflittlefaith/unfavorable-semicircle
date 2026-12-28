"""match_candidate.py FILE [POINTS.tsv] : does HOLDOUT come from this file? The file is only read as bytes and never run.
HOLDOUT's points (points.tsv, one number a byte, wrong by about 10 units) are laid in rows of 120, one each 60, on every place of the file, read as signed bytes. SCORE: share of the rows that reach a likeness of 0.85 at ONE distance. Identified: 60 % or more, control (rows backwards) under 10 %. All Unreal Blueprints share a stretch of about 1,400 bytes and score up to 20 %."""
import sys, os, collections, numpy as np, scipy.fft as sf
def rows(P): return [(a, P[a:a+120]) for a in range(0, len(P)-120, 60) if np.isfinite(P[a:a+120]).sum() >= 100 and np.nanstd(P[a:a+120]) > 15]
def score(x, R):
    n = sf.next_fast_len(len(x)+240, real=True); Fx = sf.rfft(x, n); F2 = sf.rfft(x*x, n); hit = collections.defaultdict(list); top = []
    for a, p in R:
        ok = np.isfinite(p); m = ok.sum(); q = np.where(ok, p-p[ok].mean(), 0); q /= np.sqrt((q**2).sum()); c = lambda F, k: sf.irfft(F*sf.rfft(k, n).conj(), n)[:len(x)-119]
        s1 = c(Fx, ok*1.); r = c(Fx, q)/np.sqrt(np.maximum(c(F2, ok*1.)-s1*s1/m, 200.*m)); top.append(r.max())
        for b in np.flatnonzero(r >= .85): hit[int(b)-a].append(a)
    if not hit: return 0, 0, 0, max(top)
    d = max(hit, key=lambda d: len(hit[d])); return len(hit[d]), d, hit[d][0], max(top)
if __name__ == "__main__":
    f = sys.argv[1]; T = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "points.tsv"); P = np.array([float(l.split("\t")[1]) for l in open(T) if l[0].isdigit()]); x = np.fromfile(f, "i1").astype(float)
    if len(x) < 200: sys.exit("file too short")
    R = rows(P); s = score(x, R); c = score(x, [(a, p[::-1]) for a, p in R]); print("SCORE %.0f %% (%d of %d rows at one distance; first point of the sound at byte %d); control %.0f %%; highest likeness %.2f, control %.2f: %s" % (100*s[0]/len(R), s[0], len(R), s[1], 100*c[0]/len(R), s[3], c[3], "IDENTIFIED" if s[0] >= .6*len(R) and c[0] < .1*len(R) else "same kind of file (Blueprint), not this one" if s[0] >= .05*len(R) and s[0] > 3*c[0] else "no"))
