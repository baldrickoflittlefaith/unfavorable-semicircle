"""Step 3 of CHECKS.txt: breaks inside the pieces."""
from lib import *; from scipy.signal import resample_poly; from scipy.linalg import solve_toeplitz; from scipy.ndimage import median_filter
rng = np.random.default_rng(3); M, _, _ = pieces(); E = int(.05*R)
def err(x, p):
    n = len(x); c = sf.irfft(np.abs(sf.rfft(x, 2*n))**2, 2*n)[:p+1]; c[0] *= 1+1e-7; a = solve_toeplitz(c[:p], c[1:]); return np.convolve(x, np.r_[1, -a])[:n]
def jump(x, sr, p, st):
    """highest prediction error in steps of st samples over the middle of the 100 ms around; value and time"""
    e = err(x, p)[:len(x)//st*st].reshape(-1, st); v = np.sqrt((e**2).mean(1)); w = int(round(.1*sr/st))|1; q = v/(median_filter(v, w)+1e-9); a = int(.05*sr/st); q[:a] = 0; q[-a:] = 0; i = int(np.argmax(q)); return float(q[i]), i*st/sr
def step(x):
    X = np.abs(spec(x))**2; v = band(X, 480, 1200); u = np.flatnonzero(v <= np.quantile(v, .35)); B = 10*np.log10(np.stack([X[:, (f >= a) & (f < b)].mean(1) for a, b in list(zip(NB[:9], NB[1:9]))+list(zip(LB, LB[1:]))], 1)+1e-14)
    B = B/SD; best = (0., 0.)
    for i in range(10, len(X)-10):
        a, b = u[u < i], u[u > i+1]
        if len(a) > 3 and len(b) > 3: s = float(((B[a].mean(0)-B[b].mean(0))**2).mean()); best = max(best, (s, (i*HP+FR/2)/R))
    return best
def quiet(x): z = np.abs(x) < 10**(-70/20); d = np.flatnonzero(np.diff(np.r_[0, z.astype(int), 0])); return (0., 0.) if not len(d) else (lambda k: (float((d[2*k+1]-d[2*k])/R*1000), d[2*k]/R))(int(np.argmax(d[1::2]-d[::2])))
SD = np.std([10*np.log10(np.stack([(lambda X: X[:, (f >= a) & (f < b)].mean())(np.abs(spec(x))**2) for a, b in list(zip(NB[:9], NB[1:9]))+list(zip(LB, LB[1:]))])+1e-14) for x in M], 0)
def all4(x): return {"Z": quiet(x[E:-E]), "C": jump(resample_poly(x, 1, 4), R/4, 48, 11), "H": jump(resample_poly(resample_poly(x, 1, 10), 1, 5), R/50, 24, 1), "K": step(x)}
A = [all4(x) for x in M]; ref = np.array(KNOWN); oth = np.array([i for i in range(100) if i not in KNOWN])
for q, n in (("Z", "Z silence, ms"), ("C", "C jump"), ("H", "H jump of the rumble"), ("K", "K step of the noise")):
    v = np.array([a[q][0] for a in A]); top = v[ref].max(); s = np.argsort(-v); lead = next((i for i, j in enumerate(s) if j in KNOWN), 0)
    print(f"{n}: 27 reference pieces middle {np.median(v[ref]):.2f}, highest {top:.2f} | 73 others middle {np.median(v[oth]):.2f}, highest {v[oth].max():.2f}, over the reference's highest: {(v[oth] > top).sum()} (luck 2.6), the first {lead} of all are from the 73 (needed 15) | highest: "+", ".join(f"{j+1} at {A[j][q][1]+1024/R+(.05 if q == 'Z' else 0):.2f} s ({v[j]:.2f}{', ref' if j in KNOWN else ''})" for j in s[:7]))
print("== control: joins made by us, coded again as AAC 64 kbit")
def aac(xs):
    y = np.concatenate([np.pad(x, 4410) for x in xs]).astype("<f4").tobytes(); c = ["-f", "f32le", "-ar", str(R), "-ac", "1"]; e = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", *c, "-i", "-", "-c:a", "aac", "-b:a", "64k", "-f", "adts", "-"], input=y, capture_output=True, check=True).stdout
    z = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-i", "-", *c, "-"], input=e, capture_output=True, check=True).stdout, "<f4").astype(float); n = M.shape[1]+8820; full = np.frombuffer(y, "<f4"); m = 1 << 17; c = sf.irfft(sf.rfft(z[:m], 2*m)*np.conj(sf.rfft(full[:m].astype(float), 2*m)), 2*m)[:8000]; o = int(np.argmax(c)); z = np.pad(z[o:], (0, 9000)); return [z[i*n+4410:i*n+4410+M.shape[1]] for i in range(len(xs))]
rf = [all4(x) for x in aac([M[j] for j in ref])]; top = {q: max(a[q][0] for a in rf) for q in "ZCHK"}; print("the 27 coded again, highest:", {q: round(v, 2) for q, v in top.items()})
for fade in (0, 220):
    xs, at = [], []
    for _ in range(300):
        a, b = rng.choice(ref, 2, replace=False); p = int(rng.integers(int(.6*R), M.shape[1]-int(.6*R))); w = np.clip((np.arange(M.shape[1])-p)/max(fade, 1)+.5, 0, 1) if fade else (np.arange(M.shape[1]) >= p).astype(float); xs.append(M[a]*(1-w)+M[b]*w); at.append(p/R)
    B = [all4(x) for y in range(0, 300, 50) for x in aac(xs[y:y+50])]; near = {q: [abs(b[q][1]-t) < (.01 if q in "CH" else .15) for b, t in zip(B, at)] for q in "CHK"}
    print(f"{'cut straight' if not fade else 'fade of 5 ms'}: over the highest of the 27, and at the right moment:", {q: f"{np.mean([b[q][0] > top[q] and k for b, k in zip(B, near[q])])*100:.0f}%" for q in "CHK"}, "| at 2 times the highest:", {q: f"{np.mean([b[q][0] > 2*top[q] and k for b, k in zip(B, near[q])])*100:.0f}%" for q in "CH"}, "| by any of the three:", f"{np.mean([any(b[q][0] > top[q] and near[q][i] for q in 'CHK') for i, b in enumerate(B)])*100:.0f}%")
