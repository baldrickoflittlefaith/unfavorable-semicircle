"""Does CLEAN's left channel play the same sound again at a quarter of the speed? Marks in CHECKS.txt. Run: PYTHON -I clean.py (needs numpy, ffmpeg)"""
import sys, os, glob, subprocess; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../families/lock-links")
import numpy as np
P = os.path.dirname(os.path.dirname(H)); FS = 44100
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:a:0","-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2)
def bursts(x):
    w = 441; a = np.abs(x[:len(x)//w*w].reshape(-1,w)).max(1) > .02; d = np.flatnonzero(np.diff(np.r_[0,a,0])); r = []
    for s,t in zip(d[::2],d[1::2]):
        if r and s-r[-1][1] < 30: r[-1][1] = t
        else: r.append([s,t])
    return [(s*w,t*w) for s,t in r if t-s > 20]
def low(x, d):
    """Down to FS/d, everything above removed."""
    n = 1 << int(np.ceil(np.log2(len(x)+4096))); X = np.fft.rfft(x, n); m = n//d; k = int(m*.42); Y = np.zeros(m//2+1, complex); Y[:k] = X[:k]; return np.fft.irfft(Y, m)[:len(x)//d]/d
def stretch(x, t):
    """x read at places t, after band-limiting is assured by the caller."""
    return np.interp(t, np.arange(len(x)), x, 0, 0)
def ncc(p, B):
    """Correlation of p with B at every place where p fits."""
    p = p-p.mean(); m = len(p); n = 1 << int(np.ceil(np.log2(len(B)+m))); c = np.fft.irfft(np.fft.rfft(B,n)*np.conj(np.fft.rfft(p,n)),n)[:len(B)-m+1]
    s = np.r_[0,np.cumsum(B)]; s2 = np.r_[0,np.cumsum(B*B)]; v = (s2[m:]-s2[:-m])-(s[m:]-s[:-m])**2/m; return c/np.sqrt(np.maximum(v,1e-3*m*B.var()+1e-12)*(p@p))
def slowed(a, q, D): 
    """a (44.1 kHz) made q times as long, at 44100/D a second. First cut to what survives, then read off."""
    x = low(a, max(1, int(D/q))) if D/q >= 2 else a; e = max(1, int(D/q)) if D/q >= 2 else 1
    return stretch(x, np.arange(int(len(a)*q/D))*D/q/e)
def best(p, H): c = ncc(p, H); j = int(c.argmax()); return float(c[j]), j


def near(p, H, at, w):
    """Best place within w of where the edges say it should be."""
    c = ncc(p, H); lo = int(max(0, min(at-w, len(c)-1))); d = c[lo:int(max(lo+1, at+w+1))]; return float(d.max()), lo+int(d.argmax())


def test(L, R, a, b, q, name):
    """Is b the stretch a, played q times as long? a, b in samples. q is a first guess."""
    A = L[a[0]:a[1]].astype(float); D = 1 if b[1]-b[0] < 12*FS else 4 if b[1]-b[0] < 60*FS else 16; pad = int(.04*(b[1]-b[0])); lead = (b[0]-pad, b[1]+pad)
    B, T = (low(x[lead[0]:lead[1]].astype(float), D) if D > 1 else x[lead[0]:lead[1]].astype(float) for x in (L, R)); e = int(.003*(a[1]-a[0])); A = L[a[0]-e:a[1]+e].astype(float)
    def cut(q, rev=False):
        s = slowed(A[::-1] if rev else A, q, D); n = len(s)//8; return [(i*n, s[i*n:(i+1)*n]) for i in range(8)]
    q = max((np.mean([best(p, B)[0] for _, p in cut(q*(1+z))[2:7:2]]), q*(1+z)) for z in np.linspace(-.004, .004, 33))[1]; tried = [q]        # pieces without an edge first
    for _ in range(4):                                                   # the two ends have an edge in them, so they have one place only: they fix the ratio
        c = cut(q); x0 = (pad-e*q)/D; wd = max(.05*FS, .008*(b[1]-b[0]))/D; (_, t0), (_, t7) = near(c[0][1], B, x0, wd), near(c[7][1], B, x0+c[7][0], wd); q = q*(t7-t0)/(c[7][0]-c[0][0]); tried.append(q)
    q = max((np.mean([best(p, B)[0] for _, p in cut(z)]), z) for z in tried if .9 < z/tried[0] < 1.1)[1]
    c = cut(q); r = [best(p, B) for _, p in c]; t0 = near(c[0][1], B, (pad-e*q)/D, max(.05*FS, .008*(b[1]-b[0]))/D)[1]; line = [float(ncc(p, B)[max(0, t0+o-3):t0+o+4].max()) if 0 <= t0+o <= len(B)-len(p)+3 else -1. for o, p in c]
    far = [np.mean([best(p, B)[0] for _, p in cut(q*z)]) for z in (.985, .99, 1.01, 1.015)]; rv = [best(p, B)[0] for _, p in cut(q, True)]; tx = [best(p, T)[0] for _, p in c]
    lead0 = lead[0]/FS
    print(f"  {name}: {a[0]/FS:.2f}-{a[1]/FS:.2f} s -> {b[0]/FS:.2f}-{b[1]/FS:.2f} s, ratio {q:.4f}\n     8 pieces, own best score {min(x[0] for x in r):.3f} to {max(x[0] for x in r):.3f}; on one line {min(line):.3f} to {max(line):.3f}, middle {np.median(line):.3f}; own best places off the line, in s: "+" ".join("%+.3f" % ((x[1]-t0-o)*D/FS) for x, (o, _) in zip(r, c))+
          f"\n     controls: ratio 1 to 1.5% off, mean {max(far):.3f}; reversed, best {max(rv):.3f}; text channel, best {max(tx):.3f}", flush=True); return q


def free(L, a, b):
    """Any speed from 1/8 to 8: 8 seconds from the middle of a (or less), against three pieces of up to 5 s of b. Best ratio, score."""
    m, h = (a[0]+a[1])//2, min(4*FS, (a[1]-a[0])//2-1000); A = L[m-h:m+h].astype(float); n = min(5*FS, (b[1]-b[0])//4); D = 32 if b[1]-b[0] > 100*FS else 16 if b[1]-b[0] > 3*FS else 4; ps = [low(L[t:t+n].astype(float), D) for t in np.linspace(b[0]+n//10, b[1]-n-n//10, 3).astype(int)]; out = []
    for q in np.exp(np.arange(np.log(1/8), np.log(8.01), .0015)):
        s = slowed(A, q, D); v = [best(p, s)[0] for p in ps if len(p) < len(s)]
        if len(v) == 3: out.append((float(np.mean(v)), float(q)))
    out.sort(reverse=True); g = out[0]; return g, next((x for x in out if abs(x[1]/g[1]-1) > .02), None)


if __name__ == "__main__":
    np.seterr(all="ignore")
    for num in [int(z) for z in sys.argv[1:]] or (0, 2, 1):
        x = load(glob.glob(f"{P}/archive-org/unfavorablesemicircle_201912/youtube2/♐CLEAN {num}-*.webm")[0]); L, R = x[:, 0], x[:, 1]; bs = bursts(L); nm = ["1st", "2nd", "3rd", "4th", "5th", "last"]
        print(f"\nCLEAN {num}: sound on the left at", ", ".join("%.2f-%.2f" % (s/FS, t/FS) for s, t in bs), "s")
        for i, j in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (3, 5)):
            g, h = free(L, bs[i], bs[j]); print(f"  {nm[i]} -> {nm[j]}, any speed: best {g[0]:.3f} at {g[1]:.3f}; next best more than 2% away {h[0]:.3f} at {h[1]:.3f}", flush=True)
            if g[0] > 1.5*h[0]: test(L, R, bs[i], bs[j], (bs[j][1]-bs[j][0])/(bs[i][1]-bs[i][0]) if j == 5 else 4., f"{nm[i]} -> {nm[j]}")
