"""scan.py ITEMS OUTDIR k n: one pass over every k-th of n soundtracks. For each channel by itself: 1 ms means (for search A), one-sided
stretches (C) and stretches that repeat (B). Marks in CHECKS.txt."""
import sys, os, subprocess, pathlib, resource, json, numpy as np, numba as nb
import scipy.fft as sf
from scipy.signal import resample_poly
resource.setrlimit(resource.RLIMIT_AS, (3 << 30, 3 << 30))
P = pathlib.Path(__file__).resolve().parents[2]
@nb.njit(cache=True)
def oneside(x, w):
    n = len(x)//w; out = np.zeros((n, 5), np.float32)
    for i in range(n):
        s = x[i*w:(i+1)*w]; lo = hi = s[0]; m = 0.0; q = 0.0
        for v in s: lo = min(lo, v); hi = max(hi, v); m += v; q += v*v
        m /= w; c = 0; h = .1*(hi-lo); st = 0
        for v in s:
            if v > m+h and st != 1: c += st != 0; st = 1
            elif v < m-h and st != -1: c += st != 0; st = -1
        out[i, 0] = lo; out[i, 1] = hi; out[i, 2] = m; out[i, 3] = max(0., q/w-m*m)**.5; out[i, 4] = c
    return out
@nb.njit(cache=True)
def norm(r, x, L):
    """likeness at each lag from raw products r, frames x (F,N); means removed frame-wise beforehand"""
    F, N = x.shape; out = np.empty((F, L), np.float32)
    for f in range(F):
        a = 0.0
        for v in x[f]: a += v*v
        e1 = a; e2 = a
        for l in range(L):
            if l: e1 -= x[f, N-l]**2; e2 -= x[f, l-1]**2
            out[f, l] = r[f, l]/(e1*e2)**.5 if e1 > 1e-9 and e2 > 1e-9 else 0
    return out
@nb.njit(cache=True)
def pick(c, lo, th):
    """smallest lag whose peak is within .015 of the highest peak after the first dip under .8"""
    F, L = c.shape; o = np.zeros((F, 2), np.float32)
    for f in range(F):
        i = 1
        while i < L and c[f, i] > .8: i += 1
        if i >= L-1: continue
        i = max(i, lo); b = 0.
        for l in range(i, L-1):
            if c[f, l] > b: b = c[f, l]
        if b < th: continue
        for l in range(i, L-1):
            if c[f, l] >= b-.015 and c[f, l] >= c[f, l-1] and c[f, l] >= c[f, l+1]:
                d = c[f, l-1]-2*c[f, l]+c[f, l+1]; o[f, 0] = l+(.5*(c[f, l-1]-c[f, l+1])/d if d else 0.); o[f, 1] = c[f, l]; break
    return o
WIN = [("s", 1, .12, .055), ("m", 4, 1., .32), ("l", 4, 4., 1.6), ("x", 11, 14., 5.6)]   # name, rate divisor, window, longest round
def loops(x, sr, t0, long):
    res = []
    for nme, dv, w, mx in WIN:
        if len(x) < w*sr*.98: 
            if nme != "s" and len(x) > .3*w*sr: w = len(x)/sr*.999; mx = w/2.5
            else: continue
        y = x if dv == 1 else resample_poly(x, 1, dv).astype(np.float32); r = sr/dv; N = int(w*r); h = N if long else N//2; L = int(mx*r); F = (len(y)-N)//h+1
        if F < 1: continue
        for a in range(0, F, 64):
            ix = np.arange(a, min(F, a+64)); X = np.stack([y[i*h:i*h+N] for i in ix]).astype(np.float32); X = X-X.mean(1, keepdims=True)
            good = X.std(1) > .0006
            if not good.any(): continue
            X = X[good]; ix = ix[good]; n2 = sf.next_fast_len(N+L, real=True); Z = sf.rfft(X, n2, axis=1); R = sf.irfft(np.abs(Z)**2, n2, axis=1)[:, :L]
            o = pick(norm(R, X, L), max(4, int(.0008*r)), .95)
            for i, (l, v) in zip(ix, o):
                if v > 0: res.append((nme, round(t0+i*h/r, 3), round(w, 3), round(float(l)/r, 7), round(float(v), 4)))
    return res
def main():
    items = [l.rstrip("\n").split("\t") for l in open(sys.argv[1], encoding="utf-8")]; O = pathlib.Path(sys.argv[2]); (O/"ms").mkdir(parents=True, exist_ok=True); k, n = int(sys.argv[3]), int(sys.argv[4])
    order = sorted(items, key=lambda c: float(c[3])*int(c[2])); 
    for c in order[k::n]:
        i, sr, ch, du, _, name, path = c; sr, ch, du = int(sr), int(ch), float(du); fp = pathlib.Path(path) if path.startswith("/") else P/path
        if (O/("%s.json" % i)).exists() or not fp.exists(): 
            if not fp.exists(): print("missing", i, name, flush=True)
            continue
        cmd = ["ffmpeg", "-v", "error", "-nostdin"]+(["-f", "s16le", "-ar", str(sr), "-ac", str(ch)] if fp.suffix == ".s16" else [])+["-i", str(fp), "-map", "0:a:0", "-f", "f32le", "-"]
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL); S = 56*sr; long = du > 6000
        ms = [[] for _ in range(ch)]; one = [[] for _ in range(ch)]; lp = [[] for _ in range(ch)]; t = 0.; same = ch == 2
        while True:
            b = p.stdout.read(S*ch*4)
            if len(b) < ch*4*200: break
            z = np.frombuffer(b[:len(b)//(4*ch)*4*ch], "<f4").reshape(-1, ch)
            if same and t == 0 or same: same = bool(np.array_equal(z[:, 0], z[:, 1]))
            for q in range(ch):
                x = np.array(z[:, q]); u = sr/1000
                e = np.floor(np.arange(0, len(x)/u+1e-9)*u).astype(int); e = e[e <= len(x)]; cs = np.r_[0, np.cumsum(x, dtype=np.float64)]; ms[q].append((np.diff(cs[e])/np.diff(e)).astype(np.float32))
                if q and same: continue
                for w in (.05, .4, 3.):
                    W = int(w*sr)
                    if len(x) < W: continue
                    s = oneside(x, W); g = np.flatnonzero((s[:, 3] > .01) & (np.abs(s[:, 2]) > .05) & ((s[:, 1] < .02) | (s[:, 0] > -.02)) & (s[:, 4] >= 8))
                    one[q] += [(w, round(t+j*w, 3))+tuple(round(float(v), 4) for v in s[j]) for j in g]
                lp[q] += loops(x, sr, t, long)
            t += len(z)/sr
        p.kill(); p.wait()
        for q in range(1 if same else ch): np.save(O/"ms"/("%s_%d.npy" % (i, q)), np.concatenate(ms[q]) if ms[q] else np.zeros(0, "f4"))
        json.dump(dict(id=i, name=name, sr=sr, ch=ch, same=bool(same), dur=t, one=one, loops=lp), open(O/("%s.json" % i), "w")); print(i, name, "%.0f s" % t, "same" if same else "", [len(a) for a in one], [len(a) for a in lp], flush=True)
main()
