"""coordinator_check.py : written apart from the search. Do the two passages of RELOCK's sound without silences (restored-whole.mp3) come back at the distances the report names (7 to 78 s about 231 s later; 540 to 630 s about 557 s later), and by what steps does the distance jump inside them?
First version (1 s pieces laid on the whole sound, 24 December 2026): no return found. The report says that the distance jumps about every 0.14 s, so a long piece cannot match as one. This second version was written after that: pieces of 0.1 s.
1. Pieces of 0.1 s every 0.5 s, 150 to 2,000 Hz, best likeness within 1.5 s of the named distance; against the same pieces backwards, and against distances moved by 20, 40, 60, 80 s.
2. Pieces of 0.05 s every 0.03 s at 44,100 a second, best place within 40 ms of the last sure one. Jumps of 3 to 1,500 samples: a unit of which all are whole multiples, 10 to 20 samples; against as many random jumps."""
import subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt, oaconvolve
F = "analysis/relock-inside/restored-whole.mp3"; S = 44100
y = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",F,"-ac","1","-ar",str(S),"-f","f32le","-"],capture_output=True).stdout,"<f4").astype(float); y = sosfiltfilt(butter(4, (150, 2000), "band", fs=S, output="sos"), y)
def like(a, w): a = a-a.mean(); c = oaconvolve(w, a[::-1], "valid"); q = np.r_[0, np.cumsum(w**2)]; s = q[len(a):]-q[:-len(a)]; return c/np.sqrt(np.maximum(s, 1e-6)*(a**2).sum()+1e-12)
def best(t, D, m, w, back=False):
    i = int(t*S); j = i+int(D*S); a = y[i:i+m]; b = y[j-w:j+w+m]
    if len(b) < 2*w+m or a.std() < 1e-3: return np.nan, np.nan
    c = like(a[::-1] if back else a, b); k = int(c.argmax()); return c[k], j-w+k-i
g = np.arange(10, 20, .005); rng = np.random.default_rng(0)
def sharp(d): s = np.abs(np.exp(2j*np.pi*d[:, None]/g).mean(0)); return g[s.argmax()], s.max()
for t0, t1, D in ((7, 78, 231), (540, 630, 557)):
    ts = np.arange(t0, t1, .5); r = [np.array([best(t, d, int(.1*S), int(1.5*S), bk)[0] for t in ts]) for d, bk in [(D, False), (D, True)]+[(D+e, False) for e in (20, 40, 60, 80)]]
    print("%d to %d s, %d s later: likeness middle %.2f, over 0.8: %.0f%%; backwards %.2f, %.0f%%; other distances %s" % (t0, t1, D, np.nanmedian(r[0]), 100*np.nanmean(r[0]>.8), np.nanmedian(r[1]), 100*np.nanmean(r[1]>.8), " ".join("%.2f/%.0f%%" % (np.nanmedian(v), 100*np.nanmean(v>.8)) for v in r[2:])))
    L = []; cur = None
    for t in np.arange(t0, t1, .03):
        if cur is None: c, l = best(t, D, int(.1*S), int(1.5*S))
        else: c, l = best(t, cur/S, int(.05*S), int(.04*S))
        if c > .85: L.append(l); cur = l; miss = 0
        else:
            L.append(np.nan); miss = 0 if cur is None else miss+1
            if miss > 10: cur = None
    d = np.diff(np.array(L)); d = d[np.isfinite(d)]; same = np.mean(np.abs(d) <= 2); d = d[(abs(d) > 3) & (abs(d) < 1500)]
    if len(d) < 15: print("   too few jumps:", len(d)); continue
    u, s = sharp(d); n = max(sharp(rng.uniform(-1500, 1500, len(d)))[1] for _ in range(50))
    print("   followed %d of %d places; distance kept in %.0f%% of steps; %d jumps, unit %.3f samples = %.0f a second, sharpness %.2f; random jumps at most %.2f" % (np.isfinite(L).sum(), len(L), 100*same, len(d), u, S/u, s, n))
# 3. Added after part 2 gave a unit of 15.9 samples (one value of the file, 2,774 a second) where the report has 14.459: a piece laid one value off would give just that. So only jumps between two places where the distance stays within 2 samples for 3 steps or more.
print("only jumps between steady stretches")
for t0, t1, D in ((7, 78, 231), (540, 630, 557)):
    L = []; cur = None
    for t in np.arange(t0, t1, .02):
        c, l = best(t, D, int(.1*S), int(1.5*S)) if cur is None else best(t, cur/S, int(.04*S), int(.04*S))
        if c > .85: L.append((t, l)); cur = l; miss = 0
        elif cur is not None:
            miss += 1
            if miss > 15: cur = None
    P = []; run = [L[0]]
    for q in L[1:]+[(1e9, 1e9)]:
        if abs(q[1]-run[-1][1]) <= 2 and q[0]-run[-1][0] < .05: run.append(q)
        else:
            if len(run) >= 3: P.append((run[0][0], run[-1][0], np.mean([v[1] for v in run])))
            run = [q]
    d = np.array([b[2]-a[2] for a, b in zip(P, P[1:]) if b[0]-a[1] < .2]); d = d[(abs(d) > 3) & (abs(d) < 1500)]; st = np.array([b[0]-a[0] for a, b in zip(P, P[1:]) if b[0]-a[1] < .1])
    if len(d) < 15: print("  %d to %d s: too few: %d" % (t0, t1, len(d))); continue
    u, s = sharp(d); n = max(sharp(rng.uniform(-1500, 1500, len(d)))[1] for _ in range(50)); at = lambda v: np.abs(np.exp(2j*np.pi*d/v).mean())
    print("  %d to %d s: %d steady stretches, middle time between their starts %.3f s; %d jumps, unit %.3f samples = %.0f a second, sharpness %.2f; at 14.459: %.2f, at 15.90: %.2f; random at most %.2f" % (t0, t1, len(P), np.median(st), len(d), u, S/u, s, at(14.459), at(15.90), n))
