"""clock.py: A (edge), B (clock) and the controls of CHECKS.txt.  nice PYTHON -B clock.py > clock.txt"""
import sys, tempfile, zlib; from lib import *
rng = np.random.default_rng(5); FR = np.geomspace(50, 15000, 1601); FC = np.sqrt(FR[1:]*FR[:-1])
def pspec(ps, n=1 << 14):
    s = 0; c = 0; w = np.hanning(n)
    for p in ps:
        for a in range(0, max(1, len(p)-n+1), n//2): b = p[a:a+n]; b = np.pad(b, (0, n-len(b))); s = s+np.abs(sf.rfft((b-b.mean())*w))**2; c += 1
    return s/c/(w**2).sum()
def edge(ps):
    S = pspec(ps); f = np.arange(len(S))*R/(1 << 14); db = 10*np.log10(np.interp(FC, f, uniform_filter1d(S, 3))+1e-16); best = (0, 0.)
    for k in np.flatnonzero((FC > 500) & (FC < 12000)):
        x = FC[k]; m = lambda a, b: np.median(db[(FC > x*a) & (FC < x*b)]); d = m(1/1.12, 1/1.025)-max(m(1.025, 1.12), m(1.12, min(2, 15000/x))); best = max(best, (float(d), float(x)))
    return best
def waves(p):
    n = len(p); F = sf.rfft(p-p.mean()); q = np.abs(F)**2; f = np.arange(len(F))*R/n; c = np.r_[0, np.cumsum(q)]; k = np.arange(len(q)); h = np.maximum(30, f*.03*n/R).astype(int); a = np.maximum(k-h, 0); b = np.minimum(k+h, len(q)); m = (c[b]-c[a])/(b-a)
    W = F/np.sqrt(m+c[-1]/len(q)*1e-9+1e-14); W[(f < 20) | (f > 14000)] = 0; up = lambda Z: sf.irfft(np.pad(Z, (0, n+1-len(Z))), 2*n); y = up(W); y = np.clip(y/(y.std()+1e-15), -6, 6)**2
    z = up(F); z = np.clip(z/z.std(), -4, 4)**4; d = np.diff(up(F), append=0); d = np.minimum((d/d.std())**2, 36); return y, z, d
def lines(ps, N=1 << 22):
    """three line spectra on one grid of R*2/N Hz; pieces are added with zeros behind them, so short pieces give wide lines"""
    S = [0, 0, 0]; big = max(len(p) for p in ps); step = max(1, int(N/(2*big)/2)); i0, i1 = int(500*N/(2*R)), int(12000*N/(2*R))
    for p in ps:
        for j, y in enumerate(waves(p)): Y = np.abs(sf.rfft(y-y.mean(), N)[i0:i1:step])**2; S[j] = S[j]+Y/np.median(Y)
    f = np.arange(i0, i1, step)*2*R/N; return f, [s/median_filter(s, 301, mode="nearest") for s in S]
def report(name, ps, true=None):
    f, L = lines(ps); e = edge(ps); o = [f"{name:44s} edge {e[0]:4.0f} dB at {e[1]:6.0f}"]; hit = ""; tops = []
    for n, l in zip(("b1", "b2", "b3"), L):
        i = int(np.argmax(l)); far = np.abs(f-f[i]) > max(4, 3*R/max(map(len, ps)))
        for q in (2, 3, 4, .5, 1/3, .25, 1.5, 2/3, .75, 1.25, .2, .4, .6, .8, 1.2, 1.4, 1.6, 1.8, 5, .125, .375, .625, .875): far &= np.abs(f-q*f[i]) > 4*max(1, q)
        nx = l[far].max(); near = np.abs(f-5000) < 200; at = l[np.abs(f-5000) <= max(.6, .7*R/max(map(len, ps)))].max(); share = (l[near] >= at).mean()
        o.append(f"{n} {f[i]:8.2f} x{l[i]:6.0f} (next {nx:4.0f}){'*' if l[i] >= 3*nx else ' '} 5000: x{at:5.1f} top {100*share:4.1f}%"); tops.append((f[i], l[i] >= 3*nx))
        if true and l[i] >= 3*nx and min(abs(f[i]/true-q) for q in (1, 2, 3, .5, 1.5, .25, .75, .125, .375, .625, .2, .4, .6, .8)) < .001: hit = "FOUND"
    print(" | ".join(o), "|", hit if true else "", flush=True); return hit, tops
def aac(x, k="64k"):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-c:a", "aac", "-b:a", k, d+"/a.m4a"], input=x.astype("<f4").tobytes(), check=True); y = load(d+"/a.m4a", ch=1)[0]
    return y[:len(x)]
def held(v, r, n): return v[np.minimum((np.arange(n)/R*r).astype(int), len(v)-1)]
def band(v, r, n): m = int(np.ceil(n/R*r)); V = sf.rfft(v[:m]); V[int(len(V)*.95):] = 0; return sf.irfft(np.pad(V, (0, max(0, n//2+1-len(V))))[:n//2+1], n)*n/m
def low(x, f): F = sf.rfft(x); F[int(f*len(x)/R):] = 0; return sf.irfft(F, len(x))
if __name__ == "__main__":
    a = load(WAV); d = a[1]-a[0]/G; raw = a[0]-a[1]; sl = lambda x, S: [x[int(p*R):int(q*R)] for p, q in S]
    W, W0 = sl(d, ON), sl(d, OFF); t = load(T5).mean(0); t = t[int(.1*R):int(21*R)]; D = [cut(k) for r in RUNS for k in r]
    print("== the recording"); report("W  BRINE 0 WAV, recording alone, 5.7 s", W); report("W0 the same subtraction, hiss only", W0); report("T  574016, 20.9 s", [t]); report("D  DEPTH, 28 cuts", D)
    print("== the lead's finding: plain left minus right"); report("L-R at the three places", sl(raw, ON)); report("L-R, hiss only", sl(raw, OFF)); report("left side, hiss only (known yes)", sl(a[0], OFF), 5000)
    f = np.arange(8193)*R/16384; A, B = pspec(W), pspec(W0); rec = [pspec([t]), pspec(D)]; db = lambda S, u, v: 10*np.log10(S[(f >= u) & (f < v)].mean()+1e-20); print("== level per Hz, dB: W, W0, T, D"); print("   W0's four parts of 0.38 s at 2,600 to 5,000:", [round(db(pspec([x]), 2600, 5000), 1) for x in np.array_split(W0[0], 4)])
    for u, v in ((40, 100), (100, 200), (200, 400), (400, 800), (800, 1200), (1200, 1600), (1600, 2000), (2000, 2400), (2600, 3500), (3500, 5000), (5000, 8000), (8000, 12000), (12000, 16000)): print(f"{u:6d}-{v:5d}  " + "  ".join(f"{db(S, u, v):7.1f}" for S in [A, B]+rec))
    print("== known played files, at 5.7 s (three places) and 20.9 s")
    q = [("BRINE 0 WAV left", WAV, 0, 40., 5000), ("HARVEST", next((P/"one-offs/second-channel").glob("♐HARVEST-*.webm")), 0, 3000., 5000), ("LOCK left", next((P/"one-offs/first-channel").glob("♐LOCK-*.mkv")), 0, 600., 1500), ("LOCK right", next((P/"one-offs/first-channel").glob("♐LOCK-*.mkv")), 1, 600., 650), ("CULLET", P/"one-offs/ot-channel/♐♐CULLET.mp4", 0, 3000., 300)]
    for n, p, c, s, r in q:
        x = load(p, s, 60)[c]; report(n+", 5.7 s", sl(x, [(1, 2.55), (20, 21.55), (40, 42.6)]), r); report(n+", 20.9 s", [x[R:R+len(t)]], r)
    print("== OURS: files made for this test, T's length, AAC at 64 kbit"); prog = np.frombuffer(open("/usr/bin/bash", "rb").read()[200000:600000], "u1")/128.-1; hits = {}
    for r in (1000, 2205, 3000, 5000, 8000):
        m = int(len(t)/R*r)+2; own = sf.irfft(sf.rfft(t)[:m//2+1], m)*m/len(t); own = np.round(own/np.abs(own).max()*127)/128
        for kind, v in (("574016 as 8-bit values", own), ("program bytes", prog[:m])):
            for how in (held, band): h, _ = report(f"OURS {kind}, {r}, {how.__name__}", [aac(.7*how(v, r, len(t)))], r); hits.setdefault((kind, how.__name__), []).append(bool(h))
    print("found:", {k: f"{sum(v)} of {len(v)}" for k, v in hits.items()}, "together", sum(map(sum, hits.values())), "of 20")
    print("== real voice (the reading of A to Z and 0 to 9)"); v = load(P/"analysis/voice-page/full-reading.mp3", ch=1)[0]
    for k in range(4):
        x = v[int(k*15*R):][:len(t)//2]; x = x[:len(x)//2*2]; report(f"voice {k+1} as it is", [x]); n = len(x); report(f"OURS voice {k+1} slowed twice", [sf.irfft(np.pad(sf.rfft(x), (0, n+1-(n//2+1))), 2*n)]); report(f"OURS voice {k+1} low-passed at 2,500", [low(x, 2500)])
