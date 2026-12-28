"""search.py LIST.tsv OUT.tsv : is the 767-value round of CLEAN's left side in other soundtracks, at any speed? Run: PYTHON -B search.py ../side-difference/list.tsv search.tsv"""
import sys, os, subprocess, numpy as np
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); FS = 44100; L = 1 << 20; b = np.loadtxt("bytes.txt"); A = np.abs(np.fft.rfft(b-b.mean()))**2; top = 1+np.argsort(-A[1:367])[:40]
LA = np.log10(A[1:367]); KK = np.arange(1, 367)
SETS = {}
for n in (767, 751, 761, 773, 787):
    t = np.interp(KK*767/n, KK, LA); SETS[n] = (t, KK[np.argsort(-t)[:5]])
def score(x):
    X = np.abs(np.fft.rfft((x-x.mean())*np.hanning(L)))**2; B = 512; m = len(X)//B; md = np.median(X[:m*B].reshape(m, B), 1); W = np.log10(X[:m*B]/(np.interp(np.arange(m*B), np.arange(m)*B+B/2, md)+1e-12*X.max()+1e-30)+1e-3); mx = W.copy()
    for d in (1, 2): mx[d:] = np.maximum(mx[d:], W[:-d]); mx[:-d] = np.maximum(mx[:-d], W[d:])
    loc = np.flatnonzero((W[1:-1] > W[:-2]) & (W[1:-1] >= W[2:]))+1; loc = loc[loc > 95]; pk = loc[np.argsort(-X[loc])[:40]]; o = {}
    d = (W[pk+1]-W[pk-1])/2/(2*W[pk]-W[pk-1]-W[pk+1]+1e-9); fp = pk+np.clip(d, -.5, .5); hi = 19000*L/FS
    for n, (t, k5) in SETS.items():
        r = (fp[:, None]/k5[None]).ravel(); r = r[(r*FS/L*n >= 12) & (r*150 < hi) & (r >= 4)]; f = r[:, None]*KK[None]; ok = f < hi; v = np.where(ok, mx[np.minimum(np.round(f).astype(int), len(mx)-1)], 0.)
        c = ok.sum(1); T = np.where(ok, t[None], 0.); mv = v.sum(1)/c; mt = T.sum(1)/c; cv = (v*T).sum(1)/c-mv*mt; s = cv/np.sqrt(((v**2).sum(1)/c-mv**2)*((T**2).sum(1)/c-mt**2)+1e-12)
        if len(s): j = int(s.argmax()); o[n] = (float(s[j]), float(r[j]*FS/L*n))
        else: o[n] = (-9., 0.)
    return o
if __name__ == "__main__":
    done = {l.split("\t")[0] for l in open(sys.argv[2])} if os.path.exists(sys.argv[2]) else set(); out = open(sys.argv[2], "a")
    for l in open(sys.argv[1]):
        w = l.rstrip("\n").split("\t"); f = w[-1]; dur = float(w[1])
        if w[0] in done: continue
        n = int(dur*FS//L); st = [i*L/FS for i in range(n)] if dur <= 300 else np.linspace(0, dur-L/FS-1, 12); res = []
        if n == 0: print(w[0], "short", os.path.basename(f), sep="\t", file=out, flush=True); continue
        for t in st:
            q = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", "%.3f" % t, "-i", P+"/"+f, "-map", "0:a:0", "-ar", str(FS), "-ac", w[2], "-t", "%.3f" % (L/FS+.1), "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, int(w[2]))[:L].astype("f8")
            if len(q) < L: continue
            for c in range(min(2, int(w[2]))):
                if q[:, c].std() > 1e-5: res.append((t, "LR"[c], score(q[:, c])))
        for n0 in SETS:
            v = sorted(((r[2][n0][0], r[2][n0][1], r[0], r[1]) for r in res), reverse=True)[:3]; print(w[0], n0, len(res), " ".join("%.2f@%.2f/%s%.0f" % (a, r, s, t) for a, r, t, s in v), os.path.basename(f), sep="\t", file=out)
        out.flush()
