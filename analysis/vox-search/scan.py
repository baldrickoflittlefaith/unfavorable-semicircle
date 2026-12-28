"""scan.py WORK OUT.tsv LIST|FILE... : tests A, B, C of CHECKS.txt over whole soundtracks. LIST = a .tsv with the path in column 5. One line per soundtrack and channel (json). Reads in blocks of 95 s.
Env: FROM, FLIP=1 (upside down), BACK=1 (backwards, block by block)."""
import sys, subprocess, json, os, time, numpy as np, scipy.fft as sf, pathlib
P = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(P/"analysis/phone-formats")); import detect
W = sys.argv[1]; detect.lib(W+"/adpcm.so"); SR = 44100; N = 1 << 22; TH = np.arange(16)*np.pi/8
def shape(w): c = np.fft.fft(w)[1:4]; return c/c[0]*np.exp(-0j)
_t = np.arange(4096)*2*np.pi/4096; _s = np.maximum(-82.5+90.9*np.cos(_t), -128); _q = np.arange(4096)/1024; _d = np.minimum(_q, 4-_q); _j = np.maximum(0, 1-_d); _h = (_d < .5)*1.
TEMP = {n: (np.fft.fft(w)[1:4]/np.fft.fft(w)[1]).real for n, w in (("smooth", _s), ("straight", _j), ("held", _h))}   # 1, 2nd, 3rd overtone, peak at place 0
def bg(p, m=512):
    k = len(p)//m; q = np.median(p[:k*m].reshape(k, m), 1); return np.interp(np.arange(len(p)), (np.arange(k)+.5)*m, q)+1e-30
def top_lines(p, df, lo, hi, over, most):
    a, b = max(2, int(lo/df)), min(len(p)-2, int(hi/df)); s = p[a:b]/bg(p)[a:b]; k = np.flatnonzero((s > over) & (p[a:b] > p[a-1:b-1]) & (p[a:b] >= p[a+1:b+1]))+a; k = k[np.argsort(-p[k])][:most]; o = []
    for i in k:
        l = np.log(p[i-1:i+2]+1e-30); d = .5*(l[0]-l[2])/(l[0]-2*l[1]+l[2]-1e-12); o.append((i+float(np.clip(d, -.5, .5)), float(p[i]/1.)))
    return o
def amp(X, k):
    """complex size of a steady wave at the broken bin k, Hann window, time counted from the middle of the block"""
    i = int(round(k)); d = k-i
    if i >= len(X)-1: return 0j
    s = np.sinc(d)/(1-d*d) if abs(abs(d)-1) > 1e-6 else .5; return X[i]*(-1)**(i % 2)/s
def windows(x, f, off, span):
    """test A2 at the tone f"""
    n = int((len(x)-2)*f/SR/8); 
    if n < 1: return None
    t = np.arange(n*128)*SR/f/16; k = t.astype(np.int64); a = (t-k).astype("f4"); y = (x[k]*(1-a)+x[k+1]*a).reshape(n, 8, 16); C = y.mean(1); sw = np.ptp(C, axis=1); ok = (sw > .25*span) & (y.std(1).mean(1) < .06*sw)
    if not ok.any(): return 0, n, {}
    F = np.fft.fft(C[ok], axis=1)[:, 1:4]; ph = np.angle(F[:, 0]); best = {}
    for sign in (1, -1):
        G = F*sign; p1 = np.angle(G[:, 0]); R = G*np.exp(-1j*np.outer(p1, [1, 2, 3]))/np.abs(G[:, :1])
        for nm, q in TEMP.items():
            m = (np.abs(R[:, 1]-q[1]) < .08) & (np.abs(R[:, 2]-q[2]) < .08)
            lk = (np.abs(R[:, 1]-1j*q[1]) < .08) & (np.abs(R[:, 2]+1j*q[2]) < .08)
            if m.any() or lk.any(): 
                h = sw[ok][m]/span; best[nm+("" if sign > 0 else " mirrored")] = (int(m.sum()), round(float(np.median(h)), 4) if m.any() else 0, round(float(abs(np.exp(1j*p1[m]).mean())), 3) if m.any() else 0, int(lk.sum()))
    return int(ok.sum()), n, best
def testA(x, span):
    X = sf.rfft(x*HANN(len(x))); p = np.abs(X)**2; df = SR/len(x); L = top_lines(p, df, 5, 6000, 100, 60); r = []; luck = 0
    if len(L): m0 = p[int(L[0][0])]
    c = 0
    for k, _ in L:
        a, b = amp(X, k), amp(X, 2*k)
        if abs(b) < .03*abs(a): continue
        ang = np.degrees(np.angle(b*np.conj(a)**2)); 
        if abs(abs(ang)-90) < 40: luck += 1
        if min(abs(ang), 180-abs(ang)) > 40 or c >= 12: continue      # 0: peak up, 180: peak down
        c += 1; w = windows(x, k*df, 0, span)
        if w and w[2]: r.append((round(k*df, 4), w[0], w[1], w[2]))
    return r, len(L), c, luck
_H = {}
def HANN(n):
    if n not in _H: _H.clear(); _H[n] = np.hanning(n).astype("f4")
    return _H[n]
SB = np.geomspace(1e-3, 100, 236)          # slope classes, spans a second, 5% each
def testB(x, span, acc):
    c = np.r_[0, np.cumsum(x, dtype="f8")]; u = np.arange(32)-15.5; uu = (u*u).sum()
    for e in range(9, 20):
        w = 1 << e; h = w//32; 
        if len(x) < w: break
        st = np.arange(0, len(x)-w+1, w//2); E = c[st[:, None]+np.arange(33)*h]; m = np.diff(E, axis=1)/h; b = (m*u).sum(1)/uu; r = (m-m.mean(1, keepdims=True)-b[:, None]*u).std(1); rise = b*32/span; ok = (r < .015*span) & (np.abs(rise) > .1) & (np.abs(rise) < 1)
        if ok.any():
            s = np.abs(rise[ok])/w*SR; k = np.clip(np.searchsorted(SB, s), 0, 235); a = acc.setdefault(e, np.zeros((2, 236), int)); np.add.at(a, ((rise[ok] < 0).astype(int), k), 1)
def sumB(acc):
    o = []
    for e, a in acc.items():
        u, d = a.sum(1); n = u+d; m = a[0] if u >= d else a[1]; s = np.array([m[max(0, i-3):i+4].sum() for i in range(236)]); i = int(s.argmax()); o.append((e, int(u), int(d), round(float(s[i]/max(m.sum(), 1)), 2), round(float(SB[i]), 4)))
    return o
def testC(x, extra):
    d2 = np.abs(np.diff(x, 2)); d2 = np.minimum(d2, 8*d2.mean()+1e-9); d2 = (d2-d2.mean())*HANN(len(d2)); n = sf.next_fast_len(len(d2)); p = np.abs(sf.rfft(d2.astype("f4"), n))**2; df = SR/n; R = {}
    for k, _ in top_lines(p, df, 20, 20000, 40, 4): R[round(k*df, 4)] = "corners"
    e = detect.edge(x, SR)
    if e[0] > 15: R[round(2*e[1], 1)] = "edge"
    for r in extra: R.setdefault(round(r, 4), "A")
    for r in detect.USUAL: R.setdefault(float(r), "usual")
    o = []
    for r, how in R.items():
        if r > 40000 or r < 20: continue
        z = x[:1 << (19 if r > 2000 else 21)]; q = detect.phase(z, SR, r); q = 0. if not np.isfinite(q) else q; v = detect.read(z, SR, r, q)
        if len(v) < 500: continue
        s, big = detect.S(v)
        if s > 7.49 and big > 20:
            vv = detect.V(v, 16); o.append((r, how, round(s, 1), big, round(vv[0], 3), round(vv[2], 2)))
    return o
def blocks(f):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"], stdout=subprocess.PIPE)
    while True:
        q = p.stdout.read(4*N)
        if len(q) < 4*4000: break
        yield np.frombuffer(q[:len(q)//4*4], "<i2").reshape(-1, 2).astype("f4")/32768
    p.stdout.close(); p.wait()
if __name__ == "__main__":
    F = []
    for a in sys.argv[3:]: F += [l.rstrip("\n").split("\t")[4] for l in sorted(open(a), key=lambda l: float(l.split("\t")[1]))] if a.endswith(".tsv") else [a]
    out = open(sys.argv[2], "a"); done = {json.loads(l)["f"] for l in open(sys.argv[2])}; t0 = time.time()
    for i, f in enumerate(F):
        if f in done: continue
        Q = {}; dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip() or 0); nb = max(1, int(np.ceil(dur*SR/N))); pick = set(np.linspace(0, nb-1, 6).astype(int).tolist())
        for b, y in enumerate(blocks(f)):
            if os.environ.get("BACK"): y = y[::-1].copy()
            if os.environ.get("FLIP"): y = -y
            l, r = y[:, 0], y[:, 1]; same = np.abs(l-r).max() < 2e-4; Ch = {"L": l} if same else {"L": l, "R": r, "M": (l+r)/2, "D": (l-r)/2}
            for c, x in Ch.items():
                z = x[::max(1, len(x)//200000)]; lo, hi = np.percentile(z, [.05, 99.95]); span = float(hi-lo)
                a = Q.setdefault(c, dict(blocks=0, quiet=0, A=[], n=[0, 0, 0], B={}, C=[], cb=0, clip=[])); a["blocks"] += 1
                if span < 3e-4: a["quiet"] += 1; continue
                a["clip"].append(float(((z < lo+.03*span).mean()+(z > hi-.03*span).mean()))); 
                x = x[:len(x)//2*2]; k = sf.next_fast_len(len(x), real=True); x = x if k == len(x) else x[:next(j for j in range(len(x), 0, -2) if sf.next_fast_len(j, real=True) == j)]
                res, n1, n2, n3 = testA(x, span); a["n"][0] += n1; a["n"][1] += n2; a["n"][2] += n3; a["A"] += [(b, *q) for q in res]; testB(x, span, a["B"])
                if b in pick: a["cb"] += 1; a["C"] += [(b, *q) for q in testC(x, [4*q[0] for q in res if max(v[0] for v in q[3].values()) >= 5][:3])]
        out.write(json.dumps(dict(f=f, dur=dur, ch={c: dict(blocks=a["blocks"], quiet=a["quiet"], lines=a["n"], clip=round(float(np.mean(a["clip"] or [0])), 3), A=a["A"], B=sumB(a["B"]), C=a["C"], cb=a["cb"]) for c, a in Q.items()}))+"\n"); out.flush(); print(i, len(F), f.split("/")[-1][:30], round(dur), "%.0f s" % (time.time()-t0), file=sys.stderr, flush=True)
