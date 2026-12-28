"""minus.py OUTDIR: test 1. One playing of a passage minus the other. Run from the project folder. Marks in CHECKS.txt."""
import os; os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, subprocess, pathlib, glob, json, numpy as np, resource
from scipy.signal import stft, correlate
resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
SR = 8000; O = pathlib.Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True)
F1, F2 = "one-offs/second-channel/", "archive-org/unfavorablesemicircle_201912/youtube2/"
T3 = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/"
def path(p):
    q = [f for d in (F1, F2, "one-offs/ot-channel/", "stabilitory-newing-BELT/", "one-offs/stabilitory-newing/", T3, "") for f in sorted(glob.glob(d+p))]
    if not q: raise SystemExit("not held: "+p)
    return q[0]
def load(p, ch, t0, du):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t0), "-t", str(du), "-i", path(p), "-map", "0:a:0", "-af", "pan=mono|c0=c%d" % ch, "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, "<f4").astype(np.float32)
def spec(x): return stft(x, SR, "hann", 744, 744-186, boundary=None, padded=False)[2]
K = slice(3, int(3400*744/SR)+1); V = int(300*744/SR)-3   # all from 32 Hz; the voice band begins at row V
def rest(a, b, D):
    """a: 10 s; b: the other playing with 0.05 s more on both sides. Gives rest and sound per frame."""
    m = 400; c = correlate(b, a, "valid", "fft"); q = np.r_[0, np.cumsum(b.astype(float)**2)]; e = np.sqrt(np.maximum(q[len(a):]-q[:-len(a)], 0))+1e-6; i = int(np.argmax(np.abs(c)/e)); b = b[i:i+len(a)]
    A, B = spec(a)[K], spec(b)[K]; pw = lambda Z: np.abs(Z)**2; q = np.ones(A.shape[1], bool)
    for _ in range(4):
        H = (A[:, q]*B[:, q].conj()).sum(1)/(pw(B[:, q]).sum(1)+1e-12); R = A-H[:, None]*B; rv = pw(R)[V:].sum(0); q = rv <= np.quantile(rv, .67)
    return rv, np.minimum(pw(A)[V:].sum(0), pw(H[:, None]*B)[V:].sum(0)), (pw(A)[:, q].sum(), pw(R)[:, q].sum()), i-m
def run(a, b, plant=None):
    """a and b already lined up to 50 ms, b with 400 samples more in front and behind"""
    P = 10*SR; r = []; s = []; cov = []; sh = []
    for k in range(len(a)//P):
        x = a[k*P:(k+1)*P]; y = b[k*P:(k+1)*P+800]
        if len(y) < P+800 or x.std() < 1e-4 or y.std() < 1e-4: R = S = np.full(427, np.nan); c = 0.; i = 0
        else: R, S, A, i = rest(x, y, 0); c = 10*np.log10(A[1]/A[0]+1e-12)
        r.append(np.resize(R, 427)); s.append(np.resize(S, 427)); cov.append(c); sh.append(i)
    return np.array(r), np.array(s), np.array(cov), sh
def events(r, s, cov):
    lev = 10*np.log10(r+1e-20); out = []
    for k in range(len(r)):
        if cov[k] > -10 or not np.isfinite(r[k]).all(): continue
        near = [j for j in range(max(0, k-3), min(len(r), k+4)) if cov[j] <= -10]; base = 10*np.log10(np.maximum(np.median(r[near]), np.median(r[near]/(s[near]+1e-20))*s[k])+1e-20); up = lev[k]-base; hot = (up > 8) & (lev[k] > -60)
        hot = hot | (np.r_[False, hot[:-1]] & np.r_[hot[1:], False]); j = 0
        while j < len(hot):
            if hot[j]:
                e = j
                while e < len(hot) and hot[e]: e += 1
                if (e-j)*186/SR >= .2: out.append((k*10+j*186/SR, (e-j)*186/SR, float(up[j:e].max()), float(lev[k][j:e].max())))
                j = e
            else: j += 1
    return out
PAIRS = [  # name, a, side, from, length, b, side, from (None: is looked for)
 ("CONTROL MAX TEND - FOND 0 right", "*MAX_TEND*", 0, .1, 1600, "FOND 0*.webm", 1, .1),
 ("FOND 0 left, turns 1-2", "FOND 0*.webm", 0, 1, 1370, "FOND 0*.webm", 0, 1+258.195793),
 ("FOND 0 left, turns 1-3", "FOND 0*.webm", 0, 1, 1110, "FOND 0*.webm", 0, 1+2*258.195793),
 ("HOLDOUT, 705 s", "HOLDOUT*", 0, 491, 2140, "HOLDOUT*", 0, 491+705.097982),
 ("HOLDOUT - RESET", "HOLDOUT*", 0, 200, 5000, "RESET*", 0, None),
 ("PORT left, 715 s", "*PORT*", 0, 1, 1300, "*PORT*", 0, 1+715.3536508),
 ("PORT right, 715 s", "*PORT*", 1, 1, 1300, "*PORT*", 1, 1+715.3536508),
 ("PORT left, 1st and 3rd", "*PORT*", 0, 1, 650, "*PORT*", 0, 1+715.3536508+656.9056),
 ("GOLDEN, 6361 s", "*GOLDEN*", 0, 7275, 7800, "*GOLDEN*", 0, 7275+6361.3611985),
 ("GOLDEN, 4274 s", "*GOLDEN*", 0, 2991, 2450, "*GOLDEN*", 0, 2991+4273.5295994),
 ("JALVINSACH, 3610 s", "*JALVINSACH*", 0, 91, 3500, "*JALVINSACH*", 0, 91+3609.5226388),
 ("LOCUS 2, 660 s", "*LOCUS 2-*", 0, 130, 3200, "*LOCUS 2-*", 0, 130+660.133333),
 ("SLIM 0 left, 121.6 s", "*SLIM 0*", 0, 1, 590, "*SLIM 0*", 0, 122.6),
 ("SLIM 1 left, 30.4 s", "*SLIM 1*", 0, 1, 340, "*SLIM 1*", 0, 31.4),
 ("RATE left, 17.6 s", "RATE.webm", 0, 26, 140, "RATE.webm", 0, 26+17.6048485),
 ("BELT 1 left, 121.8 s", "*BELT 1.*", 0, 12, 50, "*BELT 1.*", 0, 12+121.8397673),
 ("BELT 1 left, 164.2 s", "*BELT 1.*", 0, 1, 50, "*BELT 1.*", 0, 1+164.2270044),
 ("BELT 16 left, 33.1 s", "*BELT 16*", 0, 50, 140, "*BELT 16*", 0, 50+33.0650696),
 ("DUAL 0, 970 s", "*DUAL 0*", 0, 82, 1360, "*DUAL 0*", 0, 82+970.2930177),
 ("DUAL 0, 544 s", "*DUAL 0*", 0, 335, 1400, "*DUAL 0*", 0, 335+544.0783845),
 ("SLIM 3 left - HARVEST", "*SLIM 3*", 0, 376, 215, "*HARVEST*", 0, None),
 ("ROOT - LOCUS 12", "*ROOT*", 0, 1, 7000, "*LOCUS 12*", 0, None)]
def pair(n, pa, ca, ta, du, pb, cb, tb):
    a = load(pa, ca, ta, du)
    if tb is None:
        lo, hi = (24260, 24560) if "HARVEST" in pb else (0, 5705) if "RESET" in pb else (0, 27000); y = load(pb, cb, lo, hi-lo); x = a[100*SR:110*SR]; best = (0, 0)
        for q in range(0, len(y)-len(x), 600*SR):
            z = y[q:q+610*SR]
            if len(z) < len(x): break
            c = correlate(z, x, "valid", "fft"); u = np.r_[0, np.cumsum(z.astype(float)**2)]; e = np.sqrt(np.maximum(u[len(x):]-u[:-len(x)], 1e-6))*np.sqrt((x**2).sum()); j = int(np.argmax(np.abs(c)/e)); v = float(abs(c[j])/e[j])
            if v > best[0]: best = (v, lo+(q+j)/SR-100)
        tb = best[1]; print("  found at %.4f s, likeness %.3f" % (tb, best[0]), flush=True)
        if best[0] < .5: return None
        if tb < 0: a = a[int(-tb*SR)+800:]; ta += -tb+.1; tb = .1
    b = load(pb, cb, tb-.05, du+.2); n2 = min(len(a), len(b)-800); return a[:n2], b, ta, tb
def letters():
    out = []
    for f in sorted(glob.glob("archive-org/first-channel-clips/**/*.mp4", recursive=True))[::997][:40]:
        x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-af", "pan=mono|c0=c0", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, "<f4")
        if len(x) < SR or np.abs(x).max() < .05: continue
        e = np.convolve(x**2, np.ones(400)/400, "same"); i = np.flatnonzero(e > e.max()*.02); y = x[i[0]:i[-1]+1]
        if .25*SR < len(y) < 1.5*SR: out.append(y.astype(np.float32))
        if len(out) == 10: break
    return out
def band(x):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); X[(f < 30) | (f > 3400)] = 0; return np.fft.irfft(X, len(x))
if __name__ == "__main__":
    rng = np.random.default_rng(9); L = letters(); print("letters for the plants:", len(L), flush=True); only = sys.argv[2] if len(sys.argv) > 2 else ""
    for P in PAIRS:
        if only not in P[0]: continue
        print("\n## "+P[0], flush=True)
        try: z = pair(*P)
        except SystemExit as e: print("  ", e); continue
        if z is None: print("  not lined up"); continue
        a, b, ta, tb = z; r, s, cov, sh = run(a, b); ev = events(r, s, cov); ok = [k for k in range(len(cov)) if cov[k] <= -10]
        print("  pieces %d, covered %d; rest under the sound, middle %.1f dB" % (len(cov), len(ok), np.median(cov[ok]) if ok else 0), "events", len(ev), flush=True)
        for t, d, g, l in ev[:60]: print("   %9.2f s (other playing %9.2f)  %.2f s  +%.1f dB  %.0f dBFS" % (ta+t, tb+t, d, g, l))
        json.dump(dict(name=P[0], ta=ta, tb=tb, cov=cov.tolist(), ev=ev), open(O/(P[0].replace(" ", "_").replace("/", "")+".json"), "w"))
        if not ok or not L: continue
        got = []
        for db in (0, -10, -20, -30, -40):
            h = 0
            for q in range(20):
                k = int(rng.choice(ok)); w = L[q % len(L)]; j = int(rng.integers(SR//2, 10*SR-len(w)-SR//2)); x = a[k*10*SR:(k+1)*10*SR].copy(); g = band(x).std()/band(w).std()*10**(db/20)
                x[j:j+len(w)] += g*w; lo = max(0, k-3); hi = min(len(r), k+4); R, S, A, i = rest(x, b[k*10*SR:(k+1)*10*SR+800], 0); r2, s2, c2 = r[lo:hi].copy(), s[lo:hi].copy(), cov[lo:hi].copy(); r2[k-lo] = np.resize(R, 427); s2[k-lo] = np.resize(S, 427); c2[k-lo] = -99
                h += any(abs(t-((k-lo)*10+j/SR+len(w)/SR/2)) < len(w)/SR+.3 and not any(abs(t+lo*10-u[0]) < .1 and abs(d-u[1]) < .05 for u in ev) for t, d, _, _ in events(r2, s2, c2))
            got.append("%d dB: %d/20" % (db, h))
        print("  a character laid on one playing is an event at", ", ".join(got), flush=True)
