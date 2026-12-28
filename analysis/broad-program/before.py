"""before.py BROAD.npy SIGNED_FILE : what stands before the manifest? Clock fitted on manifest, filler and the time stamp certificate; then the values before are solved, with the known text held fixed, and the standard words of a version block and of the resource list are laid on the sound."""
import sys, struct, numpy as np
x = np.load(sys.argv[1], mmap_mode="r"); FS = 44100; g = np.random.default_rng(3)
def kern(d): return np.sinc(.955*d)*.955*np.where(abs(d) < 60, np.cos(np.pi*d/120)**2, 0)
def rd(p, T0, R): s = (T0+p/R)*FS; h = np.floor(s).astype(int); q = s-h; f = lambda k: np.asarray(x[h+k], "f8"); a, b, c, d = f(-1), f(0), f(1), f(2); return (b+.5*q*(c-a+q*(2*a-5*b+4*c-d+q*(3*(b-c)+d-a))))/16384*128+128
M = '<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">\r\n  <trustInfo xmlns="urn:schemas-microsoft-com:asm.v2">\r\n    <security>\r\n      <requestedPrivileges>\r\n        <requestedExecutionLevel level="asInvoker" uiAccess="false"></requestedExecutionLevel>\r\n      </requestedPrivileges>\r\n    </security>\r\n  </trustInfo>\r\n</assembly>'
T = np.frombuffer((M+"PA"+"PADDINGXXPADDING"*5)[:424].encode(), "u1").astype(float)
def fit(T0, R, a=60, z=360): pos = np.arange(a, z, .5); y = rd(pos, T0, R).clip(0, 255); return float(np.sqrt(np.mean((np.clip(kern(pos[:, None]-np.arange(424)[None])@T, 0, 255)-y)**2)))
if __name__ == "__main__":
    b = min((fit(t, r), t, r) for r in np.arange(4417, 4421.5, .5) for t in np.arange(3197.9545, 3197.9556, 2e-5)); print("clock on the manifest: misfit %.2f, begins %.5f s, %.1f a second" % b); _, T0, R = b
    # follow the clock backwards: the same level statistics of single windows by solving
    from scipy.optimize import lsq_linear
    def solve(a, z, t0=T0):
        pos = np.arange(a, z, 1/3); y = rd(pos, t0, R); k = np.arange(a-20, z+20); K = kern(pos[:, None]-k[None]); kn = (k >= 0); full = np.where(kn, T[np.clip(k, 0, 423)], 0); r = y-K@full; A = K[:, ~kn]; s = lsq_linear(np.r_[A, .03*np.eye(A.shape[1])], np.r_[r, np.zeros(A.shape[1])], (0, 255)); m = K@full+A@s.x; return k[~kn], s.x, np.sqrt(np.mean((m-y)[15:-15]**2)), y
    for a in range(-1000, 0, 100): k, v, e, y = solve(a, a+100); h = [v[(k >= a) & (k < a+100) & (k % 2 == p)] for p in (0, 1)]; print("values %5d to %5d: misfit %.1f; mean height %5.1f, spread %5.1f; even places: mean %5.1f, under 8 %2d%%; odd: %5.1f, %2d%%" % (a, a+100, e, y.mean(), y.std(), h[0].mean(), 100*np.mean(h[0] < 8), h[1].mean(), 100*np.mean(h[1] < 8)))
    k, v, e, y = solve(-110, 0); print("values -110 to 0 rounded:", " ".join("%.0f" % q for q in v[20:20+110])); print("as letters:", "".join(chr(int(round(q))) if 32 <= round(q) < 127 else "." for q in v[20:130]))
