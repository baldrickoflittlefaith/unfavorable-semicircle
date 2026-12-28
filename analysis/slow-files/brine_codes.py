"""brine_codes.py WAV ADPCM.so OUT.npz [START_S ...]: which code are BRINE's 5,000 points a second? Uses search() of analysis/harvest-bytes/adpcm.c, read only. The codes found fill in the missing top of the band; 6 rounds."""
import sys, subprocess, ctypes as C, numpy as np, scipy.fft as sf
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype(float)[:, 0]
L = C.CDLL(sys.argv[2]); f32 = np.ctypeslib.ndpointer(np.float32, flags="C"); u8 = np.ctypeslib.ndpointer(np.uint8, flags="C"); L.search.argtypes = [C.c_int, f32, f32, C.c_long, C.c_float, C.c_int, C.c_int, C.c_float, u8, f32]
R = 5000.; SR = 44100
def points(t0, n, place):
    """n points from t0 s; place in steps"""
    pad = 2000; i0 = int((t0*R-pad)*SR/R); m = int((n+2*pad)*SR/R)+50; x = a[i0:i0+m]; up = sf.irfft(sf.rfft(x*np.hanning(len(x))**.0), len(x)*8)*8; k = np.arange(n)+round(t0*R); q = ((k+place)*SR/R-i0)*8; j = q.astype(int); w = q-j; return up[j]*(1-w)+up[j+1]*w
def search(z, sig, B, kind): o = np.zeros(len(z), np.uint8); f = np.zeros(len(z), np.float32); z = np.ascontiguousarray(z, np.float32); L.search(kind, z, np.ones(len(z), np.float32), len(z), sig, B, 0, 0., o, f); return o, f
def low(v, edge=.47):
    F = sf.rfft(v); F[int(edge*len(v)):] = 0; return sf.irfft(F, len(v))
def fit(v, g, kind, rounds=6, B=96):
    """v = wave / g in 12-bit units. Error in the band that is there, share of the wave's spread."""
    z = v*2048/g; y = z; best = (9, None, None); sig = .2*z.std()
    for r in range(rounds):
        o, f = search(y, max(sig, 2), B, kind); d = low(z-f)[100:-100]; d = d-d.mean(); e = d.std()/z.std()
        if e < best[0]: best = (e, o, f)
        y = low(z)+(f-low(f)); sig = max(2., 1.5*(d.std()+1))
    return best
if __name__ == "__main__":
    PL = float(sys.argv[4]) if len(sys.argv) > 4 else .19
    for t0 in (20, 60, 100, 160):
        v = points(t0, 20000, PL); 
        for nm, kind, vv in (("VOX", 0, v), ("IMA", 1, v), ("wrong table", 2, v), ("backwards", 0, v[::-1]), ("half a step off", 0, points(t0, 20000, PL+.5))):
            r = [(fit(vv[:4000], g, kind, 4)[0], g) for g in np.geomspace(.3, 2.4, 25)]; e, g = min(r); E = fit(vv, g, kind); print(t0, nm, "best gain %.3f error %.4f (4,000 points %.4f); next gains %s" % (g, E[0], e, [(round(x, 3), round(y, 2)) for x, y in sorted(r)[1:4]]), flush=True)
