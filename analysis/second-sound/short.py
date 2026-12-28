"""short.py WORK controls|real : the handshake and the voice's 36 letters and digits in the seven, at every speed (step 2)."""
import sys, glob, subprocess, numpy as np; from feat import *
W, mode = sys.argv[1:3]; R = 8000; N = 256; H = 128; f = np.fft.rfftfreq(N, 1/R); e = np.geomspace(150, 3600, 29); lo = np.searchsorted(f, e[:-1]); hi = np.maximum(np.searchsorted(f, e[1:]), lo+1); K = np.exp(np.arange(np.log(.25), np.log(64), .02))
def pic(x):
    if len(x) < N+H*6: return np.zeros((0, 28), "f4")
    w = np.lib.stride_tricks.sliding_window_view(x, N)[::H]*np.hanning(N); c = np.cumsum(np.pad(np.abs(np.fft.rfft(w, axis=1))**2, ((0, 0), (1, 0))), 1); E = (c[:, hi]-c[:, lo])/(hi-lo); L = np.log(E+1e-3*E.mean()+1e-12); return (L-L.mean(1, keepdims=True)).astype("f4")
def lay(ts, X):
    """likeness of every template (rows x bands) at every place of X, each band's mean over the window removed: best score and place"""
    s = 1 << int(np.ceil(np.log2(len(X)+max(len(t) for t in ts)))); F = np.fft.rfft(X, s, axis=0); q = np.cumsum(np.pad(X, ((1, 0), (0, 0))).astype(float), 0); p = np.cumsum(np.pad(X**2, ((1, 0), (0, 0))).astype(float), 0); o = []; V = {}
    for t in ts:
        n = len(t); m = len(X)-n+1
        if m < 1: o.append((-1., 0)); continue
        if n not in V: V[n] = np.maximum(((p[n:]-p[:-n])-(q[n:]-q[:-n])**2/n).sum(1), .02*n*28)
        t = t-t.mean(0); c = np.fft.irfft((F*np.conj(np.fft.rfft(t, s, axis=0))).sum(1), s)[:m]/np.sqrt((t**2).sum()*V[n]); j = int(c.argmax()); o.append((float(c[j]), j))
    return o
def over(x): return np.clip(x*30/np.abs(x).max(), -1, 1)
z = load(glob.glob(P+"/one-offs/second-channel/ZUFCHO*")[0], R)[int(2.81*R):int(3.79*R), 1]
LET = []
for r in (l.rstrip("\n").split("\t") for l in open(P+"/analysis/sound-files/items.tsv")):
    if r[5].startswith("TW April"):
        x = load(P+"/"+r[6], R)[:, 0]; a = np.convolve(np.abs(x), np.ones(400)/400, "same"); i = np.flatnonzero(a > .1*a.max()); LET.append(x[i[0]:i[-1]+1])
TP = [("handshake", z)]+[("letter %d" % i, x) for i, x in enumerate(LET)]; T = [(n, pic(g(x)), d) for n, x in TP for g in (lambda q: q, over) for d in (1, -1)]; T = [(n, t if d > 0 else t[::-1].copy(), d) for n, t, d in T if len(t) >= 12]
def atspeed(x, sr, k):
    """the sound as if played k times faster, 8,000 Hz"""
    n = int(len(x)/sr/k*R); s = sr/R*k
    if s > 1: F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1/sr); F[q > R/2/k*.98] = 0; x = np.fft.irfft(F, len(x))
    return np.interp(np.arange(n)*s, np.arange(len(x)), x)
def scan(x, sr=16000):
    o = []
    for k in K:
        X = pic(atspeed(x, sr, k))
        if len(X) < 20: break
        for (n, t, d), (v, j) in zip(T, lay([t for _, t, _ in T], X)): o.append((v, n, d, float(k), j*H/R*k))
    return o
def tell(tag, o):
    g = {}
    for q in o: g.setdefault((q[1] == "handshake", q[2]), []).append(q)
    b = {k: max(v) for k, v in g.items()}; print("%s: handshake %.2f (x%.2f slower at %.1f s), backwards %.2f; voice %.2f (%s, x%.2f at %.1f s), backwards %.2f" % (tag, b[True, 1][0], *b[True, 1][3:], b[True, -1][0], b[False, 1][0], b[False, 1][1], *b[False, 1][3:], b[False, -1][0]), flush=True); return b
print("templates: handshake and", len({n for n, _, _ in T})-1, "letters and digits of 0.2 s or more")
if mode == "controls":
    rng = np.random.default_rng(6)
    for i, k in enumerate((.5, .92, 1.6, 3., 7., 15., 30., 45.)):
        for nm, x in (("handshake", z), ("letter 7", LET[7])):
            L = len(x)/R*k; tot = max(12, L+4); y = np.zeros(int(tot*16000)); s = np.interp(np.arange(int(L*16000))/16000/k*R, np.arange(len(x)), x); a = int(rng.uniform(.5, tot-L-.5)*16000); s = np.clip(s*30/np.abs(s).max(), -1, 1); 
            for under in (0, .25):
                u = np.resize(seven(["SECOND 2057", "STRAND 1"][i % 2])[:, 0], len(y))*under; m = u.astype(float); m[a:a+len(s)] += s; m = np.clip(m, -1, 1); m.astype("<f4").tofile(W+"/s.f32"); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "16000", "-i", W+"/s.f32", "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "96k", W+"/s.m4a"], stdin=subprocess.DEVNULL)
                o = scan(load(W+"/s.m4a")[:, 0].astype(float)); t = [q for q in o if q[1] == nm and q[2] > 0 and abs(np.log(q[3]/k)) < .04]; b = max(q[0] for q in t); w = max(q[0] for q in o if q[2] < 0 and (q[1] == "handshake") == (nm == "handshake")); top = max(q for q in o if q[2] > 0 and (q[1] == "handshake") == (nm == "handshake"))
                print("%s x%.2f slower, seven beneath at %.2f: at its speed %.2f, best anywhere %.2f %s x%.2f, backwards %.2f %s" % (nm, k, under, b, top[0], top[1], top[3], w, "FOUND" if top[1] == nm and abs(np.log(top[3]/k)) < .04 and b > w+.1 else "missed"), flush=True)
else:
    for k in SEV:
        x = seven(k); x = x[:int(39.2*SR)] if k == "STRAND 0" else x[:int(67.8*SR)] if k == "SECOND 737" else x; tell(k, scan(x[:, 0].astype(float)))
