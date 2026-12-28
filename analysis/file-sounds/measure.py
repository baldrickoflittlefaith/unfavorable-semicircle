"""measure.py LIST.tsv OUTFOLDER SHARD OF : tones and row widths of every soundtrack, left, right and the difference. LIST as depth-elsewhere/list.tsv (id, seconds, channels, -, path); .npy paths are 44,100 Hz.
Saves OUT/ID.npz : tones_S (block start s, Hz, dB), rows1_S and rowsq_S (start s, width in seconds, likeness), info_S (stretches heard, stretches skipped as silent)."""
import sys, os, subprocess, pathlib, json, numpy as np
from scipy.fft import rfft, irfft
P = pathlib.Path(__file__).resolve().parents[2]
G = np.arange(-1, 1.0001, .05); J = np.arange(-24, 25); K = np.sinc(G[:, None]-J[None])*np.cos(np.pi*(G[:, None]-J[None])/52)**2; K /= K.sum(1, keepdims=True)
def probe(f):
    j = json.loads(subprocess.run(["ffprobe","-v","error","-select_streams","a:0","-show_entries","stream=channels,sample_rate","-of","json",str(f)],capture_output=True).stdout or b"{}")
    s = (j.get("streams") or [None])[0]; return (int(s["sample_rate"]), int(s["channels"])) if s else (0, 0)
def blocks(path, keep):
    """(start s, rate, array (channels, 3 s)); one block in `keep`"""
    if path.endswith(".npy"):
        a = np.load(path, mmap_mode="r"); a = a if a.ndim == 2 else a[None]; sr = 44100; n = 3*sr
        for k, i in enumerate(range(0, a.shape[1], n)):
            if k % keep == 0: yield i/sr, sr, np.asarray(a[:, i:i+n], np.float32)
        return
    f = path if path.startswith("/") else str(P/path); sr, ch = probe(f)
    if not sr: return
    n = 3*sr; q = subprocess.Popen(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:a:0","-f","f32le","-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL); k = 0
    while True:
        b = q.stdout.read(n*4*ch)
        if not b: break
        if k % keep == 0: yield 3.*k, sr, np.frombuffer(b[:len(b)//(4*ch)*4*ch], "<f4").reshape(-1, ch).T
        k += 1
    q.stdout.close(); q.wait()
def tones(x, sr):
    x = x[:1<<17]; n = len(x)
    if n < sr or x.std() < 1e-3: return []
    A = np.abs(rfft((x-x.mean())*np.hanning(n).astype("f4"))); d = sr/n; L = np.log(A+1e-9); w = int(120/d); m = len(A)//w
    bg = np.interp(np.arange(len(A)), (np.arange(m)+.5)*w, np.median(L[:m*w].reshape(m, w), 1)); i = np.arange(3, len(A)-3)
    ok = (A[i] >= A[i-1]) & (A[i] > A[i+1]) & (L[i]-bg[i] >= 20/8.6859) & (A[i-2] < .5*A[i]) & (A[i+2] < .5*A[i]); i = i[ok]
    f = (i + .5*(L[i-1]-L[i+1])/(L[i-1]-2*L[i]+L[i+1]))*d; h = (L[i]-bg[i])*8.6859; s = (f > 40) & (f < 15000); f, h = f[s], h[s]
    if len(f) > 400: s = np.sort(np.argsort(-h)[:400]); f, h = f[s], h[s]
    if len(f) > 1:
        r = f[:, None]/f[None]; k = np.round(r); mult = ((k >= 2) & (np.abs(r/np.maximum(k, 1)-1) < 2e-4)).any(1); f, h = f[~mult], h[~mult]
    return [(a, b) for a, b in zip(f, h) if a >= 441]
def rows(X, sr, hi):
    """X (k, n) -> width in seconds and likeness for each stretch, or 0"""
    n = X.shape[1]; X = X - X.mean(1, keepdims=True); sd = X.std(1); N = 1 << int(np.ceil(np.log2(n+hi+40))); F = rfft(X, N, axis=1); r = irfft(np.abs(F)**2, N, axis=1)[:, :hi+34].astype("f8")
    c = np.cumsum(np.pad(X.astype("f8")**2, ((0, 0), (1, 0))), 1); w = np.arange(hi+34); r = r/np.sqrt(c[:, n-w]*(c[:, n:n+1]-c[:, w])+1e-12); lo = int(np.ceil(7.5*sr/44100)); o = []
    for q, s in zip(r, sd):
        if s < 1e-3: o.append((np.nan, 0)); continue
        p = np.flatnonzero((q[lo:hi] >= q[lo-1:hi-1]) & (q[lo:hi] >= q[lo+1:hi+1])) + lo
        if not len(p): o.append((0, 0)); continue
        p = p[q[p] >= q[p].max()-.15]; p = np.sort(p[np.argsort(-q[p])[:16]]); z = np.stack([K @ q[np.abs(k+J)] for k in p])
        b = np.clip(z.argmax(1), 1, len(G)-2); e = np.arange(len(p)); a0, b0, c0 = z[e, b-1], z[e, b], z[e, b+1]; i = np.flatnonzero(b0 >= b0.max()-.02)[0]
        w, v = p[i]+G[b[i]]+.05*.5*(a0[i]-c0[i])/(a0[i]-2*b0[i]+c0[i]-1e-15), b0[i]
        if v >= .3 and w >= 2*lo:                                    # if the sound repeats almost as well at w/2, w/3 ..., the shortest of these is the real width
            u = w/np.arange(int(w/lo), 1, -1); k = np.round(u).astype(int); e = (u-k)[:, None]-J[None]; e = np.sinc(e)*np.cos(np.pi*e/52)**2; z = (e*q[np.abs(k[:, None]+J[None])]).sum(1)/e.sum(1)
            z0 = (z >= v-.15)
            for i in np.flatnonzero(z0):                             # it must be a peak, not the flank of a smooth wave
                if q[k[i]] >= max(q[k[i]-2], q[k[i]+2]): w, v = u[i], z[i]; break
        o.append((w/sr, v))
    return o
def main():
    L, O, I, K = sys.argv[1], pathlib.Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); O.mkdir(exist_ok=True, parents=True)
    for num, l in enumerate(open(L)):
        c = l.rstrip("\n").split("\t"); out = O/(c[0]+".npz")
        if num % K != I or out.exists(): continue
        keep = 3 if float(c[1]) > 900 else 1; D = {}; same = True; got = {}
        for t, sr, a in blocks(c[4], keep):
            S = {"left": a[0]}
            if len(a) > 1:
                d = a[0]-a[1]
                if d.std() > max(a.std()*10**-2.5, 1e-3): S["right"] = a[1]; S["diff"] = d
            for s, x in S.items():
                g = got.setdefault(s, dict(tones=[], rows1=[], rowsq=[], info=[0, 0])); g["tones"] += [(t, f, h) for f, h in tones(x, sr)]
                for name, n, hi in (("rows1", sr, round(6000*sr/44100)), ("rowsq", sr//4, round(2700*sr/44100))):
                    m = len(x)//n
                    if m:
                        for i, (w, v) in enumerate(rows(x[:m*n].reshape(m, n), sr, hi)):
                            if name == "rows1": g["info"][int(w != w)] += 1
                            if w == w: g[name].append((t+i*n/sr, w, v))
        for s, g in got.items():
            for k, v in g.items(): D[k+"_"+s] = np.array(v, "f8").reshape(-1, 3) if k != "info" else np.array(v)
        np.savez_compressed(out, **D); print(num, c[0], c[4].split("/")[-1][:50], {s: (g["info"], len(g["tones"])) for s, g in got.items()}, flush=True)
if __name__ == "__main__": main()
