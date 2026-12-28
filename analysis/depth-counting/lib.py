"""Shared: the recording, finding events, their likeness, the score for every distance, and made lists with DEPTH's damage.   WORK = scratch folder.  8,000 values a second throughout."""
import os, sys, pathlib, subprocess, tempfile, wave, numpy as np
from scipy.signal import resample_poly
from scipy.ndimage import uniform_filter
H = pathlib.Path(__file__).resolve().parent; W = pathlib.Path(os.environ["WORK"]); R = 8000; HOP = 80; WIN = 320; NF = 1024; L = 90; PAD = 30; STEP = 101528/44100; KEEP = 2.252
ED = np.geomspace(90, 3000, 17); FQ = np.fft.rfftfreq(NF, 1/R); HANN = np.hanning(WIN); db = lambda p: 10*np.log10(p+1e-12)
def power(x): return np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(x, WIN//2), WIN)[::HOP]*HANN, NF))**2
def bands(x): P = power(x); return np.stack([P[:, (FQ >= a) & (FQ < b)].mean(1) for a, b in zip(ED, ED[1:])], 1)
def recording():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(H.parent/"depth-order/DEPTH-recording-original-only.mp3"), "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout, "<f4").astype(float); return x
def silent(x):
    """frames without sound (cuts, the silent file)"""
    e = np.convolve(np.pad(x, (0, HOP))**2, np.ones(HOP), "same")[::HOP][:len(x)//HOP+1]; q = e < 1e-9*HOP; return np.convolve(q, np.ones(3), "same") > 0
def loud_events(x, n, gap=1.1):
    """places of the n loudest moments, at least gap s apart, by loudness 250 to 3,000 Hz alone; frame of the beginning of a window of 0.9 s"""
    P = power(x)[:, (FQ >= 250) & (FQ <= 3000)].mean(1); e = np.convolve(db(np.convolve(P, np.ones(10)/10, "same")+1e-9), np.ones(40)/40, "same"); g = int(gap*100); q = e.copy(); q[:36] = q[-60:] = -999; o = []
    while len(o) < n and q.max() > -900: i = int(q.argmax()); o.append(i-45); q[max(0, i-g):i+g] = -999
    return np.array(sorted(o))
# ---- likeness
SCALES = (.84, .92, 1., 1.09, 1.19); SHIFTS = range(-15, 16, 3)
def patterns(x, ev, colour=False, seg=(0, L), shifts=SHIFTS):
    """events -> (variants of each event, its plain form), mean level and mean pattern of all taken away; seg = which frames of the window"""
    B = bands(x); s = silent(x); B = B[:len(s)]; s = s[:len(B)]; flo = np.percentile(B[~s], 20, axis=0); D = np.clip(db(B/flo), 0, 40); D[s] = 0; D = np.pad(D, ((PAD+20, L+2*PAD), (0, 0))); T = L+2*PAD; A = []
    for e in ev:
        g = D[e+20:e+20+T]; o = []
        for k in SCALES:
            i = np.clip((np.arange(T)-T/2)*k+T/2, 0, T-1.001); j = i.astype(int); z = g[j]*(1-(i-j))[:, None]+g[j+1]*(i-j)[:, None]
            if colour: z = z-z.mean(1, keepdims=True)
            o += [z[PAD+d+seg[0]:PAD+d+seg[1]:3] for d in shifts]
        A.append(o)
    A = np.array(A); A -= A.mean((2, 3), keepdims=True); m = A[:, 2*len(shifts)+len(shifts)//2].mean(0); A -= m; A = A.reshape(len(ev), A.shape[1], -1); A /= np.linalg.norm(A, axis=2, keepdims=True)+1e-9; return A
def likeness(A):
    n, v, k = A.shape; M = A[:, v//2]; S = (A.reshape(n*v, k)@M.T).reshape(n, v, n).max(1); S = (S+S.T)/2; np.fill_diagonal(S, np.nan); return S
# ---- score for every distance
DMIN, DMAX, SLIP = 2, 70, 2
def path(S, pen, lo=DMIN, hi=DMAX, back=False):
    """S (b, n, n): for every distance d the best way along S[i, i+o], o within SLIP of d, a change of o by one costs pen. Returns score per event (b, d) and, if asked, the offsets most used"""
    b, n, _ = S.shape; ds = np.arange(lo, hi+1); off = np.arange(-SLIP, SLIP+1); O = ds[:, None]+off; Z = np.zeros((b, len(ds), len(off))); tr = []
    for i in range(n-1):
        c = i+O; ok = (c < n) & (O >= 1); v = np.where(ok, S[:, i, np.clip(c, 0, n-1)], 0)
        up = np.concatenate([np.full_like(Z[..., :1], -1e9), Z[..., :-1]], 2)-pen; dn = np.concatenate([Z[..., 1:], np.full_like(Z[..., :1], -1e9)], 2)-pen
        st = np.stack([Z, up, dn]); 
        if back: tr.append(st.argmax(0)[0])
        Z = st.max(0)+v
    sc = Z.max(2)/np.sqrt(np.maximum(n-ds, 1))
    if not back: return sc
    k = Z[0].argmax(1); use = np.zeros((len(ds), len(off)))
    for i in range(n-2, -1, -1):
        use[np.arange(len(ds)), k] += (i+O[np.arange(len(ds)), k] < n); a = tr[i][np.arange(len(ds)), k]; k = np.where(a == 1, k-1, np.where(a == 2, k+1, k))
    return sc, ds+off[use.argmax(1)]
def flat(T, w):
    """takes away the mean over the neighboring pairs (w events to every side), so that slow changes and blocks of similar events do not count; T (b, n, n)"""
    return T if not w else T-uniform_filter(T, (0, 2*w+1, 2*w+1), mode="nearest")
def scores(S, rng, orders=400, pen=2., w=4, batch=100, lo=DMIN, hi=DMAX):
    """z for every distance, the distance most used on its way, and the highest z of every random order"""
    n = len(S); r = np.nanmean(S, 0); T = S-r[:, None]-r[None]+np.nanmean(S); np.fill_diagonal(T, 0); T = (T/T.std()).astype("f4"); hi = min(hi, n-15); sc, d = path(flat(T[None], w), pen, lo, hi, True); nul = []
    for a in range(0, orders, batch): nul.append(path(flat(np.stack([T[np.ix_(p, p)] for p in (rng.permutation(n) for _ in range(min(batch, orders-a)))]), w), pen, lo, hi))
    nul = np.concatenate(nul); mu, sd = nul.mean(0), nul.std(0); return dict(z=(sc[0]-mu)/sd, d=d, ds=np.arange(lo, hi+1), top=((nul-mu)/sd).max(1), null=(nul-mu)/sd)
WIDE = range(-24, 25, 3); LATE = (45, 90)
def like_late(x, ev, colour=False): return likeness(patterns(x, ev, colour, LATE, WIDE))
def found(r, frac=.7):
    """highest score, distance (smallest local peak that reaches frac of it), 99% line of the random orders"""
    z = r["z"]; c = [i for i in range(len(z)) if z[i] == z[max(0, i-2):i+3].max() and z[i] >= frac*z.max()]; return float(z.max()), int(r["d"][c[0]]), float(np.percentile(r["top"], 99))
right = lambda d, want: min(abs(d-want), abs(d-2*want)) <= 2
def at(r, d):
    """score at the distance d, within 2, and the 99% line of the random orders for the same places"""
    k = np.abs(r["ds"]-d) <= 2; return (float(r["z"][k].max()), float(np.percentile(r["null"][:, k].max(1), 99))) if k.any() else (np.nan, np.nan)
def level_and_pitch(x, ev):
    """mean level (dB) and mean height of the tones between 250 and 800 Hz (octaves) of every event"""
    P = np.pad(power(x), ((0, 200), (0, 0))); k = (FQ >= 250) & (FQ <= 800); o = []
    for e in ev: p = P[max(e, 0)+10:max(e, 0)+80, k].sum(0)+1e-12; o.append((db(p.sum()), (p*np.log2(FQ[k])).sum()/p.sum()))
    return np.array(o)
def without(S, V):
    """likeness less what differences in level and pitch explain (straight-line fit on differences, their squares and products)"""
    V = (V-V.mean(0))/V.std(0); n = len(S); t = [np.ones((n, n))]
    for v in V.T: d = np.abs(v[:, None]-v); t += [d, d*d, v[:, None]*v, v[:, None]+v]
    k = ~np.eye(n, dtype=bool); X = np.stack([a[k] for a in t], 1); y = S[k]; o = np.full((n, n), np.nan); o[k] = y-X@np.linalg.lstsq(X, y, rcond=None)[0]; return o
def others(x, ev, S, d, rng, orders):
    """marks 3 to 5 at the distance d: score and 99% line in both halves, score at 2d, score and line without level and pitch"""
    h = len(S)//2; a = at(scores(S[:h, :h], rng, orders), d); b = at(scores(S[h:, h:], rng, orders), d); w = at(scores(without(like_late(x, ev, True), level_and_pitch(x, ev)), rng, orders), d); return a, b, w
# ---- made lists
def depth_shape():
    """average power of the recording's events and of its quiet parts, and its intervals under 2.6 s"""
    x = recording(); P = power(x); s = silent(x); P = P[:len(s)]; s = s[:len(P)]; e = db(P[:, (FQ >= 250) & (FQ <= 3000)].mean(1)); a, b = np.percentile(e[~s], [20, 80]); q = P[~s & (e < a)].mean(0); l = P[~s & (e > b)].mean(0); t = np.array([float(v.split("\t")[0]) for v in open(H.parent/"depth-order/o_events.tsv").read().splitlines()[1:]]); iv = np.diff(t); return l, q, iv[iv < 2.6], len(x)
def smooth(p):
    """over a third of an octave"""
    f = np.maximum(FQ, 4); return np.exp([np.log(p[(f >= g*.89) & (f <= g*1.12)]+1e-14).mean() for g in f])
def speak(words, voice, rng, wpm):
    """each word on its own, speed and pitch different every time"""
    o = []
    for w in words:
        with tempfile.NamedTemporaryFile(suffix=".wav", dir=W) as f:
            subprocess.run(["espeak-ng", "-v", voice, "-s", str(int(wpm*rng.uniform(.88, 1.12))), "-p", str(int(np.clip(rng.normal(45, 6), 5, 95))), "-w", f.name, w], check=True, stdin=subprocess.DEVNULL); v = wave.open(f.name); x = np.frombuffer(v.readframes(v.getnframes()), np.int16)/32768; sr = v.getframerate()
        x = resample_poly(x, R//50, sr//50); q = np.flatnonzero(np.abs(x) > .02*np.abs(x).max()); o.append(x[q[0]:q[-1]+1])
    return o
def vary(x, rng):
    """another performance of the same word: resonances and pitch moved together by up to 4%, timing bent by up to 8%, tone changed by about 2 dB from band to band"""
    n = len(x); k = np.exp(rng.normal(0, .02)); u = np.linspace(0, 1, 5); g = np.exp(np.interp(np.linspace(0, 1, n), u, rng.normal(0, .05, 5))); pos = np.cumsum(g*k); x = np.interp(pos[pos < n-1], np.arange(n), x); F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/R); F *= 10**(np.interp(np.log(f+30), np.log(np.geomspace(60, 4000, 7)), rng.normal(0, 2, 7))/20); return np.fft.irfft(F, len(x))
def damage(tok, rng, shape, level=2.):
    """words -> a recording like DEPTH's: its intervals, spectrum, noise, cuts and silent file"""
    l, q, iv, nx = shape; tok = [a*np.minimum(1, np.minimum(np.arange(len(a)), np.arange(len(a))[::-1])/80)/np.sqrt((a**2).mean()+1e-12)*10**(rng.normal(0, level)/20) for a in tok]; t = [.9]; 
    for a in tok[:-1]: t.append(t[-1]+max(rng.choice(iv), len(a)/R+.12))
    n = int((t[-1]+2.5)*R); x = np.zeros(n)
    for a, b in zip(tok, t): i = int(b*R); x[i:i+len(a)] += a[:n-i]
    P = power(x); e = P.sum(1); m = P[e > np.percentile(e, 80)].mean(0); g = np.sqrt(smooth(np.maximum(l-q, l*.05))/smooth(m)); gn = np.sqrt(smooth(q)/(HANN**2).sum()); f = np.fft.rfftfreq(n, 1/R); x = np.fft.irfft(np.fft.rfft(x)*np.interp(f, FQ, g), n)+np.fft.irfft(np.fft.rfft(rng.standard_normal(n))*np.interp(f, FQ, gn), n)
    for k in range(int(n/R/STEP)+1): x[int((k*STEP+KEEP)*R):int((k+1)*STEP*R)] = 0
    k = int(rng.integers(3, int(n/R/STEP)-3)); x[int(k*STEP*R):int((k+1)*STEP*R)] = 0; return x, np.array(t)
def events_with_errors(x, rng, n, miss=.04, false=.04):
    """found by loudness, then some removed and some false ones put in"""
    ev = loud_events(x, n); ev = ev[rng.random(len(ev)) > miss]; k = rng.binomial(n, false); return np.array(sorted(np.r_[ev, rng.integers(50, len(x)//HOP-150, k)]))
def talk(sp):
    z = np.load(W/f"tok_{sp}.npz"); e = np.r_[0, z["ends"]]; o = {}
    x = z["x"]
    for i, w in enumerate(z["names"]): o.setdefault(str(w), []).append(x[e[i]:e[i+1]].astype(float))
    return o
def reading():
    """the 36 single characters of the original series' reading, cut at the places in ../voice-page/measure.txt, silence off"""
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(H.parent/"voice-page/full-reading.mp3"), "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout, "<f4").astype(float); o = {}
    for l in open(H.parent/"voice-page/measure.txt"):
        v = l.split()
        if len(v) > 10 and v[0] == "brill" and len(v[1]) == 1: a, b = float(v[8]), float(v[10]); y = x[int(a*R):int(b*R)]; e = np.convolve(np.abs(y), np.ones(160)/160, "same"); c = int(len(y)*.15)+int(e[int(len(y)*.15):int(len(y)*.9)].argmax()); s = e > .08*e[c]; i = j = c
        else: continue
        while i > 0 and s[max(0, i-800):i].any(): i -= 1
        while j < len(y)-1 and s[j:j+800].any(): j += 1
        o[v[1]] = y[i:j]
    return o
