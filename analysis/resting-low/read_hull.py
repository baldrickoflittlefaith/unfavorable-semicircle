"""read_hull.py OUTDIR : HULL's values at 1,829.764 a second, and the same reading of a file of OURS. Run: PYTHON -B read_hull.py OUTDIR"""
import sys, sysconfig; from floor import *
R = 1829.764
def values(x, t0, N, R, p, n=60, step=40):
    v = np.zeros(N); e = []
    for a in range(0, N-n, step):
        m, w = fit(x, t0+a/R, R, p, n, 6); q = (n-step)//2; v[a+q:a+n-q] = w[q:n-q]; e.append(m)
    return v, np.array(e)
def ours(b, R, out, clip=True):
    """OURS, no original: bytes b as a wave, joined at 95.45% of full width, cut off, coded as Vorbis at quality 4."""
    M = int(len(b)*FS/R); u = np.arange(M)*R/FS; k = np.round(u).astype(int); w = np.r_[np.full(80, 128.), b, np.full(80, 128.)]-128; o = np.zeros(M)
    for d in range(-60, 61): t = u-(k+d); o += np.sinc(CUT*t)*CUT*np.cos(np.pi*t/124)**2*w[np.clip(k+d+80, 0, len(w)-1)]
    o = np.clip(o, -128, 127)/128; f = out+"/OURS-file.ogg"; subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "f32le", "-ar", str(FS), "-ac", "1", "-i", "-", "-c:a", "libvorbis", "-q:a", "4", f], input=o.astype("<f4").tobytes(), check=True)
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-f", "f32le", "-"], capture_output=True).stdout, "<f4").astype(float)*128+128
def text(v): return "".join(chr(int(q)) if 32 <= q < 127 else "." for q in np.round(v))
if __name__ == "__main__":
    b = np.frombuffer(open(sys.argv[2], "rb").read()[4000:24000], "u1").astype(float); y = ours(b, R, sys.argv[1]); v, e = values(y, 0., len(b)-100, R, 0.); d = np.abs(v-b[:len(v)])[60:-60]
    print("OURS %d bytes: misfit %.2f; error median %.1f, within 1: %.0f%%, within 3: %.0f%%, within 10: %.0f%%; zeros read under 1.5: %.0f%%" % (len(b), np.median(e), np.median(d), *[100*(d < k).mean() for k in (1, 3, 10)], 100*(v[60:-60][b[60:len(v)-60] == 0] < 1.5).mean())); s = b[60:len(v)-60]; r = v[60:-60]
    for lo, hi in ((0, 1), (1, 32), (32, 127), (127, 256)): m = (s >= lo) & (s < hi); print("   true %3d to %3d: %5d, median error %.1f" % (lo, hi-1, m.sum(), np.median(np.abs(r-s)[m])))
    x = read("HULL")*128+128; t0 = .1; P = np.arange(0, 1, .05); E = np.median([[fit(x, t0+j*300/R, R, p, 60)[0] for p in P] for j in range(60)], 0); p = P[E.argmin()]; print("HULL: misfit by start", E.round(2).tolist(), "start", p)
    v, e = values(x, t0, int(11.8*R), R, p); np.save(sys.argv[1]+"/hull.npy", v); print("misfit median %.2f; under 1.5: %.0f%%; 32 to 126: %.0f%%; over 200: %.0f%%" % (np.median(e), 100*(v < 1.5).mean(), 100*((v > 31.5) & (v < 126.5)).mean(), 100*(v > 200).mean()))
    w = np.minimum(v, 255)-v.mean(); f = np.abs(np.fft.rfft(w, 2**17))**2; a = np.fft.irfft(f)[:3000]; a /= a[0]; print("likeness by lag 1 to 16:", a[1:17].round(2).tolist()); o = np.argsort(-a[17:])[:12]+17; print("best lags over 16:", [(int(i), round(float(a[i]), 2)) for i in o])
